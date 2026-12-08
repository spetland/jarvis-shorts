"""Premium Short: "Snow isn't actually white" built on a real CC0 macro photograph.
Cinematic Ken Burns moves, grading, bokeh, film grain, glints, light-dispersion effects,
karaoke captions synced to the voiceover, and a mixed soundtrack (music bed with ducking,
wind ambience, whooshes, chimes). Free tools only.
Usage: python3 snow_premium.py PHOTO.jpg OUT.mp4 WORKDIR"""
import math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from short_engine import tts

PHOTO, OUT, WORK = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(WORK, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 48000
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
YELLOW = (255, 214, 10)
rng = random.Random(11)

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)          # smoothstep
def eout(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

# ---------------------------------------------------------------- photo + grade
src = Image.open(PHOTO).convert("RGB")
a = np.asarray(src).astype(np.float32) / 255.0
a = np.clip((a - 0.5) * 1.12 + 0.5, 0, 1)                      # contrast
a = a * np.array([0.94, 0.99, 1.06])                            # cool, wintry tint
a = np.clip(a, 0, 1) ** 0.95
graded = Image.fromarray((a * 255).astype(np.uint8))
graded = graded.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
IW, IH = graded.size
soft = graded.filter(ImageFilter.GaussianBlur(28))

# bright points on the snow for glints (image coords)
lum = np.asarray(graded.convert("L").resize((IW // 4, IH // 4))).astype(np.float32)
cand = np.argwhere(lum > 236)
rng_np = np.random.default_rng(3)
glints = [(int(x) * 4, int(y) * 4, rng.uniform(0, 6.28), rng.uniform(0.6, 1.4))
          for y, x in cand[rng_np.choice(len(cand), size=min(70, len(cand)), replace=False)]] if len(cand) else []

def crop(img, cx, cy, w):
    """9:16 crop of width w centered at (cx, cy), clamped, resized to the frame."""
    h = w * 16 / 9
    w = min(w, IW, IH * 9 / 16); h = w * 16 / 9
    x0 = min(max(cx - w / 2, 0), IW - w); y0 = min(max(cy - h / 2, 0), IH - h)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)), (x0, y0, w / W)

def kb(img, t, a_, b_):
    e = ease(t)
    return crop(img, *(a_[k] + (b_[k] - a_[k]) * e for k in range(3)))

# ---------------------------------------------------------------- reusable layers
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
vign = Image.fromarray((np.clip((r - 0.55) / 0.6, 0, 1) ** 1.6 * 200).astype(np.uint8), "L")
VIGNETTE = Image.new("RGBA", (W, H), (4, 10, 24, 255)); VIGNETTE.putalpha(vign)
GRAIN = []
for k in range(6):
    n = np.random.default_rng(k).normal(128, 26, (H // 2, W // 2)).clip(0, 255).astype(np.uint8)
    GRAIN.append(Image.fromarray(n, "L").resize((W, H), Image.NEAREST).convert("RGB"))

def sprite_bokeh(rad, alpha):
    s = Image.new("RGBA", (rad * 4, rad * 4), (0, 0, 0, 0))
    ImageDraw.Draw(s).ellipse([rad, rad, rad * 3, rad * 3], fill=(235, 245, 255, alpha))
    return s.filter(ImageFilter.GaussianBlur(rad * 0.35))
BOKEH = [dict(x=rng.uniform(-50, W + 50), y=rng.uniform(0, H), sp=sprite_bokeh(r_, al), v=v, sway=rng.uniform(0, 6.28))
         for r_, al, v in [(rng.choice([10, 14, 22, 34, 50]), rng.randint(40, 110), rng.uniform(40, 140)) for _ in range(34)]]
def sprite_star(size):
    s = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    c = size
    for ang, ln in ((0, 1.0), (90, 1.0), (45, 0.45), (135, 0.45)):
        dx, dy = math.cos(math.radians(ang)) * size * ln, math.sin(math.radians(ang)) * size * ln
        d.line([c - dx, c - dy, c + dx, c + dy], fill=(255, 255, 255, 255), width=3)
    s = s.filter(ImageFilter.GaussianBlur(1.6))
    d = ImageDraw.Draw(s); d.ellipse([c - 5, c - 5, c + 5, c + 5], fill=(255, 255, 255, 255))
    return s
STAR = sprite_star(46)

def add(base, layer):  # additive blend (light)
    return ImageChops.add(base, layer)

def draw_bokeh(img, t, strength=1.0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for b in BOKEH:
        y = (b["y"] + b["v"] * t) % (H + 300) - 150
        x = b["x"] + 30 * math.sin(t * 0.7 + b["sway"])
        lay.alpha_composite(b["sp"], (int(x - b["sp"].width / 2), int(y - b["sp"].height / 2)))
    if strength < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * strength)))
    img.alpha_composite(lay)

def draw_glints(img, t, xf, intensity=1.0):
    x0, y0, sc = xf
    lay = Image.new("RGB", (W, H), (0, 0, 0))
    for gx, gy, ph, sp in glints:
        fx, fy = (gx - x0) / sc, (gy - y0) / sc
        if not (-40 < fx < W + 40 and -40 < fy < H + 40): continue
        tw = max(0.0, math.sin(t * 3.2 * sp + ph)) ** 6 * intensity
        if tw < 0.05: continue
        s = STAR.resize((max(4, int(STAR.width * (0.4 + 0.6 * tw))),) * 2)
        s.putalpha(s.getchannel("A").point(lambda v: int(v * tw)))
        lay.paste(s.convert("RGB"), (int(fx - s.width / 2), int(fy - s.height / 2)), s)
    return add(img.convert("RGB"), lay).convert("RGBA")

SPECTRUM = [(255, 60, 60), (255, 150, 40), (255, 225, 60), (80, 220, 110), (60, 160, 255), (110, 90, 255), (190, 90, 255)]
def light_rays(t_in, t_merge, origin=(140, 620), hit=(560, 960)):
    """White beam enters, hits a crystal, fans out into a spectrum; t_merge>0 pulls the fan back into white."""
    lay = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(lay)
    p = eout(t_in / 0.7)
    ex, ey = origin[0] + (hit[0] - origin[0]) * p, origin[1] + (hit[1] - origin[1]) * p
    d.line([origin, (ex, ey)], fill=(255, 255, 255), width=16)
    if t_in > 0.7:
        q = eout((t_in - 0.7) / 0.8)
        m = ease(t_merge)
        for k, c in enumerate(SPECTRUM):
            ang = math.radians(28 + (k - 3) * 7.5 * (1 - m))
            ln = 1200 * q
            col = tuple(int(c[j] + (255 - c[j]) * m) for j in range(3))
            d.line([hit, (hit[0] + ln * math.cos(ang), hit[1] + ln * math.sin(ang))], fill=col, width=int(20 + 20 * m))
    glow = lay.filter(ImageFilter.GaussianBlur(18))
    return add(glow, lay.filter(ImageFilter.GaussianBlur(3)))

def glacier_frame(t):
    """Animated deep-ice scene: blue absorption gradient, slow caustics, light shafts, suspended bubbles."""
    g = np.linspace(0, 1, H)[:, None]
    base = np.array([150, 225, 255]) * (1 - g) + np.array([4, 40, 110]) * g
    c = (np.sin(xx / 70 + t * 0.9) + np.sin((xx + yy) / 95 - t * 0.7) + np.sin(yy / 60 + t * 0.5)) / 3
    caust = (np.clip(c, 0, 1) ** 3 * 70)[..., None] * (1 - g[..., None] * 0.8)
    arr = np.clip(base[:, None, :] + caust, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr).convert("RGBA")
    shafts = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(shafts)
    for k in range(6):
        x = 120 + k * 170 + 40 * math.sin(t * 0.4 + k)
        sd.polygon([(x - 18, 0), (x + 18, 0), (x + 160, H), (x + 60, H)], fill=60)
    shafts = shafts.filter(ImageFilter.GaussianBlur(30))
    lay = Image.new("RGBA", (W, H), (220, 245, 255, 0)); lay.putalpha(shafts)
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for k in range(40):
        bx = (k * 137) % W; by = (k * 389 + t * (20 + k % 5 * 8)) % H
        rr = 3 + k % 4 * 2
        d.ellipse([bx - rr, H - by - rr, bx + rr, H - by + rr], outline=(230, 250, 255, 150), width=2)
    return img

# ---------------------------------------------------------------- script
FX, FY = 1037, 998           # the crystal in the photo
SCENES = [
    dict(voice="Snow isn't actually white.", hl={"WHITE"}, kind="hook",
         cam=((IW / 2, IH / 2, 1150), (IW / 2 + 20, IH / 2 + 10, 980))),
    dict(voice="Every single snowflake is made of clear, see-through ice.", hl={"CLEAR", "SEE-THROUGH"}, kind="photo",
         cam=((FX - 120, FY + 60, 900), (FX, FY, 470))),
    dict(voice="But snow is millions of tiny crystals piled together.", hl={"MILLIONS"}, kind="glint",
         cam=((520, 1100, 760), (700, 1150, 900))),
    dict(voice="Light bounces off every surface, scattering every color of the rainbow.", hl={"EVERY", "RAINBOW."}, kind="rays",
         cam=((IW / 2, IH / 2, 1150), (IW / 2, IH / 2, 1100))),
    dict(voice="Mixed back together, all those colors look white to your eyes.", hl={"WHITE"}, kind="merge",
         cam=((IW / 2, IH / 2, 1100), (IW / 2, IH / 2, 1000))),
    dict(voice="Pack it into thick glacier ice, and the red light gets absorbed, so it glows blue.", hl={"BLUE."}, kind="glacier"),
    dict(voice="Follow for a new fact every day.", hl={"FOLLOW"}, kind="outro",
         cam=((FX, FY, 520), (IW / 2, IH / 2, 1150))),
]

# ---------------------------------------------------------------- voice + timing
def load_wav(p):
    import soundfile as sf
    d, sr = sf.read(p, dtype="float32")
    if d.ndim > 1: d = d.mean(1)
    n = int(len(d) * SR / sr)
    return np.interp(np.linspace(0, len(d) - 1, n), np.arange(len(d)), d).astype(np.float32)

t = 0.0
for i, s in enumerate(SCENES):
    p = f"{WORK}/vo_{i}.wav"; tts(s["voice"], p, "af_heart", 1.05)
    v = load_wav(p)
    env = np.abs(v) > 0.02; nz = np.nonzero(env)[0]
    lead, tail = (nz[0] / SR, nz[-1] / SR) if len(nz) else (0, len(v) / SR)
    s.update(audio=v, start=t, vo_at=t + 0.25, speak=(lead, tail))
    s["dur"] = 0.25 + len(v) / SR + (0.35 if i < len(SCENES) - 1 else 0.9)
    words = s["voice"].split(); w = np.array([len(x) + 1.5 for x in words]); c = np.cumsum(w) / w.sum()
    ws = [s["vo_at"] + lead + (tail - lead) * (c[k] - w[k] / w.sum()) for k in range(len(words))]
    s["words"] = list(zip(words, ws))
    t += s["dur"]
DUR = t; N = int(DUR * FPS)
print(f"duration {DUR:.2f}s, {N} frames")

# caption chunks: <=3 words / <=16 chars, break after punctuation
for s in SCENES:
    chunks, cur = [], []
    for wd, ws in s["words"]:
        cur.append((wd, ws))
        if len(cur) == 3 or sum(len(x) for x, _ in cur) > 13 or wd[-1] in ",.":
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    s["chunks"] = chunks

CAP = ImageFont.truetype(F_BOLD, 92)
_band = np.zeros((H, 1), np.float32)
_band[:, 0] = np.exp(-((np.arange(H) - 1230) / 170.0) ** 2) * 120
BAND = Image.new("RGBA", (W, H), (0, 0, 0, 255)); BAND.putalpha(Image.fromarray(np.repeat(_band, W, 1).astype(np.uint8), "L"))
def caption(img, s, tt):
    chunk = None
    for ch in s["chunks"]:
        if tt >= ch[0][1] - 0.05: chunk = ch
    if chunk is None: return
    since = tt - chunk[0][1]
    sc = 0.9 + 0.1 * eout(since / 0.14)
    lay = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    words = [w for w, _ in chunk]; sp = d.textlength(" ", font=CAP)
    widths = [d.textlength(w, font=CAP) for w in words]; x = (W - sum(widths) - sp * (len(words) - 1)) / 2
    shadow = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow)
    xs = x
    for (w, ws), ww in zip(chunk, widths):
        active = tt >= ws - 0.03
        key = w.strip(",.?!").upper() in {h.strip(",.") for h in s["hl"]} or w.upper() in s["hl"]
        col = YELLOW if (active and key) else (255, 255, 255, 255 if active else 150)
        sd.text((xs, 92), w, font=CAP, fill=(0, 0, 0, 230), stroke_width=8, stroke_fill=(0, 0, 0, 230))
        d.text((xs, 86), w, font=CAP, fill=col, stroke_width=4, stroke_fill=(10, 16, 30, 255))
        xs += ww + sp
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    shadow.alpha_composite(lay); lay = shadow
    if sc < 0.999:
        lay = lay.resize((int(W * sc), int(260 * sc)), Image.LANCZOS)
    img.alpha_composite(lay, (int((W - lay.width) / 2), int(1230 - lay.height / 2)))

TAG = ImageFont.truetype(F_SEMI, 40)
def tag(img, tt):
    a_ = ease(tt / 0.4) * (1 - ease((tt - 2.4) / 0.4))
    if a_ <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    txt = "DID YOU KNOW?"; tw = d.textlength(txt, font=TAG)
    d.rounded_rectangle([W / 2 - tw / 2 - 34, 250, W / 2 + tw / 2 + 34, 330], 40, fill=(255, 255, 255, 40), outline=(255, 255, 255, 120), width=2)
    d.text((W / 2, 290), txt, font=TAG, fill=(255, 255, 255), anchor="mm")
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a_)))
    img.alpha_composite(lay)

