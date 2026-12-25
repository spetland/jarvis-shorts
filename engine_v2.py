"""Jarvis engine v2: one continuous voice take with exact word timings, word-synced captions,
calm style (the final template since Dec 18): no zooms, punches, bounces, flashes or whooshes;
just slow camera drift on each photo, gentle 0.35 s crossfades and a quiet music bed.

Spec format (same as premium_engine, plus a few extras):
    SPEC = dict(
        photos={"o1": "photos/.../owl.jpg"},
        music=0, particles="dust",           # music 0-3 picks the key/progression; bpm optional
        hook_text="Owls can't move their eyes.",   # big headline on frame 0 (optional)
        scenes=[dict(voice="...", hl={"EYES"}, bg="o1", cam=((cx,cy,w),(cx,cy,w)), fx=["glints"]), ...])
Scene changes happen exactly when the first word of the next scene is spoken.

Since Dec 24 (Landon): real video clips, instant hook, question ending.
    SPEC = dict(clips={"c1": "clips/RUN/c1.mp4"}, question="Is a cheetah a real big cat?",
                hook_text="Cheetahs can't roar. They chirp.",
                scenes=[dict(voice="Cheetahs can't roar. They chirp.", bg="c1", at=1.5, cam=(cx,cy,w)), ...])
A clip scene starts at second `at` of the clip; `cam` is one fixed crop (the animal does the moving).
`drop` (max 0.08) lowers the picture a little; never use it if the animal touches the top edge.
`then=[dict(bg=, at=, cam=)]` in a scene adds plain cuts to other clips; `sounds=[(wav, scene_index, offset_s, gain)]` adds
real animal sounds; `sponsor_pos="left"|"center"|"right"` keeps the card off the animal's face.
When scene 1's voice IS the hook_text, the headline sits in the caption area so the animal's face stays clear.
The last scene is the `question` (spoken and shown big) with "Follow for a new fact every day!" as a small line;
the video stops right after the question so it loops.
"""
import math, os, random, subprocess, wave
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import premium_engine as pe
from premium_engine import W, H, FPS, SR, YELLOW, ease, eout

TTS_DIR = os.environ.get("JARVIS_TTS_DIR", os.path.expanduser("~/.cache/jarvis/tts"))
OUTRO = "Follow for a new fact every day!"
OUTRO_SPEED = 0.92
OUTRO_TARGET = "follow for a new fact every day"
# Hand-tuned pronunciations: the default one drops "a" ("follow for new fact"). Verified with an offline
# recognizer: C is word-perfect for am_adam and D for af_heart at speeds 0.85-1.0.
OUTRO_PHONEMES = {
    "C": "fˈɑːloʊ fˌɔːɹ ˌeɪ nˈuː fˈækt ˈɛvɹi dˈeɪ!",
    "D": "fˈɑːloʊ fˌɔːɹ ɐ nˈuːː fˈækt ˈɛvɹi dˈeɪ!",
    "E": "fˈɑːloʊ fˌɔːɹ ə nˈuː fˈækt, ˈɛvɹi dˈeɪ!",
}
OUTRO_ORDER = {"am_adam": ["C", "D", "E"], "af_heart": ["D", "E", "C"]}
CAPF = ImageFont.truetype(pe.F_BOLD, 104)
CAPF_BIG = ImageFont.truetype(pe.F_BOLD, 118)
_kok = None


def dur_model():
    """kokoro-v1.0 with its per-phoneme durations exposed as an output (built once, cached)."""
    dst = f"{TTS_DIR}/kokoro-v1.0-dur.onnx"
    if not os.path.exists(dst):
        import onnx
        from onnx import helper
        m = onnx.load(f"{TTS_DIR}/kokoro-v1.0.onnx")
        m.graph.node.append(helper.make_node("Cast", ["/encoder/Clip_output_0"], ["duration"], to=onnx.TensorProto.INT64))
        m.graph.output.append(helper.make_tensor_value_info("duration", onnx.TensorProto.INT64, None))
        onnx.save(m, dst)
    return dst


