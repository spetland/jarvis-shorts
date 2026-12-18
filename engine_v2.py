"""Jarvis engine v2: one continuous voice take with exact word timings, word-synced captions,
whip-zoom cuts on the spoken word, keyword punch-ins and a beat-driven soundtrack.

Spec format (same as premium_engine, plus a few extras):
    SPEC = dict(
        photos={"o1": "photos/.../owl.jpg"},
        music=0, particles="dust",           # music 0-3 picks the key/progression; bpm optional
        hook_text="Owls can't move their eyes.",   # big headline on frame 0 (optional)
        scenes=[dict(voice="...", hl={"EYES"}, bg="o1", cam=((cx,cy,w),(cx,cy,w)), fx=["glints"]), ...])
Scene changes happen exactly when the first word of the next scene is spoken.
The engine appends the outro line "Follow for a new fact every day!" to the same voice take.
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


def speak(text, voice, speed):
    """One continuous take with exact per-word times.
    Returns audio (float32 @ sr), sr and [(start, end)] for every whitespace word of `text`."""
    global _kok
    if _kok is None:
        from kokoro_onnx import Kokoro
        _kok = Kokoro(dur_model(), f"{TTS_DIR}/voices-v1.0.bin")
    a, sr, tim = _kok.create_timed(text, voice=voice, speed=speed, lang="en-us", sentence_pause=0.12, clause_pause=0.05)
    # spoken phoneme stream, one entry per phoneme char with its time span
    P, PT = [], []
    for t in tim:
        c = _clean(t.phoneme)
        for ch in c:
            P.append(ch); PT.append((t.start, t.end))
    # phonemize each word alone, concatenate, then align the two phoneme streams
    words = text.split(); Q, owner = [], []
    for i, w in enumerate(words):
        q = _clean(_kok.tokenizer.phonemize(w, "en-us")) or "?"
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
    lw = 500; logo_s = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    small = ImageFont.truetype(pe.F_SEMI, 26)
    cw, ch = lw + 40, logo_s.height + 52
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 26, fill=NAVY + (238,), outline=(140, 200, 245, 200), width=3)
    d.text((cw / 2, 26), "PRESENTED BY", font=small, fill=(200, 215, 235), anchor="mm")
    card.alpha_composite(logo_s, (20, 42))
    # end-scene card: link in bio
    big = ImageFont.truetype(pe.F_BOLD, 64); mid = ImageFont.truetype(pe.F_SEMI, 36)
    l1, l2 = cfg.get("outro_line1", "LINK IN BIO"), cfg.get("outro_line2", "to learn more about " + cfg["name"])
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    ow = int(max(tmp.textlength(l1, font=big), tmp.textlength(l2, font=mid), lw) + 70)
    lw2 = 330; logo2 = logo.resize((lw2, int(logo.height * lw2 / logo.width)), Image.LANCZOS)
    oh = 64 + 18 + 44 + 14 + logo2.height + 34
    oc = Image.new("RGBA", (ow, oh), (0, 0, 0, 0)); d = ImageDraw.Draw(oc)
    d.rounded_rectangle([0, 0, ow - 1, oh - 1], 30, fill=NAVY + (242,), outline=(140, 200, 245, 220), width=3)
    d.text((ow / 2, 52), l1, font=big, fill=YELLOW, anchor="mm")
    d.text((ow / 2, 120), l2, font=mid, fill=(235, 240, 250), anchor="mm")
    oc.alpha_composite(logo2, ((ow - lw2) // 2, 152))
    return dict(card=card, outro=oc, name=cfg["name"])


def draw_sponsor(img, sp, outro_lt=None):
    if not sp: return
    if outro_lt is None:
        img.alpha_composite(sp["card"], ((W - sp["card"].width) // 2, 92))
    else:
        a = eout(outro_lt / 0.35); c = sp["outro"]
        if a < 1:
            c = c.copy(); c.putalpha(c.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(c, ((W - c.width) // 2, int(150 - 30 * (1 - a))))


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
        pop = 1.0 + (0.09 * (1 - eout((t - s) / 0.16)) if active and t - s < 0.16 else 0)
        txt = w.upper()
        y = 150 - (10 if speaking else 0)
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


def mix(voice, dur, cuts, keys, idx, path, drop_at):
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
    for k in keys:                                          # soft tick under key words
        p0 = int(k * SR); tp = np.arange(int(0.12 * SR)) / SR
        tick = np.sin(2 * np.pi * 1800 * tp) * np.exp(-tp * 45) * 0.06
        sfx[p0:p0 + len(tick)] += tick[: max(0, n - p0)]
    out = v + music * 0.11 * duck + sfx                     # quiet bed under the voice
    out *= np.minimum(1, (n - np.arange(n)) / (0.5 * SR)); out = np.tanh(out * 1.15) / np.tanh(1.15) * 0.93
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((out * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------------ render
def render(spec, out, work, voice="am_adam", speed=1.1):
    os.makedirs(work, exist_ok=True)
    photos = {k: pe.Photo(v) for k, v in spec.get("photos", {}).items()}
    scenes = [dict(s) for s in spec["scenes"]]
    first = scenes[0]
    scenes.append(dict(voice=OUTRO, hl={"FOLLOW", "NEW"}, bg=first["bg"], outro=True,
                       cam=tuple(reversed(first["cam"])) if "cam" in first else None, fx=[]))
    texts = [s["voice"] for s in scenes]
    # the facts are one continuous take; the outro is its own slower, clearly spoken take so that
    # "Follow for a new fact every day!" is never rushed into "follow for a fact"
    main, sr, t_main = speak(" ".join(texts[:-1]), voice, speed)
    out_a, _, t_out = speak_outro(voice)
    gap = np.zeros(int(0.28 * sr), dtype=np.float32)
    off = (len(main) + len(gap)) / sr
    audio = np.concatenate([main, gap, out_a])
    audio = np.interp(np.linspace(0, len(audio) - 1, int(len(audio) * SR / sr)), np.arange(len(audio)), audio)
    tim = list(t_main) + [(a0 + off, b0 + off) for a0, b0 in t_out]
    k = 0
    for s in scenes:
        ws = s["voice"].split(); hl = {h.upper() for h in s.get("hl", set())}
        s["words"] = [(w, tim[k + i][0], tim[k + i][1], w.strip(",.!?").upper() in hl) for i, w in enumerate(ws)]
        k += len(ws)
        s.setdefault("fx", [])
    for i, s in enumerate(scenes):
        s["start"] = 0.0 if i == 0 else float(max(scenes[i - 1]["start"] + 0.6, s["words"][0][1] - 0.06))
    dur = max(pe.MIN_DUR, scenes[-1]["words"][-1][2] + 1.0)
    for i, s in enumerate(scenes):
        s["end"] = scenes[i + 1]["start"] if i + 1 < len(scenes) else dur
        s["dur"] = s["end"] - s["start"]; s["caps"] = cap_groups(s["words"])
    keys = [w[1] for s in scenes if not s.get("outro") for w in s["words"] if w[3]]
    parts = pe.make_particles(spec.get("particles", "dust"), random.Random(11))
    sponsor = load_sponsor() if spec.get("sponsor", True) else None
    hook_text = spec.get("hook_text") or first["voice"]
    hook_n = len(hook_text.split())                        # the headline shows these words, so no caption for them
    hook_words = scenes[0]["words"][:hook_n] if [w[0] for w in scenes[0]["words"][:hook_n]] == hook_text.split() else []
    n = int(dur * FPS)

    def bg(s, lt, gt):
        u = min(1.0, max(0.0, lt / s["dur"]))
        if s["bg"] in photos:
            ph = photos[s["bg"]]; cam = s.get("cam") or ((0.5, 0.5, 1.0), (0.5, 0.5, 0.85))
            img, xf = ph.frame(cam[0], cam[1], u)
            if "glints" in s["fx"]: img = pe.draw_glints(img, gt, ph, xf, 0.8)
        else:
            img = pe.anim_bg(s["bg"], gt)
        return img

    def punch(img, gt):
        z = 1.0
        for kt in keys:
            d = gt - kt
            if 0 <= d < 0.45: z = max(z, 1 + 0.06 * math.exp(-d * 9) * min(1, d / 0.05))
        if z > 1.001:
            cw, ch = int(W / z), int(H / z)
            img = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        return img

    def frame(i):
        gt = i / FPS
        idx = max(j for j, s in enumerate(scenes) if gt >= s["start"]); s = scenes[idx]; lt = gt - s["start"]
        img = bg(s, lt, gt)
        if idx > 0 and lt < 0.22:                          # whip-zoom cut: incoming blurs in, outgoing zooms out
            p = eout(lt / 0.22)
            prev = bg(scenes[idx - 1], scenes[idx - 1]["dur"] + lt, gt)
            z = 1.0 + 0.25 * p; cw, ch = int(W / z), int(H / z)
            prev = prev.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
            prev = prev.filter(ImageFilter.GaussianBlur(float(14 * p)))
            inc = img.filter(ImageFilter.GaussianBlur(float(16 * (1 - p))))
            z2 = 1.18 - 0.18 * p; cw, ch = int(W / z2), int(H / z2)
            inc = inc.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
            img = Image.blend(prev, inc, min(1, p * 1.6))
            fl = max(0.0, 1 - abs(lt - 0.07) / 0.07) * 0.25
            if fl > 0: img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), fl)
        img = punch(img, gt)
        pe.draw_particles(img, parts, gt, 0.45 if s["bg"] in photos else 0.3)
        img.alpha_composite(pe.VIGNETTE)
        rgb = img.convert("RGB"); rgb = Image.blend(rgb, ImageChops.overlay(rgb, pe.GRAIN[i % 6]), 0.08); img = rgb.convert("RGBA")
        img.alpha_composite(pe.BAND)
        if idx == 0:
            pe.hook_title(img, hook_text, first.get("hl", set()), lt, s["dur"], y0=340 if sponsor else 250)
        draw_sponsor(img, sponsor, lt if s.get("outro") else None)
        if s.get("outro"):
            o = dict(words=[(w, st) for w, st, _, _ in s["words"]], hl=s["hl"])
            pe.outro_text(img, o, gt, lt)
        else:
            grp = None
            for g in s["caps"]:
                if gt >= g[0][1] - 0.08: grp = g
            if grp and not (idx == 0 and grp[-1] in hook_words):
                draw_caption(img, grp, gt)
        if gt < 0.25:                                       # punch-in on the very first frames
            z = 1.1 - 0.1 * eout(gt / 0.25); cw, ch = int(W / z), int(H / z)
            img = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        return img.convert("RGB")

    drop_at = scenes[1]["start"] if len(scenes) > 2 else 0.0
    mix(audio, dur, [s["start"] for s in scenes[1:]], keys, spec.get("music", 0), f"{work}/mix.wav", drop_at)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", f"{work}/mix.wav", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-tune", "film",
                          "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-t", f"{dur:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    marks = sorted({int((s["start"] + s["dur"] * 0.55) * FPS) for s in scenes} | {n - 5})
    thumbs = []
    for i in range(n):
        fr = frame(i); p.stdin.write(fr.tobytes())
        if i in marks: thumbs.append(fr.resize((360, 640)))
    p.stdin.close(); p.wait()
    sheet = Image.new("RGB", (360 * len(thumbs), 640))
    for k2, th in enumerate(thumbs): sheet.paste(th, (360 * k2, 0))
    sheet.save(f"{work}/sheet.png")
    return round(dur, 2)