def follow(img, tt):
    p = eout((tt - 0.3) / 0.5)
    if p <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w_, h_ = 470 * p, 120
    d.rounded_rectangle([W / 2 - w_ / 2, 1480, W / 2 + w_ / 2, 1480 + h_], 60, fill=(255, 0, 0, 235))
    if p > 0.7: d.text((W / 2, 1540), "FOLLOW", font=ImageFont.truetype(F_BOLD, 58), fill=(255, 255, 255), anchor="mm")
    img.alpha_composite(lay)

# ---------------------------------------------------------------- frame renderer
def scene_frame(s, lt, gt):
    k, u = s["kind"], lt / s["dur"]
    if k == "glacier":
        img = glacier_frame(gt)
    else:
        base = soft if k in ("rays", "merge") else graded
        fr, xf = kb(base, u, *s["cam"])
        img = fr.convert("RGBA")
        if k in ("rays", "merge"):
            img = Image.blend(img, Image.new("RGBA", (W, H), (6, 14, 30, 255)), 0.45)
            rays = light_rays(lt if k == "rays" else 3, 0 if k == "rays" else lt / 1.6)
            img = add(img.convert("RGB"), rays).convert("RGBA")
            if k == "merge":
                fl = max(0.0, 1 - abs(lt - 1.7) / 0.6)
                if fl > 0: img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), fl * 0.75)
        if k in ("glint", "hook", "outro", "photo"):
            img = draw_glints(img, gt, xf, 1.0 if k == "glint" else 0.45)
    draw_bokeh(img, gt, 0.55 if k != "glacier" else 0.25)
    return img