STRESS = "ˈˌːˑ"


def _clean(ph):
    return "".join(c for c in ph if c not in STRESS and c not in " .,!?;:—…\"'")


def lang_of(voice):
    return "en-gb" if voice[0] == "b" else "en-us"            # bm_/bf_ voices are British


def speak(text, voice, speed):
    """One continuous take with exact per-word times.
    Returns audio (float32 @ sr), sr and [(start, end)] for every whitespace word of `text`."""
    global _kok
    if _kok is None:
        from kokoro_onnx import Kokoro
        _kok = Kokoro(dur_model(), f"{TTS_DIR}/voices-v1.0.bin")
    a, sr, tim = _kok.create_timed(text, voice=voice, speed=speed, lang=lang_of(voice), sentence_pause=0.12, clause_pause=0.05)
    # spoken phoneme stream, one entry per phoneme char with its time span
    P, PT = [], []
    for t in tim:
        c = _clean(t.phoneme)
        for ch in c:
            P.append(ch); PT.append((t.start, t.end))
    # phonemize each word alone, concatenate, then align the two phoneme streams
    words = text.split(); Q, owner = [], []
    for i, w in enumerate(words):
        q = _clean(_kok.tokenizer.phonemize(w, lang_of(voice))) or "?"
        Q.extend(q); owner.extend([i] * len(q))
    import difflib
    sm = difflib.SequenceMatcher(None, Q, P, autojunk=False)
    span = [[None, None] for _ in words]
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            wi = owner[blk.a + k]; st, en = PT[blk.b + k]
            span[wi][0] = st if span[wi][0] is None else min(span[wi][0], st)
            span[wi][1] = en if span[wi][1] is None else max(span[wi][1], en)
    # fill any word with no matched phoneme from its neighbours
    for i in range(len(words)):
        if span[i][0] is None:
            prev_end = next((span[j][1] for j in range(i - 1, -1, -1) if span[j][1] is not None), 0.0)
            nxt = next((span[j][0] for j in range(i + 1, len(words)) if span[j][0] is not None), prev_end + 0.2)
            span[i] = [prev_end, max(prev_end + 0.05, nxt)]
    return a, sr, [tuple(x) for x in span]


