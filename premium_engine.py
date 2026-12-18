"""Jarvis PREMIUM Short engine: real photos + cinematic motion + karaoke captions + full sound mix.

A video spec looks like:
    SPEC = dict(
        photos={"flake": "photos/2026-12-08/flake.jpg"},      # name -> local file (public-domain / CC0 only)
        music=0,                                              # 0-3: chord progression / mood
        particles="snow",                                     # "snow" | "dust" | "bubbles" | "stars" | None
        scenes=[
            dict(voice="Snow isn't actually white.", hl={"WHITE"},
                 bg="flake", cam=((0.5, 0.5, 1.0), (0.51, 0.5, 0.85)), fx=["glints"]),
            dict(voice="...", hl={...}, bg="ice"),            # animated background instead of a photo
            ...
        ])
- bg: a photo name, or an animated background: "ice", "space", "ocean", "sunset".
- cam: Ken Burns move (start, end); each is (cx, cy, w) with cx, cy = 0..1 position in the photo and
  w = 0..1 crop width (1.0 = widest 9:16 crop the photo allows; smaller = more zoom; don't go below ~0.35).
- fx (optional list): "glints" (twinkles on bright spots), "rays" (white beam splits into a rainbow),
  "merge" (rainbow merges back to white with a flash), "dim" (darken + blur the photo so overlays read).
- draw (optional): function(d, img, lt) drawing extra graphics (ImageDraw d on an RGBA layer, lt = seconds into scene).
The engine always adds the outro scene ("Follow for a new fact every day!") and enforces >= 15 s.
"""
import math, os, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
from short_engine import tts