def frame(i):
    gt = i / FPS
    idx = max(j for j, s in enumerate(SCENES) if gt >= s["start"])
    s = SCENES[idx]; lt = gt - s["start"]
    img = scene_frame(s, lt, gt)
    if idx > 0 and lt < 0.4:                                   # crossfade from previous scene
        p = SCENES[idx - 1]
        img = Image.blend(scene_frame(p, p["dur"] + lt, gt), img, ease(lt / 0.4))
    img.alpha_composite(VIGNETTE)
    rgb = img.convert("RGB")
    rgb = Image.blend(rgb, ImageChops.overlay(rgb, GRAIN[i % len(GRAIN)]), 0.12)
    img = rgb.convert("RGBA")
    img.alpha_composite(BAND)
    if idx == 0: tag(img, lt)
    caption(img, s, gt)
    if s["kind"] == "outro": follow(img, lt)
    if gt < 0.5: img = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), img, ease(gt / 0.5))
    return img.convert("RGB")

# ---------------------------------------------------------------- soundtrack
n = int(DUR * SR); ts = np.arange(n) / SR
def tone(f, dur, decay, partials=((1, 1.0), (2, 0.35), (3, 0.12), (4.2, 0.06))):
    tt = np.arange(int(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * m * tt) for m, a in partials) * np.exp(-tt * decay)