def hear(audio, sr):
    """Offline speech recognition (PocketSphinx) used to check the outro is spoken word-perfect."""
    try:
        from pocketsphinx import Decoder
    except ImportError:
        return None
    a = np.interp(np.linspace(0, len(audio) - 1, int(len(audio) * 16000 / sr)), np.arange(len(audio)), audio)
    dec = Decoder(samprate=16000)
    dec.start_utt(); dec.process_raw((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes(), full_utt=True); dec.end_utt()
    h = dec.hyp(); return h.hypstr if h else ""


def speak_outro(voice):
    """'Follow for a new fact every day!' as its own clear take, verified by ear (recognizer).
    Returns audio, sr, [(start, end)] for its 7 words."""
    speak("hi", voice, 1.0) if _kok is None else None
    order = OUTRO_ORDER.get(voice, ["C", "D", "E"])
    best = None
    for key in order:
        a, sr, tim = _kok.create_timed(OUTRO_PHONEMES[key], voice=voice, speed=OUTRO_SPEED, lang="en-us", is_phonemes=True)
        groups, cur = [], None
        for t in tim:
            if t.phoneme == " ":
                if cur: groups.append(cur); cur = None
            elif t.phoneme in ".,!?": continue
            else: cur = [t.start, t.end] if cur is None else [cur[0], t.end]
        if cur: groups.append(cur)
        heard = hear(a, sr)
        if best is None: best = (a, sr, groups, key, heard)
        if heard == OUTRO_TARGET and len(groups) == 7:
            return a, sr, [tuple(g) for g in groups]
    a, sr, groups, key, heard = best
    print(f"WARNING: outro check heard {heard!r} (wanted {OUTRO_TARGET!r}); using pronunciation {key}")
    if len(groups) != 7:   # fall back to an even spread over the take
        st, en = groups[0][0], groups[-1][1]; step = (en - st) / 7
        groups = [(st + i * step, st + (i + 1) * step) for i in range(7)]
    return a, sr, [tuple(g) for g in groups]


def align(words, groups, total):
    return groups


# ------------------------------------------------------------------ sponsor badge
NAVY = (17, 37, 62)


def load_sponsor(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand", "sponsor.json")):
    import json
    try:
        cfg = json.load(open(path))
    except Exception:
        return None
    if not cfg.get("enabled"): return None
    root = os.path.dirname(os.path.dirname(path))
    logo = Image.open(os.path.join(root, cfg["logo"])).convert("RGBA")
    # "Presented by" card, shown at the top for the whole video
    lw = 340; logo_s = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    small = ImageFont.truetype(pe.F_SEMI, 21)
    cw, ch = lw + 32, logo_s.height + 42
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 20, fill=NAVY + (238,), outline=(140, 200, 245, 200), width=3)
    card.alpha_composite(logo_s, (16, 34)); endcard = card.copy()
    d.text((cw / 2, 20), "PRESENTED BY", font=small, fill=(200, 215, 235), anchor="mm")
    ImageDraw.Draw(endcard).text((cw / 2, 20), "LINK IN BIO", font=small, fill=YELLOW, anchor="mm")
    return dict(card=card, end=endcard, name=cfg["name"])


SPONSOR_Y = 300                                             # clear of the phone's status bar and the Shorts buttons


def draw_sponsor(img, sp, ending=False, pos="center"):
    if not sp: return
    c = sp["end"] if ending else sp["card"]
    x = {"left": 60, "center": (W - c.width) // 2, "right": W - c.width - 60}[pos]
    img.alpha_composite(c, (x, SPONSOR_Y))


# ------------------------------------------------------------------ real video clips
class Clip:
    """Plays a stock clip from second `at`, cropped to 9:16 around (cx, cy); frames are read in order."""
    def __init__(self, path, at=0.0, cam=(0.5, 0.5, 1.0), drop=0.0):
        if drop > 0.08: print(f"WARNING: drop {drop} on {path} is too big, using 0.08"); drop = 0.08
        self.drop = int(drop * H)
        cx, cy, w = cam
        vf = (f"scale=-2:1920,crop=w='trunc(min(iw,ih*9/16)*{w}/2)*2':h='trunc(min(iw,ih*9/16)*{w}*16/9/2)*2'"
              f":x='max(0,min(iw-ow,iw*{cx}-ow/2))':y='max(0,min(ih-oh,ih*{cy}-oh/2))',"
              f"scale={W}:{H}:flags=bicubic,setsar=1,fps={FPS},eq=contrast=1.04:saturation=1.08")
        px = subprocess.run(["ffmpeg", "-loglevel", "fatal", "-ss", f"{at + 0.5}", "-i", path, "-frames:v", "1", "-vf", vf + ",scale=54:96,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
        mean = float(np.frombuffer(px, np.uint8).mean()) if px else 110.0
        if mean < 100:                                      # lift dark clips so they stop the thumb on a phone
            vf += f",eq=gamma={min(1.55, np.log(mean / 255) / np.log(108 / 255)):.2f}"
        if w < 0.5: print(f"WARNING: {path} is enlarged a lot (cam width {w}); it may look soft")
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "fatal", "-ss", f"{at}", "-i", path, "-an", "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.i, self.img, self.path, self.held = -1, None, path, 0

    def frame(self, lt):
        want = int(round(lt * FPS))
        while self.i < want:
            b = self.p.stdout.read(W * H * 3)
            self.i += 1
            if len(b) < W * H * 3:                          # the clip ran out: hold its last frame
                if self.img is None: raise ValueError(f"{self.path}: no frames at that time")
                self.held += 1; continue
            self.img = Image.frombytes("RGB", (W, H), b)
            if self.drop:                                   # lower the picture so the head clears the sponsor logo
                n = self.drop                                # fill from the top edge itself, never mirrored
                top = self.img.crop((0, 0, W, 6)).resize((W, n), Image.BILINEAR).filter(ImageFilter.GaussianBlur(18))
                im = Image.new("RGB", (W, H)); im.paste(self.img, (0, n)); im.paste(top, (0, 0))
                soft = im.crop((0, n - 30, W, n + 30)).filter(ImageFilter.GaussianBlur(8)); m = Image.fromarray(np.repeat((255 * np.hanning(60)).astype(np.uint8)[:, None], W, 1), "L")
                im.paste(soft, (0, n - 30), m); self.img = im
        return self.img.convert("RGBA")

    def close(self):
        self.p.stdout.close(); self.p.terminate(); self.p.wait()


# ------------------------------------------------------------------ question ending
VIG_SOFT = pe.VIGNETTE.copy(); VIG_SOFT.putalpha(VIG_SOFT.getchannel("A").point(lambda v: int(v * 0.4)))
CTA = "Subscribe for a new fact every day!"                  # matches the button YouTube shows
FOLLOWF = ImageFont.truetype(pe.F_SEMI, 46)


def draw_question(img, words, t, lt):
    """The closing question, big, each word lighting up as it is spoken, over a comment button and the follow line."""
    a = ease(min(1, lt / 0.2)); lay = Image.new("RGBA", (W, 800), (0, 0, 0, 0)); sh = lay.copy()
    d, sd = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    for z in (104, 92, 80, 70):
        f = ImageFont.truetype(pe.F_BOLD, z); lines, cur = [], []
        for w in words:
            if cur and d.textlength(" ".join(x[0] for x in cur + [w]), font=f) > W - 170: lines.append(cur); cur = []
            cur.append(w)
        lines.append(cur)
        if len(lines) <= 3: break
    lh = int(z * 1.2); y = 20 + (3 - len(lines)) * lh // 2; sp = d.textlength(" ", font=f)
    for ln in lines:
        x = (W - sum(d.textlength(w[0], font=f) for w in ln) - sp * (len(ln) - 1)) / 2
        for w, st, en, key in ln:
            on = st - 0.04 <= t; col = (YELLOW if key else (255, 255, 255, 255)) if on else (255, 255, 255, 170)
            sd.text((x, y + 8), w, font=f, fill=(0, 0, 0, 235), stroke_width=12, stroke_fill=(0, 0, 0, 235))
            d.text((x, y), w, font=f, fill=col, stroke_width=6, stroke_fill=(8, 12, 24, 255)); x += d.textlength(w, font=f) + sp
        y += lh
    y = 20 + 3 * lh + 34
    d.rounded_rectangle([W / 2 - 290, y, W / 2 + 290, y + 104], 52, fill=(255, 212, 0, 245))
    d.text((W / 2, y + 52), "COMMENT BELOW", font=ImageFont.truetype(pe.F_BOLD, 56), fill=(12, 18, 32), anchor="mm")
    for dd, off in ((sd, 4), (d, 0)):
        dd.text((W / 2, y + 156 + off), CTA, font=FOLLOWF, fill=(255, 255, 255, 255) if dd is d else (0, 0, 0, 235), stroke_width=4, stroke_fill=(8, 12, 24, 255), anchor="mm")
    sh = sh.filter(ImageFilter.GaussianBlur(11)); sh.alpha_composite(lay)
    if a < 1: sh.putalpha(sh.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(sh, (0, 890))


# ------------------------------------------------------------------ captions
def cap_groups(words):
    """2-3 word caption groups, breaking at punctuation; words = [(w, start, end, key)]."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or sum(len(x[0]) for x in cur) > 11 or w[0][-1] in ",.!?":
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def draw_caption(img, grp, t):
    lay = Image.new("RGBA", (W, 320), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, 320), (0, 0, 0, 0))
    d, sd = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    sizes = [118 if k else 104 for _, _, _, k in grp]
    sp = 38
    base = sum(d.textlength(w.upper(), font=ImageFont.truetype(pe.F_BOLD, z)) for (w, *_), z in zip(grp, sizes)) + sp * (len(grp) - 1)
    fit = min(1.0, (W - 150) / base)                       # shrink to fit: never run off the screen edges
    fonts = [ImageFont.truetype(pe.F_BOLD, int(z * fit)) for z in sizes]
    widths = [d.textlength(w.upper(), font=f) for (w, *_), f in zip(grp, fonts)]
    x = (W - sum(widths) - sp * (len(grp) - 1)) / 2
    for (w, s, e, key), f, ww in zip(grp, fonts, widths):
        active = s - 0.04 <= t
        speaking = s - 0.04 <= t <= e + 0.05
        col = YELLOW if (key and active) else (255, 255, 255, 255 if active else 110)
        pop = 1.0                                          # calm: no size pop
        txt = w.upper()
        y = 150                                            # calm: no bounce
        if pop > 1.001:   # draw the speaking word slightly larger, centred on its slot
            big = ImageFont.truetype(pe.F_BOLD, int(f.size * pop))
            bw = d.textlength(txt, font=big); xx = x + (ww - bw) / 2; yy = y - (big.size - f.size) * 0.55
            sd.text((xx, yy + 9), txt, font=big, fill=(0, 0, 0, 240), stroke_width=12, stroke_fill=(0, 0, 0, 240))
            d.text((xx, yy), txt, font=big, fill=col, stroke_width=7, stroke_fill=(8, 12, 24, 255), anchor=None)
        else:
            sd.text((x, y + 9), txt, font=f, fill=(0, 0, 0, 240), stroke_width=12, stroke_fill=(0, 0, 0, 240))
            d.text((x, y), txt, font=f, fill=col, stroke_width=7, stroke_fill=(8, 12, 24, 255))
        x += ww + sp
    sh = sh.filter(ImageFilter.GaussianBlur(12)); sh.alpha_composite(lay)
    img.alpha_composite(sh, (0, 1090))


# ------------------------------------------------------------------ music: a real beat
PROG = [[(110.0, [220.0, 261.63, 329.63]), (87.31, [174.61, 220.0, 261.63]), (130.81, [196.0, 261.63, 329.63]), (98.0, [196.0, 246.94, 293.66])],
        [(98.0, [196.0, 246.94, 293.66]), (82.41, [164.81, 196.0, 246.94]), (65.41, [130.81, 164.81, 196.0]), (73.42, [146.83, 174.61, 220.0])],
        [(130.81, [261.63, 329.63, 392.0]), (110.0, [220.0, 261.63, 329.63]), (87.31, [174.61, 220.0, 261.63]), (98.0, [196.0, 246.94, 293.66])],
        [(73.42, [146.83, 174.61, 220.0]), (58.27, [116.54, 146.83, 174.61]), (65.41, [130.81, 164.81, 196.0]), (55.0, [110.0, 138.59, 164.81])]]


def beat_track(dur, idx, bpm=100, drop_at=0.0, drums=True):
    n = int(dur * SR); m = np.zeros(n); beat = 60 / bpm; rng = np.random.default_rng(4)
    def put(sig, t0, g=1.0):
        p0 = int(t0 * SR)
        if p0 >= n: return
        s = sig[: n - p0]; m[p0:p0 + len(s)] += s * g
    tt = np.arange(int(0.45 * SR)) / SR
    kick = np.sin(2 * np.pi * (45 * tt + 70 * (1 - np.exp(-tt * 28)) / 28)) * np.exp(-tt * 9)
    snare = (rng.normal(0, 1, len(tt)) * np.exp(-tt * 22) * 0.55 + np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 30) * 0.4)
    hat = np.convolve(rng.normal(0, 1, int(0.06 * SR)), [1, -1], "same") * np.exp(-np.arange(int(0.06 * SR)) / SR * 70) * 0.25
    prog = PROG[idx % 4]; bar = beat * 4; t = 0.0; b = 0
    while t < dur:
        root, chord = prog[b % 4]
        full = drums and t >= drop_at
        for q in range(4):
            tb = t + q * beat
            if full and q in (0, 2): put(kick, tb, 0.9)
            if full and q in (1, 3): put(snare, tb, 0.35)
            if full:
                put(hat, tb + beat / 2, 0.8); put(hat, tb, 0.5)
        ln = int(bar * SR); ts = np.arange(ln) / SR
        bass = np.sin(2 * np.pi * root * ts) + 0.3 * np.sin(2 * np.pi * root * 2 * ts)
        env = np.minimum(1, ts / 0.02) * np.exp(-((ts % beat) / beat) * 1.2)
        put(bass * env * (0.30 if full else 0.12), t)
        for k in range(8):                                # plucked arpeggio
            f = chord[[0, 1, 2, 1, 0, 2, 1, 2][k]] * 2; tp = np.arange(int(0.5 * SR)) / SR
            pl = (np.sin(2 * np.pi * f * tp) + 0.4 * np.sin(4 * np.pi * f * tp)) * np.exp(-tp * 9)
            put(pl, t + k * bar / 8, 0.09)
        pad = sum(np.sin(2 * np.pi * f * ts + i) for i, f in enumerate(chord)) * 0.03
        put(pad * np.minimum(1, ts / 0.3) * np.minimum(1, (ln - np.arange(ln)) / (0.3 * SR)), t)
        t += bar; b += 1
    return m


def mix(voice, dur, cuts, keys, idx, path, drop_at, sounds=()):
    n = int(dur * SR); v = np.zeros(n)
    vv = voice[:n]; v[:len(vv)] = vv; v = v / (np.abs(v).max() + 1e-9) * 0.92
    music = beat_track(dur, idx, drop_at=drop_at, drums=False); music = music / (np.abs(music).max() + 1e-9)
    env = np.convolve(np.abs(v), np.ones(int(0.2 * SR)) / (0.2 * SR), "same")
    duck = 1 - 0.62 * np.clip(env / 0.04, 0, 1)
    sfx = np.zeros(n); rng = np.random.default_rng(7)
    # (no whoosh on cuts: Landon prefers clean cuts)
    ts = np.arange(int(0.9 * SR)) / SR                      # cinematic hit on frame 0
    hit = np.sin(2 * np.pi * 42 * ts) * np.exp(-ts * 4) * 0.35
    sfx[:len(hit)] += hit[:n]
    for k in []:                                            # (no tick sounds: keep it calm)
        p0 = int(k * SR); tp = np.arange(int(0.12 * SR)) / SR
        tick = np.sin(2 * np.pi * 1800 * tp) * np.exp(-tp * 45) * 0.06
        sfx[p0:p0 + len(tick)] += tick[: max(0, n - p0)]
    for f, t0, g in sounds:                                 # real animal sounds: (wav path, second, gain)
        x, r0 = sf.read(f); x = x.mean(1) if x.ndim > 1 else x
        x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / r0)), np.arange(len(x)), x); x = x / (np.abs(x).max() + 1e-9) * g
        ed = min(len(x) // 2, int(0.08 * SR)); x[:ed] *= np.linspace(0, 1, ed); x[-ed:] *= np.linspace(1, 0, ed)
        p0 = int(t0 * SR); x = x[:max(0, n - p0)]; sfx[p0:p0 + len(x)] += x
    out = v + music * 0.2 * duck + sfx                     # quiet bed under the voice
    out *= np.minimum(1, (n - np.arange(n)) / (0.12 * SR)); out = np.tanh(out * 1.15) / np.tanh(1.15) * 0.93
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((out * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------------ render
def render(spec, out, work, voice="bm_george", speed=1.1):
    os.makedirs(work, exist_ok=True)
    photos = {k: pe.Photo(v) for k, v in spec.get("photos", {}).items()}
    scenes = [dict(s) for s in spec["scenes"]]
    first = scenes[0]
    clips = spec.get("clips", {})
    q = (spec.get("question") or "").strip()
    if not q.endswith("?"):
        raise ValueError("spec needs question='...?': a short question about THIS video that people will want to answer")
    last = scenes[-1]
    scenes.append(dict(voice=q, hl=spec.get("question_hl", set()), bg=spec.get("question_bg", last["bg"]),
                       at=spec.get("question_at"), cam=spec.get("question_cam", last.get("cam")), ending=True, drop=spec.get("question_drop", 0.0), fx=[]))
    texts = [s["voice"] for s in scenes]
    main, sr, tim = speak(" ".join(texts), voice, speed)      # one take, question included, so it flows
    lead = max(0.0, tim[0][0] - 0.04)                         # no dead air: the first word starts at once
    audio = main[int(lead * sr):]; tim = [(a0 - lead, b0 - lead) for a0, b0 in tim]
    audio = np.interp(np.linspace(0, len(audio) - 1, int(len(audio) * SR / sr)), np.arange(len(audio)), audio)
    k = 0
    for s in scenes:
        ws = s["voice"].split(); hl = {h.upper() for h in s.get("hl", set())}
        s["words"] = [(w, tim[k + i][0], tim[k + i][1], w.strip(",.!?").upper() in hl) for i, w in enumerate(ws)]
        k += len(ws)
        s.setdefault("fx", [])
    for i, s in enumerate(scenes):
        s["start"] = 0.0 if i == 0 else float(max(scenes[i - 1]["start"] + 0.6, s["words"][0][1] - 0.06))
    dur = max(scenes[-1]["words"][-1][2] + 0.7, scenes[-1]["start"] + 2.8)   # time to read the question, then loop
    nw = sum(len(s["voice"].split()) for s in scenes); print(f"{nw} words, {dur:.1f}s")
    if dur < pe.MIN_DUR: print(f"WARNING: only {dur:.1f}s, add words (minimum {pe.MIN_DUR})"); dur = pe.MIN_DUR
    for i, s in enumerate(scenes):
        s["end"] = scenes[i + 1]["start"] if i + 1 < len(scenes) else dur
        s["dur"] = s["end"] - s["start"]; s["caps"] = cap_groups(s["words"])
    keys = [w[1] for s in scenes if not s.get("ending") for w in s["words"] if w[3]]
    for s in scenes:
        if s["bg"] in clips:
            cam = s.get("cam") or (0.5, 0.5, 1.0); s["cam"] = cam if not isinstance(cam[0], (tuple, list)) else cam[0]
            at = s.get("at")
            if at is None:                                    # the ending carries on where the last scene stopped
                prev = scenes[scenes.index(s) - 1]; at = prev.get("at", 0) + prev["dur"] if s.get("ending") and prev["bg"] == s["bg"] else 0
            s["at"] = at; s["clip"] = Clip(clips[s["bg"]], at, s["cam"], s.get("drop", 0.0))
            more = s.get("then", []); s["shots"] = [(0.0, s["clip"])]   # then=[dict(bg=, at=, cam=)]: plain cuts inside the scene
            for k3, m2 in enumerate(more, 1):
                s["shots"].append((s["dur"] * k3 / (len(more) + 1), Clip(clips[m2["bg"]], m2.get("at", 0), m2.get("cam", (0.5, 0.5, 1.0)), m2.get("drop", 0.0))))
            if s["dur"] / (len(more) + 1) > 3.8 and not s.get("ending"): print(f"WARNING: {s['dur']:.1f}s on one shot ({s['bg']}): add then=[...]")
    parts = pe.make_particles(spec.get("particles", "dust"), random.Random(11))
    sponsor = load_sponsor() if spec.get("sponsor", True) else None
    hook_text = spec.get("hook_text") or first["voice"]
    hook_n = len(hook_text.split())                        # the headline shows these words, so no caption for them
    hook_words = scenes[0]["words"][:hook_n] if [w[0] for w in scenes[0]["words"][:hook_n]] == hook_text.split() else []
    hook_low = len(hook_words) == len(scenes[0]["words"])     # spoken hook == headline: put it low, off the animal's face
    n = int(dur * FPS)

    def bg(s, lt, gt):
        if "clip" in s:
            t0, c0 = [x for x in s["shots"] if lt >= x[0]][-1]
            return c0.frame(lt - t0)
        u = min(1.0, max(0.0, lt / s["dur"]))
        if s["bg"] in photos:
            ph = photos[s["bg"]]; cam = s.get("cam") or ((0.5, 0.5, 1.0), (0.5, 0.5, 0.85))
            img, xf = ph.frame(cam[0], cam[1], u)
            if "glints" in s["fx"]: img = pe.draw_glints(img, gt, ph, xf, 0.8)
        else:
            img = pe.anim_bg(s["bg"], gt)
        return img

    def frame(i):
        gt = i / FPS
        idx = max(j for j, s in enumerate(scenes) if gt >= s["start"]); s = scenes[idx]; lt = gt - s["start"]
        img = bg(s, lt, gt)
        same = s.get("ending") and "clip" in s and s["bg"] == scenes[idx - 1]["bg"] and s["cam"] == scenes[idx - 1]["cam"]
        if idx > 0 and lt < 0.35 and not same:             # gentle crossfade between scenes
            prev = bg(scenes[idx - 1], scenes[idx - 1]["dur"] + lt, gt)
            img = Image.blend(prev, img, ease(lt / 0.35))
        pe.draw_particles(img, parts, gt, 0.0 if "clip" in s else 0.45 if s["bg"] in photos else 0.3)
        img.alpha_composite(pe.VIGNETTE if "clip" not in s else VIG_SOFT)
        rgb = img.convert("RGB"); rgb = Image.blend(rgb, ImageChops.overlay(rgb, pe.GRAIN[i % 6]), 0.08); img = rgb.convert("RGBA")
        img.alpha_composite(pe.BAND)
        if idx == 0:
            pe.hook_title(img, hook_text, first.get("hl", set()), lt, s["dur"], y0=985 if hook_low else 440 if sponsor else 250, shade=not hook_low)
        draw_sponsor(img, sponsor, s.get("ending"), spec.get("sponsor_pos", "center"))
        if s.get("ending"):
            draw_question(img, s["words"], gt, lt)
        else:
            grp = None
            for g in s["caps"]:
                if gt >= g[0][1] - 0.08: grp = g
            if grp and not (idx == 0 and grp[-1] in hook_words):
                draw_caption(img, grp, gt)
        return img.convert("RGB")

    drop_at = scenes[1]["start"] if len(scenes) > 2 else 0.0
    mix(audio, dur, [s["start"] for s in scenes[1:]], keys, spec.get("music", 0), f"{work}/mix.wav", drop_at,
        [(f, scenes[k4]["start"] + off, g) for f, k4, off, g in spec.get("sounds", [])])
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", f"{work}/mix.wav", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-tune", "film",
                          "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k",
                          "-t", f"{dur:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    marks = sorted({2} | {int((s["start"] + s["dur"] * 0.55) * FPS) for s in scenes} | {n - 5})
    thumbs = []
    for i in range(n):
        fr = frame(i); p.stdin.write(fr.tobytes())
        if i in marks: thumbs.append(fr.resize((360, 640)))
    p.stdin.close(); p.wait()
    for s in scenes:
        if "clip" in s:
            for _, c0 in s["shots"]:
                if c0.held > 3: print(f"WARNING: clip {c0.path} ran out {c0.held / FPS:.1f}s early (frozen): lower `at` or use another clip")
                c0.close()
    sheet = Image.new("RGB", (360 * len(thumbs), 640))
    for k2, th in enumerate(thumbs): sheet.paste(th, (360 * k2, 0))
    sheet.save(f"{work}/sheet.png")
    return round(dur, 2)