W, H, FPS, SR = 1080, 1920, 30, 48000
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
YELLOW = (255, 214, 10)
OUTRO_VOICE = "Follow for a new fact every day!"
OUTRO_LINES = ["Follow for a new", "fact every day!"]
MIN_DUR = 15.0

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def eout(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

# ------------------------------------------------------------------ shared layers (built once)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((_xx - W / 2) / (W * 0.62)) ** 2 + ((_yy - H / 2) / (H * 0.62)) ** 2)
VIGNETTE = Image.new("RGBA", (W, H), (4, 10, 24, 255))
VIGNETTE.putalpha(Image.fromarray((np.clip((_r - 0.55) / 0.6, 0, 1) ** 1.6 * 200).astype(np.uint8), "L"))
GRAIN = [Image.fromarray(np.random.default_rng(k).normal(128, 26, (H // 2, W // 2)).clip(0, 255).astype(np.uint8), "L")
         .resize((W, H), Image.NEAREST).convert("RGB") for k in range(6)]
_band = np.exp(-((np.arange(H) - 1230) / 170.0) ** 2)[:, None] * 120
BAND = Image.new("RGBA", (W, H), (0, 0, 0, 255)); BAND.putalpha(Image.fromarray(np.repeat(_band, W, 1).astype(np.uint8), "L"))
CAP = ImageFont.truetype(F_BOLD, 92)
TAGF = ImageFont.truetype(F_SEMI, 40)
OUTF = ImageFont.truetype(F_BOLD, 104)
BTNF = ImageFont.truetype(F_BOLD, 58)
HOOKF = ImageFont.truetype(F_BOLD, 112)
HOOK_FONTS = {z: ImageFont.truetype(F_BOLD, z) for z in (112, 98, 86, 76)}
_top = (np.clip(1 - np.linspace(0, 1, 900), 0, 1) ** 1.5 * 170).reshape(-1, 1)
TOPSHADE = Image.new("RGBA", (W, 900), (0, 0, 0, 255)); TOPSHADE.putalpha(Image.fromarray(np.repeat(_top, W, 1).astype(np.uint8), "L"))

def _star(size):
    s = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(s); c = size
    for ang, ln in ((0, 1.0), (90, 1.0), (45, 0.45), (135, 0.45)):
        dx, dy = math.cos(math.radians(ang)) * size * ln, math.sin(math.radians(ang)) * size * ln
        d.line([c - dx, c - dy, c + dx, c + dy], fill=(255, 255, 255, 255), width=3)
    s = s.filter(ImageFilter.GaussianBlur(1.6)); ImageDraw.Draw(s).ellipse([c - 5, c - 5, c + 5, c + 5], fill=(255, 255, 255, 255))
    return s
STAR = _star(46)
SPECTRUM = [(255, 60, 60), (255, 150, 40), (255, 225, 60), (80, 220, 110), (60, 160, 255), (110, 90, 255), (190, 90, 255)]

def add(base, layer): return ImageChops.add(base, layer)

# ------------------------------------------------------------------ photos
class Photo:
    def __init__(self, path):
        src = Image.open(path).convert("RGB")
        a = np.asarray(src).astype(np.float32) / 255.0
        a = np.clip((a - 0.5) * 1.1 + 0.5, 0, 1) ** 0.96                       # gentle contrast
        self.img = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 60, 2))
        self.w, self.h = self.img.size
        self.soft = self.img.filter(ImageFilter.GaussianBlur(28))
        lum = np.asarray(self.img.convert("L").resize((self.w // 4, self.h // 4))).astype(np.float32)
        cand = np.argwhere(lum > 236); rg = random.Random(3)
        pick = rg.sample(list(range(len(cand))), min(70, len(cand))) if len(cand) else []
        self.glints = [(int(cand[k][1]) * 4, int(cand[k][0]) * 4, rg.uniform(0, 6.28), rg.uniform(0.6, 1.4)) for k in pick]

    def frame(self, cam_a, cam_b, u, soft=False):
        cx, cy, wf = (cam_a[k] + (cam_b[k] - cam_a[k]) * ease(u) for k in range(3))
        maxw = min(self.w, self.h * 9 / 16)
        w = max(0.2, min(1.0, wf)) * maxw; h = w * 16 / 9
        x0 = min(max(cx * self.w - w / 2, 0), self.w - w); y0 = min(max(cy * self.h - h / 2, 0), self.h - h)
        src = self.soft if soft else self.img
        return src.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h)).convert("RGBA"), (x0, y0, w / W)

def draw_glints(img, t, ph, xf, intensity):
    x0, y0, sc = xf; lay = Image.new("RGB", (W, H), (0, 0, 0))
    for gx, gy, p0, sp in ph.glints:
        fx, fy = (gx - x0) / sc, (gy - y0) / sc
        if not (-40 < fx < W + 40 and -40 < fy < H + 40): continue
        tw = max(0.0, math.sin(t * 3.2 * sp + p0)) ** 6 * intensity
        if tw < 0.05: continue
        s = STAR.resize((max(4, int(STAR.width * (0.4 + 0.6 * tw))),) * 2)
        s.putalpha(s.getchannel("A").point(lambda v: int(v * tw)))
        lay.paste(s.convert("RGB"), (int(fx - s.width / 2), int(fy - s.height / 2)), s)
    return add(img.convert("RGB"), lay).convert("RGBA")

def light_rays(t_in, t_merge, origin=(140, 620), hit=(560, 960)):
    lay = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(lay)
    p = eout(t_in / 0.7)
    d.line([origin, (origin[0] + (hit[0] - origin[0]) * p, origin[1] + (hit[1] - origin[1]) * p)], fill=(255, 255, 255), width=16)
    if t_in > 0.7:
        q, m = eout((t_in - 0.7) / 0.8), ease(t_merge)
        for k, c in enumerate(SPECTRUM):
            ang = math.radians(28 + (k - 3) * 7.5 * (1 - m)); ln = 1200 * q
            col = tuple(int(c[j] + (255 - c[j]) * m) for j in range(3))
            d.line([hit, (hit[0] + ln * math.cos(ang), hit[1] + ln * math.sin(ang))], fill=col, width=int(20 + 20 * m))
    return add(lay.filter(ImageFilter.GaussianBlur(18)), lay.filter(ImageFilter.GaussianBlur(3)))

# ------------------------------------------------------------------ animated backgrounds
def anim_bg(kind, t):
    g = np.linspace(0, 1, H)[:, None]
    pal = dict(ice=((150, 225, 255), (4, 40, 110)), ocean=((40, 140, 190), (2, 18, 50)),
               space=((20, 14, 50), (2, 2, 10)), sunset=((255, 170, 90), (70, 20, 80)))[kind]
    base = np.array(pal[0]) * (1 - g) + np.array(pal[1]) * g
    arr = base[:, None, :].repeat(W, 1)
    if kind in ("ice", "ocean"):
        c = (np.sin(_xx / 70 + t * 0.9) + np.sin((_xx + _yy) / 95 - t * 0.7) + np.sin(_yy / 60 + t * 0.5)) / 3
        arr = arr + (np.clip(c, 0, 1) ** 3 * 70)[..., None] * (1 - g[..., None] * 0.8)
    if kind == "space":
        neb = (np.sin(_xx / 230 + 1.3) * np.sin(_yy / 310 + t * 0.05) + 1) / 2
        arr = arr + (neb ** 3)[..., None] * np.array([90, 40, 130])
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    if kind in ("ice", "ocean", "sunset"):
        sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
        for k in range(6):
            x = 120 + k * 170 + 40 * math.sin(t * 0.4 + k)
            sd.polygon([(x - 18, 0), (x + 18, 0), (x + 160, H), (x + 60, H)], fill=60)
        lay = Image.new("RGBA", (W, H), (230, 245, 255, 0)); lay.putalpha(sh.filter(ImageFilter.GaussianBlur(30)))
        img.alpha_composite(lay)
    if kind == "space":
        rg = random.Random(4)
        for _ in range(220):
            x, y, b = rg.uniform(0, W), rg.uniform(0, H), rg.uniform(0.3, 1)
            a = int(255 * b * (0.6 + 0.4 * math.sin(t * rg.uniform(1, 3) + x)))
            r = 1 + 2 * b; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
    return img

# ------------------------------------------------------------------ particles
def make_particles(kind, rng):
    if not kind: return []
    def spr(rad, alpha, col):
        s = Image.new("RGBA", (rad * 4, rad * 4), (0, 0, 0, 0))
        if kind == "bubbles": ImageDraw.Draw(s).ellipse([rad, rad, rad * 3, rad * 3], outline=(*col, alpha), width=max(2, rad // 6))
        else: ImageDraw.Draw(s).ellipse([rad, rad, rad * 3, rad * 3], fill=(*col, alpha))
        return s.filter(ImageFilter.GaussianBlur(rad * (0.15 if kind == "bubbles" else 0.35)))
    col = dict(snow=(235, 245, 255), dust=(255, 225, 170), bubbles=(220, 245, 255), stars=(255, 255, 255))[kind]
    vs = dict(snow=(40, 140), dust=(-15, 15), bubbles=(-140, -50), stars=(-8, 8))[kind]
    out = []
    for _ in range(34):
        rad = rng.choice([10, 14, 22, 34, 50]) if kind != "stars" else rng.choice([4, 6, 8])
        out.append(dict(x=rng.uniform(-50, W + 50), y=rng.uniform(0, H), v=rng.uniform(*vs), sw=rng.uniform(0, 6.28),
                        sp=spr(rad, rng.randint(40, 110), col)))
    return out

def draw_particles(img, parts, t, strength):
    if not parts: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for b in parts:
        y = (b["y"] + b["v"] * t) % (H + 300) - 150; x = b["x"] + 30 * math.sin(t * 0.7 + b["sw"])
        lay.alpha_composite(b["sp"], (int(x - b["sp"].width / 2), int(y - b["sp"].height / 2)))
    if strength < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * strength)))
    img.alpha_composite(lay)

# ------------------------------------------------------------------ captions
def chunk_words(words):
    chunks, cur = [], []
    for wd, ws in words:
        cur.append((wd, ws))
        if len(cur) == 3 or sum(len(x) for x, _ in cur) > 13 or wd[-1] in ",.!?":
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    return chunks

def is_key(w, hl): return w.strip(",.!?").upper() in {h.strip(",.!?").upper() for h in hl}

def text_line(d, sd, words, y, font, tt, hl, dim=150):
    sp = d.textlength(" ", font=font); widths = [d.textlength(w, font=font) for w, _ in words]
    x = (W - sum(widths) - sp * (len(words) - 1)) / 2
    for (w, ws), ww in zip(words, widths):
        active = tt >= ws - 0.03
        col = YELLOW if (active and is_key(w, hl)) else (255, 255, 255, 255 if active else dim)
        sd.text((x, y + 6), w, font=font, fill=(0, 0, 0, 230), stroke_width=8, stroke_fill=(0, 0, 0, 230))
        d.text((x, y), w, font=font, fill=col, stroke_width=4, stroke_fill=(10, 16, 30, 255))
        x += ww + sp

def caption(img, s, tt):
    chunk = None
    for ch in s["chunks"]:
        if tt >= ch[0][1] - 0.05: chunk = ch
    if chunk is None: return
    sc = 0.9 + 0.1 * eout((tt - chunk[0][1]) / 0.14)
    lay = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, 260), (0, 0, 0, 0))
    text_line(ImageDraw.Draw(lay), ImageDraw.Draw(sh), chunk, 86, CAP, tt, s["hl"])
    sh = sh.filter(ImageFilter.GaussianBlur(10)); sh.alpha_composite(lay); lay = sh
    if sc < 0.999: lay = lay.resize((int(W * sc), int(260 * sc)), Image.LANCZOS)
    img.alpha_composite(lay, (int((W - lay.width) / 2), int(1230 - lay.height / 2)))