music = np.zeros(n)
prog = [[220.0, 277.18, 329.63, 415.30], [185.0, 220.0, 277.18, 369.99], [146.83, 220.0, 293.66, 369.99], [164.81, 246.94, 329.63, 415.30]]
bar = 2.4
for b in range(int(DUR / bar) + 1):
    ch = prog[b % 4]; st = int(b * bar * SR)
    pad = sum(np.sin(2 * np.pi * f * 0.5 * ts[:int(bar * 1.3 * SR)] + k) for k, f in enumerate(ch)) * 0.05
    env = np.minimum(1, np.arange(len(pad)) / (0.6 * SR)) * np.minimum(1, (len(pad) - np.arange(len(pad))) / (0.8 * SR))
    seg = (pad * env)[: max(0, n - st)]; music[st:st + len(seg)] += seg
    for k in range(8):                                          # soft piano-like arpeggio
        f = ch[[0, 2, 1, 3, 2, 1, 3, 2][k]] * 2
        p0 = st + int(k * bar / 8 * SR); nt = tone(f, 1.6, 3.2) * 0.07
        nt = nt[: max(0, n - p0)]; music[p0:p0 + len(nt)] += nt
ir_len = int(1.2 * SR)                                          # simple reverb via FFT convolution
ir = np.random.default_rng(5).normal(0, 1, ir_len) * np.exp(-np.arange(ir_len) / (0.35 * SR)); ir[0] = 4; ir /= np.abs(ir).sum() / 6
L = 1 << int(math.ceil(math.log2(n + ir_len)))
music = np.fft.irfft(np.fft.rfft(music, L) * np.fft.rfft(ir, L), L)[:n]

