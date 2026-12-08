"""Jarvis Short engine: turns a scene spec into a voiced 1080x1920 Short.
Each scene = caption lines + highlight words + voiceover text + a draw(d, img, lt) visual.
Scene lengths follow the voiceover, so captions and voice always line up.
Free tools only: Pillow, numpy, Kokoro (local open-source TTS), ffmpeg."""
import math, random, subprocess, wave, os
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 44100
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
YELLOW, WHITE = (255, 214, 10), (255, 255, 255)
TTS_DIR = os.environ.get("JARVIS_TTS", os.path.expanduser("~/.cache/jarvis/tts"))

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(x):
    x = max(0, min(1, x)); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1

# ---------------- drawing helpers ----------------
def heart(d, cx, cy, s, col):
    pts = [(cx + s * 16 * math.sin(t) ** 3 / 16, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16)
           for t in np.linspace(0, 2 * math.pi, 120)]
    d.polygon(pts, fill=col)

def drop(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.polygon([(cx - r * 0.92, cy - r * 0.4), (cx, cy - r * 2.3), (cx + r * 0.92, cy - r * 0.4)], fill=col)

def xmark(d, cx, cy, r, col=(255, 59, 48), w=34):
    d.line([cx - r, cy - r, cx + r, cy + r], fill=col, width=w)
    d.line([cx - r, cy + r, cx + r, cy - r], fill=col, width=w)

def check(d, cx, cy, r, col=(52, 199, 89), w=34):
    d.line([(cx - r, cy), (cx - r * 0.3, cy + r * 0.7), (cx + r, cy - r * 0.8)], fill=col, width=w, joint="curve")

def banana(d, cx, cy, s, rot=0.0):
    def arc(R, a0, a1, n=40):
        return [(cx + R * math.cos(a), cy + R * math.sin(a)) for a in np.linspace(a0, a1, n)]
    a0, a1 = math.radians(20) + rot, math.radians(160) + rot
    outer = arc(s, a0, a1)
    inner = [(cx + s * 0.72 * math.cos(a), cy - s * 0.12 + s * 0.72 * math.sin(a)) for a in np.linspace(a1, a0, 40)]
    d.polygon(outer + inner, fill=(255, 221, 60), outline=(190, 150, 20), width=6)
    for p in (outer[0], outer[-1]):
        d.ellipse([p[0] - 14, p[1] - 14, p[0] + 14, p[1] + 14], fill=(90, 60, 20))

def strawberry(d, cx, cy, s, seeds=True):
    pts = [(cx + s * 0.95 * math.sin(t) * (1 - 0.35 * (1 - math.cos(t)) / 2), cy - s * 0.5 * math.cos(t) + s * 0.55 * (1 - math.cos(t)) / 2 * 1.4)
           for t in np.linspace(-math.pi, math.pi, 120)]
    d.polygon(pts, fill=(230, 40, 60))
    if seeds:
        rng = random.Random(3)
        for _ in range(26):
            x, y = cx + rng.uniform(-0.7, 0.7) * s, cy + rng.uniform(-0.3, 0.9) * s
            if d.im.getpixel((int(x), int(y)))[:3] == (230, 40, 60):
                d.ellipse([x - 7, y - 10, x + 7, y + 10], fill=(255, 230, 120))
    for k in range(5):
        a = math.pi + k * math.pi / 4
        d.ellipse([cx + 0.45 * s * math.cos(a) - 50, cy - 0.55 * s + 0.2 * s * math.sin(a) - 22,
                   cx + 0.45 * s * math.cos(a) + 50, cy - 0.55 * s + 0.2 * s * math.sin(a) + 22], fill=(60, 170, 70))

def snowflake(d, cx, cy, R, rot, col, w=10):
    for k in range(6):
        a = rot + k * math.pi / 3
        d.line([cx, cy, cx + R * math.cos(a), cy + R * math.sin(a)], fill=col, width=w)
        for frac in (0.45, 0.7):
            bx, by = cx + R * frac * math.cos(a), cy + R * frac * math.sin(a)
            for sgn in (-1, 1):
                b = a + sgn * math.pi / 4
                d.line([bx, by, bx + R * 0.28 * math.cos(b), by + R * 0.28 * math.sin(b)], fill=col, width=max(2, w - 3))

def follow_button(d, cx, cy, s):
    f = ImageFont.truetype(F_BOLD, max(1, int(80 * s)))
    d.rounded_rectangle([cx - 300 * s, cy - 85 * s, cx + 300 * s, cy + 85 * s], int(85 * s) or 1, fill=(255, 0, 0))
    d.text((cx, cy), "FOLLOW", font=f, fill=WHITE, anchor="mm")

def flower(d, cx, cy, s, rot=0.0):
    for k in range(6):
        a = rot + k * math.pi / 3
        px, py = cx + s * 0.55 * math.cos(a), cy + s * 0.55 * math.sin(a)
        d.ellipse([px - s * 0.38, py - s * 0.38, px + s * 0.38, py + s * 0.38], fill=(255, 150, 200))
    d.ellipse([cx - s * 0.32, cy - s * 0.32, cx + s * 0.32, cy + s * 0.32], fill=(255, 214, 10))

def label_circle(d, cx, cy, r, text, fill, fg, size):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    f = ImageFont.truetype(F_BOLD, size)
    d.text((cx, cy), text, font=f, fill=fg, anchor="mm")

# ---------------- captions ----------------
def caption(img, lines, t0, t, size, cy, hl=(), per_word=0.1):
    d = ImageDraw.Draw(img)
    fnt = ImageFont.truetype(F_BOLD, size)
    while max(d.textlength(l, font=fnt) for l in lines) > W - 140 and size > 40:  # auto-fit width
        size -= 4; fnt = ImageFont.truetype(F_BOLD, size)
    lh = int(size * 1.18)
    y0 = cy - lh * len(lines) / 2
    idx = 0
    hl = {h.upper() for h in hl}
    for li, line in enumerate(lines):
        words = line.split()
        sp = d.textlength(" ", font=fnt)
        widths = [d.textlength(w, font=fnt) for w in words]
        x = (W - (sum(widths) + sp * (len(words) - 1))) / 2
        for w, ww in zip(words, widths):
            p = (t - t0 - idx * per_word) / 0.22
            idx += 1
            if p > 0:
                s = pop(p)
                col = YELLOW if w.strip(".,!?…").upper() in hl else WHITE
                layer = Image.new("RGBA", (int(ww) + 40, lh + 40), (0, 0, 0, 0))
                ImageDraw.Draw(layer).text((20, 20), w, font=fnt, fill=col, stroke_width=max(4, size // 14), stroke_fill=(0, 0, 0))
                if abs(s - 1) > 0.01:
                    layer = layer.resize((max(1, int(layer.width * s)), max(1, int(layer.height * s))), Image.LANCZOS)
                img.alpha_composite(layer, (int(x + ww / 2 - layer.width / 2), int(y0 + li * lh + lh / 2 - layer.height / 2)))
            x += ww + sp

# ---------------- voice ----------------
_kokoro = None
def tts(text, path, voice="af_heart", speed=1.15):
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(f"{TTS_DIR}/kokoro-v1.0.onnx", f"{TTS_DIR}/voices-v1.0.bin")
    a, sr = _kokoro.create(text, voice=voice, speed=speed, lang="en-us")
    sf.write(path, a, sr)
    return len(a) / sr

# ---------------- music ----------------
def music(dur, cuts, chords, path):
    ts = np.arange(int(SR * dur)) / SR
    audio = np.zeros_like(ts)
    seg = dur / len(chords)
    for ci, ch in enumerate(chords):
        m = (ts >= ci * seg) & (ts < (ci + 1) * seg + 0.3)
        env = np.clip((ts - ci * seg) / 0.3, 0, 1) * np.clip(((ci + 1) * seg + 0.3 - ts) / 0.4, 0, 1)
        for f in ch:
            audio += m * env * 0.05 * (np.sin(2 * np.pi * f * ts) + 0.3 * np.sin(4 * np.pi * f * ts))
        for n in range(int(seg / 0.25) + 1):
            st = ci * seg + n * 0.25
            mm = (ts >= st) & (ts < st + 0.6)
            audio += mm * 0.09 * np.exp(-(ts - st) * 7) * np.sin(2 * np.pi * ch[n % 3] * 2 * (ts - st))
    rng = np.random.default_rng(1)
    noise = np.convolve(rng.standard_normal(len(ts)), np.ones(30) / 30, mode="same")
    for st in cuts:
        mm = (ts >= st) & (ts < st + 0.45)
        audio += mm * 0.5 * noise * np.sin(np.pi * np.clip((ts - st) / 0.45, 0, 1))
    audio = audio / np.max(np.abs(audio)) * 0.8
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((audio * 32767).astype(np.int16).tobytes())

# ---------------- render ----------------
def render(spec, out, work):
    os.makedirs(work, exist_ok=True)
    random.seed(7)
    # 1) voice each scene; scene length = voice + padding
    starts, t = [], 0.0
    for i, sc in enumerate(spec["scenes"]):
        sc["vo_path"] = f"{work}/vo_{i}.wav"
        sc["vo_len"] = tts(sc["voice"], sc["vo_path"], spec.get("voice", "af_heart"), spec.get("speed", 1.15))
        sc["start"] = t
        sc["dur"] = sc["vo_len"] + (0.55 if i < len(spec["scenes"]) - 1 else 0.9)
        t += sc["dur"]
    MIN_DUR = spec.get("min_dur", 15.0)
    if t < MIN_DUR:  # stretch pauses evenly so the Short is never under the minimum
        extra = (MIN_DUR - t) / len(spec["scenes"])
        t = 0.0
        for sc in spec["scenes"]:
            sc["start"] = t; sc["dur"] += extra; t += sc["dur"]
    dur = round(t, 2)
    n = int(dur * FPS)

    top, bot = np.array(spec["bg"][0]), np.array(spec["bg"][1])
    g = np.linspace(0, 1, H)[:, None]
    arr = (top * (1 - g) + bot * g).astype(np.uint8)
    bg = Image.fromarray(np.repeat(arr[:, None, :], W, axis=1).reshape(H, W, 3)).convert("RGBA")
    parts = [dict(x=random.uniform(0, W), y=random.uniform(0, H), r=random.uniform(2, 6),
                  v=random.uniform(-90, -30) if spec.get("bubbles") else random.uniform(60, 180),
                  ph=random.uniform(0, 6.28)) for _ in range(110)]

    def frame(i):
        t = i / FPS
        img = bg.copy()
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for p in parts:
            y = (p["y"] + p["v"] * t) % (H + 20) - 10
            x = p["x"] + 25 * math.sin(t * 1.3 + p["ph"])
            if spec.get("bubbles"):
                ld.ellipse([x - p["r"] * 2, y - p["r"] * 2, x + p["r"] * 2, y + p["r"] * 2], outline=(255, 255, 255, 110), width=3)
            else:
                ld.ellipse([x - p["r"], y - p["r"], x + p["r"], y + p["r"]], fill=(255, 255, 255, 70))
        img.alpha_composite(layer)
        sc = next(s for s in reversed(spec["scenes"]) if t >= s["start"])
        lt = t - sc["start"]
        vis = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sc["draw"](ImageDraw.Draw(vis), vis, lt)
        a = ease(lt / 0.35)  # fade/slide each visual in
        if a < 1:
            vis = vis.transform(vis.size, Image.AFFINE, (1, 0, 0, 0, 1, -60 * (1 - a)))
            vis.putalpha(vis.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(vis)
        caption(img, sc["lines"], sc["start"] + 0.05, t, sc.get("size", 104), sc.get("cy", 620), sc.get("hl", ()))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([60, 120, 60 + (W - 120) * t / dur, 132], 6, fill=(*YELLOW, 230))
        return img.convert("RGB")

    # 2) audio: music bed + voice lines
    music(dur, [s["start"] for s in spec["scenes"]], spec["chords"], f"{work}/music.wav")
    inputs, filt = ["-i", f"{work}/music.wav"], []
    for k, s in enumerate(spec["scenes"]):
        ms = int((s["start"] + 0.15) * 1000)
        inputs += ["-i", s["vo_path"]]
        filt.append(f"[{k + 2}]adelay={ms}|{ms}[v{k}]")
    nv = len(spec["scenes"])
    filt.append("".join(f"[v{k}]" for k in range(nv)) + f"amix=inputs={nv}:normalize=0,volume=1.6,aformat=channel_layouts=mono[vo]")
    filt.append("[1]volume=0.28[mu];[mu][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")

    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", *inputs, "-filter_complex", ";".join(filt),
                          "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-t", str(dur), "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    thumbs = []
    for i in range(n):
        fr = frame(i)
        p.stdin.write(fr.tobytes())
        for s in spec["scenes"]:
            if i == int((s["start"] + s["dur"] * 0.8) * FPS):
                thumbs.append(fr.resize((540, 960)))
    p.stdin.close(); p.wait()
    sheet = Image.new("RGB", (540 * len(thumbs), 960))
    for k, th in enumerate(thumbs): sheet.paste(th, (540 * k, 0))
    sheet.save(f"{work}/sheet.png")
    return dur