def outro_text(img, s, tt, lt):
    """Full CTA on screen the whole time; each word lights up as it is spoken."""
    a = ease(lt / 0.3)
    lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    d, sd = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    words = s["words"]; n1 = len(OUTRO_LINES[0].split())
    text_line(d, sd, words[:n1], 40, OUTF, tt, s["hl"], dim=170)
    text_line(d, sd, words[n1:], 40 + 128, OUTF, tt, s["hl"], dim=170)
    sh = sh.filter(ImageFilter.GaussianBlur(10)); sh.alpha_composite(lay)
    if a < 1: sh.putalpha(sh.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(sh, (0, 1030))
    p = eout((lt - 0.4) / 0.5)
    if p > 0:
        b = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bw = 470 * p; bd.rounded_rectangle([W / 2 - bw / 2, 1500, W / 2 + bw / 2, 1620], 60, fill=(255, 0, 0, 235))
        if p > 0.7: bd.text((W / 2, 1560), "FOLLOW", font=BTNF, fill=(255, 255, 255), anchor="mm")
        img.alpha_composite(b)

def tag(img, lt):
    a = ease(lt / 0.4) * (1 - ease((lt - 2.4) / 0.4))
    if a <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    txt = "DID YOU KNOW?"; tw = d.textlength(txt, font=TAGF)
    d.rounded_rectangle([W / 2 - tw / 2 - 34, 250, W / 2 + tw / 2 + 34, 330], 40, fill=(255, 255, 255, 40), outline=(255, 255, 255, 120), width=2)
    d.text((W / 2, 290), txt, font=TAGF, fill=(255, 255, 255), anchor="mm")
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a))); img.alpha_composite(lay)