voice = np.zeros(n)
for s in SCENES:
    p0 = int(s["vo_at"] * SR); v = s["audio"][: max(0, n - p0)]; voice[p0:p0 + len(v)] += v
voice = voice / (np.abs(voice).max() + 1e-9) * 0.9
venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / (0.25 * SR), mode="same")
duck = 1 - 0.55 * np.clip(venv / 0.05, 0, 1)

brown = np.cumsum(np.random.default_rng(9).normal(0, 1, n)); brown -= np.convolve(brown, np.ones(4800) / 4800, mode="same")
wind = brown / (np.abs(brown).max() + 1e-9) * (0.6 + 0.4 * np.sin(2 * np.pi * ts / 7.3)) * 0.12

sfx = np.zeros(n); noise = np.random.default_rng(2).normal(0, 1, n)
for s in SCENES[1:]:                                            # whoosh into each scene
    p0 = int((s["start"] - 0.25) * SR); ln = int(0.6 * SR)
    seg = np.convolve(noise[p0:p0 + ln], np.ones(12) / 12, mode="same") * np.sin(np.pi * np.arange(ln) / ln) ** 2 * 0.22
    sfx[p0:p0 + len(seg)] += seg
boom = np.sin(2 * np.pi * 48 * ts[:SR]) * np.exp(-ts[:SR] * 5) * 0.5; sfx[:SR] += boom
for s in SCENES:
    if s["kind"] in ("glint", "merge"):                         # sparkle chimes
        for k, f in enumerate([1760, 2349, 2637, 3520]):
            p0 = int((s["start"] + 0.3 + k * 0.12) * SR); c_ = tone(f, 1.2, 5, ((1, 1), (2.76, 0.3))) * 0.05
            c_ = c_[: max(0, n - p0)]; sfx[p0:p0 + len(c_)] += c_

mix = voice * 1.0 + music / (np.abs(music).max() + 1e-9) * 0.30 * duck + wind + sfx
fade = np.minimum(1, (n - np.arange(n)) / (0.8 * SR)); mix *= fade
mix = np.tanh(mix * 1.1) / np.tanh(1.1) * 0.92
with wave.open(f"{WORK}/mix.wav", "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((mix * 32767).astype(np.int16).tobytes())

# ---------------------------------------------------------------- encode
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-i", f"{WORK}/mix.wav", "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-tune", "grain", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p",
                      "-c:a", "aac", "-b:a", "192k", "-t", f"{DUR:.2f}", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
marks = {int((s["start"] + s["dur"] * 0.6) * FPS) for s in SCENES}
thumbs = []
for i in range(N):
    fr = frame(i); p.stdin.write(fr.tobytes())
    if i in marks: thumbs.append(fr.resize((360, 640)))
p.stdin.close(); p.wait()
sheet = Image.new("RGB", (360 * len(thumbs), 640))
for k, th in enumerate(thumbs): sheet.paste(th, (360 * k, 0))
sheet.save(f"{WORK}/sheet.png")
print("done", OUT)