def wrap_words(d, words, font, maxw):
    lines, cur = [], []
    for w in words:
        if cur and d.textlength(" ".join(cur + [w]), font=font) > maxw: lines.append(cur); cur = []
        cur.append(w)
    if cur: lines.append(cur)
    return lines

def hook_title(img, text, hl, lt, dur, y0=250):
    """The hook, big and bold at the top from the very first frame (so nobody sees an empty screen)."""
    a = 1 - ease((lt - (dur - 0.3)) / 0.3)
    if a <= 0: return
    img.alpha_composite(TOPSHADE.copy() if a >= 1 else Image.fromarray((np.array(TOPSHADE) * [1, 1, 1, a]).astype(np.uint8)), (0, 0))
    lay = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, 700), (0, 0, 0, 0))
    d, sd = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    for size in (112, 98, 86, 76):                          # shrink rather than drop words: never cut the hook off
        font = HOOK_FONTS[size]; lines = wrap_words(d, text.split(), font, (W - 150) / 1.07)
        if len(lines) <= 3: break
    y = 40; lh = int(size * 1.18)
    for ln in lines:
        sp = d.textlength(" ", font=font); widths = [d.textlength(w, font=font) for w in ln]
        x = (W - sum(widths) - sp * (len(ln) - 1)) / 2
        for w, ww in zip(ln, widths):
            col = YELLOW if is_key(w, hl) else (255, 255, 255, 255)
            sd.text((x, y + 8), w, font=font, fill=(0, 0, 0, 235), stroke_width=10, stroke_fill=(0, 0, 0, 235))
            d.text((x, y), w, font=font, fill=col, stroke_width=5, stroke_fill=(10, 16, 30, 255))
            x += ww + sp
        y += lh
    sh = sh.filter(ImageFilter.GaussianBlur(10)); sh.alpha_composite(lay)
    sc = 1.07 - 0.07 * eout(lt / 0.18)                      # quick "pop" in (stays inside the frame)
    if sc > 1.001: sh = sh.resize((int(W * sc), int(700 * sc)), Image.LANCZOS)
    if a < 1: sh.putalpha(sh.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(sh, (int((W - sh.width) / 2), int(y0 - (sh.height - 700) / 2)))

# ------------------------------------------------------------------ audio helpers
def load_wav(p):
    import soundfile as sf
    d, sr = sf.read(p, dtype="float32")
    if d.ndim > 1: d = d.mean(1)
    n = int(len(d) * SR / sr)
    return np.interp(np.linspace(0, len(d) - 1, n), np.arange(len(d)), d).astype(np.float32)

def tone(f, dur, decay, partials=((1, 1.0), (2, 0.35), (3, 0.12), (4.2, 0.06))):
    tt = np.arange(int(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * m * tt) for m, a in partials) * np.exp(-tt * decay)

PROGS = [
    [[220.0, 277.18, 329.63, 415.30], [185.0, 220.0, 277.18, 369.99], [146.83, 220.0, 293.66, 369.99], [164.81, 246.94, 329.63, 415.30]],
    [[196.0, 246.94, 293.66, 369.99], [164.81, 196.0, 246.94, 329.63], [130.81, 196.0, 261.63, 329.63], [146.83, 220.0, 293.66, 369.99]],
    [[261.63, 329.63, 392.0, 493.88], [220.0, 261.63, 329.63, 392.0], [174.61, 220.0, 261.63, 349.23], [196.0, 246.94, 293.66, 392.0]],
    [[146.83, 174.61, 220.0, 261.63], [116.54, 146.83, 174.61, 220.0], [130.81, 164.81, 196.0, 246.94], [110.0, 138.59, 164.81, 220.0]],
]

def soundtrack(scenes, dur, music_idx, path):
    n = int(dur * SR); ts = np.arange(n) / SR; music = np.zeros(n); bar = 2.4; prog = PROGS[music_idx % 4]
    for b in range(int(dur / bar) + 1):
        ch = prog[b % 4]; st = int(b * bar * SR)
        ln = int(bar * 1.3 * SR); pad = sum(np.sin(2 * np.pi * f * 0.5 * ts[:ln] + k) for k, f in enumerate(ch)) * 0.05
        env = np.minimum(1, np.arange(ln) / (0.6 * SR)) * np.minimum(1, (ln - np.arange(ln)) / (0.8 * SR))
        seg = (pad * env)[: max(0, n - st)]; music[st:st + len(seg)] += seg
        for k in range(8):
            f = ch[[0, 2, 1, 3, 2, 1, 3, 2][k]] * 2; p0 = st + int(k * bar / 8 * SR)
            nt = (tone(f, 1.6, 3.2) * 0.07)[: max(0, n - p0)]; music[p0:p0 + len(nt)] += nt
    irl = int(1.2 * SR); ir = np.random.default_rng(5).normal(0, 1, irl) * np.exp(-np.arange(irl) / (0.35 * SR)); ir[0] = 4; ir /= np.abs(ir).sum() / 6
    L = 1 << int(math.ceil(math.log2(n + irl)))
    music = np.fft.irfft(np.fft.rfft(music, L) * np.fft.rfft(ir, L), L)[:n]
    voice = np.zeros(n)
    for s in scenes:
        p0 = int(s["vo_at"] * SR); v = s["audio"][: max(0, n - p0)]; voice[p0:p0 + len(v)] += v
    voice = voice / (np.abs(voice).max() + 1e-9) * 0.9
    venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / (0.25 * SR), mode="same")
    duck = 1 - 0.55 * np.clip(venv / 0.05, 0, 1)
    brown = np.cumsum(np.random.default_rng(9).normal(0, 1, n)); brown -= np.convolve(brown, np.ones(4800) / 4800, mode="same")
    amb = brown / (np.abs(brown).max() + 1e-9) * (0.6 + 0.4 * np.sin(2 * np.pi * ts / 7.3)) * 0.10
    sfx = np.zeros(n); noise = np.random.default_rng(2).normal(0, 1, n)
    for s in scenes[1:]:
        p0 = max(0, int((s["start"] - 0.25) * SR)); ln = int(0.6 * SR)
        seg = np.convolve(noise[p0:p0 + ln], np.ones(12) / 12, mode="same") * np.sin(np.pi * np.arange(len(noise[p0:p0 + ln])) / ln) ** 2 * 0.22
        sfx[p0:p0 + len(seg)] += seg
    sfx[:SR] += np.sin(2 * np.pi * 48 * ts[:SR]) * np.exp(-ts[:SR] * 5) * 0.5
    for s in scenes:
        if any(f in s.get("fx", []) for f in ("glints", "merge")):
            for k, f in enumerate([1760, 2349, 2637, 3520]):
                p0 = int((s["start"] + 0.3 + k * 0.12) * SR); c_ = (tone(f, 1.2, 5, ((1, 1), (2.76, 0.3))) * 0.05)[: max(0, n - p0)]
                sfx[p0:p0 + len(c_)] += c_
    mix = voice + music / (np.abs(music).max() + 1e-9) * 0.30 * duck + amb + sfx
    mix *= np.minimum(1, (n - np.arange(n)) / (0.8 * SR)); mix = np.tanh(mix * 1.1) / np.tanh(1.1) * 0.92
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((mix * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------ render
def render(spec, out, work, voice="af_heart", speed=1.1):
    os.makedirs(work, exist_ok=True)
    rng = random.Random(11)
    photos = {k: Photo(v) for k, v in spec.get("photos", {}).items()}
    scenes = [dict(s) for s in spec["scenes"]]
    first = scenes[0]
    hook_text = spec.get("hook_text") or first["voice"]
    outro = dict(voice=OUTRO_VOICE, hl={"FOLLOW", "NEW"}, bg=first["bg"], outro=True,
                 cam=tuple(reversed(first["cam"])) if "cam" in first else None, fx=["glints"] if first["bg"] in photos else [])
    scenes.append(outro)
    parts = make_particles(spec.get("particles", "snow"), rng)

    t = 0.0
    for i, s in enumerate(scenes):
        p = f"{work}/vo_{i}.wav"; tts(s["voice"], p, voice, speed); v = load_wav(p)
        nz = np.nonzero(np.abs(v) > 0.02)[0]; lead, tail = (nz[0] / SR, nz[-1] / SR) if len(nz) else (0, len(v) / SR)
        lead_in = 0.03 if i == 0 else 0.1                   # hook voice starts on the first frame
        s.update(audio=v, start=t, vo_at=t + lead_in, dur=lead_in + len(v) / SR + (0.18 if i < len(scenes) - 1 else 0.9))
        words = s["voice"].split(); wl = np.array([len(x) + 1.5 for x in words]); c = np.cumsum(wl) / wl.sum()
        s["words"] = [(words[k], s["vo_at"] + lead + (tail - lead) * (c[k] - wl[k] / wl.sum())) for k in range(len(words))]
        s["chunks"] = chunk_words(s["words"])
        s.setdefault("fx", []); s.setdefault("hl", set())
        t += s["dur"]
    if t < MIN_DUR:
        extra = (MIN_DUR - t) / len(scenes); t = 0.0
        for s in scenes:
            shift = t - s["start"]; s["start"] = t; s["vo_at"] += shift
            s["words"] = [(w, ws + shift) for w, ws in s["words"]]; s["chunks"] = chunk_words(s["words"])
            s["dur"] += extra; t += s["dur"]
    dur = t; n = int(dur * FPS)

    def scene_frame(s, lt, gt):
        u = lt / s["dur"]; fx = s["fx"]
        if s["bg"] in photos:
            ph = photos[s["bg"]]
            cam = s.get("cam") or ((0.5, 0.5, 1.0), (0.5, 0.5, 0.88))
            img, xf = ph.frame(cam[0], cam[1], u, soft=("dim" in fx or "rays" in fx or "merge" in fx))
            if any(f in fx for f in ("dim", "rays", "merge")):
                img = Image.blend(img, Image.new("RGBA", (W, H), (6, 14, 30, 255)), 0.45)
            if "rays" in fx or "merge" in fx:
                img = add(img.convert("RGB"), light_rays(lt if "rays" in fx else 3, lt / 1.6 if "merge" in fx else 0)).convert("RGBA")
                if "merge" in fx:
                    fl = max(0.0, 1 - abs(lt - 1.7) / 0.6)
                    if fl > 0: img = Image.blend(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), fl * 0.75)
            if "glints" in fx: img = draw_glints(img, gt, ph, xf, 1.0 if not s.get("outro") else 0.45)
        else:
            img = anim_bg(s["bg"], gt)
        if s.get("draw"):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s["draw"](ImageDraw.Draw(lay), lay, lt); img.alpha_composite(lay)
        draw_particles(img, parts, gt, 0.55 if s["bg"] in photos else 0.3)
        return img

    def frame(i):
        gt = i / FPS
        idx = max(j for j, s in enumerate(scenes) if gt >= s["start"]); s = scenes[idx]; lt = gt - s["start"]
        img = scene_frame(s, lt, gt)
        if idx > 0 and lt < 0.4:
            p = scenes[idx - 1]; img = Image.blend(scene_frame(p, p["dur"] + lt, gt), img, ease(lt / 0.4))
        img.alpha_composite(VIGNETTE)
        rgb = img.convert("RGB"); rgb = Image.blend(rgb, ImageChops.overlay(rgb, GRAIN[i % 6]), 0.12); img = rgb.convert("RGBA")
        img.alpha_composite(BAND)
        if idx == 0: hook_title(img, hook_text, first.get("hl", set()), lt, s["dur"])
        if s.get("outro"): outro_text(img, s, gt, lt)
        elif idx > 0: caption(img, s, gt)
        if gt < 0.3:                                        # punch-in on the first frames instead of a fade from black
            z = 1.12 - 0.12 * eout(gt / 0.3); cw, ch = int(W / z), int(H / z)
            img = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        return img.convert("RGB")

    soundtrack(scenes, dur, spec.get("music", 0), f"{work}/mix.wav")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", f"{work}/mix.wav", "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-tune", "grain",
                          "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-t", f"{dur:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    marks = sorted({int((s["start"] + s["dur"] * 0.6) * FPS) for s in scenes} | {n - 5})
    thumbs = []
    for i in range(n):
        fr = frame(i); p.stdin.write(fr.tobytes())
        if i in marks: thumbs.append(fr.resize((360, 640)))
    p.stdin.close(); p.wait()
    sheet = Image.new("RGB", (360 * len(thumbs), 640))
    for k, th in enumerate(thumbs): sheet.paste(th, (360 * k, 0))
    sheet.save(f"{work}/sheet.png")
    return round(dur, 2)
