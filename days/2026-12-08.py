"""Day file 2026-12-08 (already posted manually). Example of the day-file format Jarvis writes each morning."""
import math
from short_engine import *

CX = W / 2

# ---------- Video 2: Octopus ----------
def oct1(d, img, lt):
    for k, x in enumerate((CX - 300, CX, CX + 300)):
        s = 110 * pop((lt - 0.25 * k) / 0.3) if lt > 0.25 * k else 0
        if s > 0: heart(d, x, 1250, s, (255, 70, 90))

def oct2(d, img, lt):
    for x, gx in ((CX - 220, 160), (CX + 220, W - 160)):
        heart(d, x, 1150, 80, (255, 70, 90))
        for j in range(4):  # gills: wavy lines
            pts = [(gx + 40 * math.sin(yy / 30 + lt * 6 + j), 1300 + yy) for yy in range(0, 260, 10)]
            d.line([(px + (j - 1.5) * 30, py) for px, py in pts], fill=(255, 150, 170), width=8)
        fr = ease(lt / 0.8)
        d.line([x, 1240, x + (gx - x) * fr, 1240 + 80 * fr], fill=(255, 255, 255, 200), width=10)
    label = ImageFont.truetype(F_BOLD, 56)
    d.text((CX, 1660), "GILLS", font=label, fill=(255, 150, 170), anchor="mm")

def oct3(d, img, lt):
    s = 150 + 12 * math.sin(lt * 9)  # beating heart
    heart(d, CX, 1250, s, (255, 70, 90))

def oct4(d, img, lt):
    r = 150 * pop(lt / 0.4)
    drop(d, CX, 1330, r, (40, 120, 255))

def oct5(d, img, lt):
    label_circle(d, CX, 1250, 190 * pop(lt / 0.4), "Cu", (196, 112, 60), WHITE, int(150 * pop(lt / 0.4)) or 1)
    d.text((CX, 1530), "COPPER", font=ImageFont.truetype(F_BOLD, 64), fill=(230, 160, 110), anchor="mm")

def oct6(d, img, lt):
    heart(d, CX, 1250, 150, (120, 120, 140))  # stopped heart, greyed out
    if lt > 0.5:
        a = int(255 * ease((lt - 0.5) / 0.3))
        d.rounded_rectangle([CX - 70, 1150, CX - 25, 1330], 12, fill=(255, 255, 255, a))
        d.rounded_rectangle([CX + 25, 1150, CX + 70, 1330], 12, fill=(255, 255, 255, a))

def cta(d, img, lt):
    follow_button(d, CX, 1250, pop(lt / 0.4) * (1 + 0.03 * math.sin(lt * 8)))

OCTOPUS = dict(
    bg=((10, 30, 60), (0, 80, 110)), bubbles=True,
    chords=[[196.0, 246.94, 293.66], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]],
    scenes=[
        dict(lines=["An octopus has", "THREE hearts."], hl={"THREE"}, size=124, voice="An octopus has three hearts.", draw=oct1),
        dict(lines=["Two pump blood", "to its GILLS..."], hl={"GILLS"}, voice="Two pump blood to its gills,", draw=oct2),
        dict(lines=["...and one pumps it", "to the whole BODY."], hl={"BODY"}, voice="and one pumps it to the whole body.", draw=oct3),
        dict(lines=["And its blood", "is BLUE."], hl={"BLUE"}, size=130, voice="And its blood is blue.", draw=oct4),
        dict(lines=["It's based on", "COPPER, not iron."], hl={"COPPER"}, voice="It's based on copper, not iron.", draw=oct5),
        dict(lines=["And when it SWIMS,", "its main heart", "STOPS beating."], hl={"SWIMS", "STOPS"}, voice="And when it swims, its main heart stops beating.", draw=oct6),
        dict(lines=["Follow for a new", "fact EVERY day."], hl={"EVERY"}, voice="Follow for a new fact every day!", draw=cta),
    ])

# ---------- Video 3: Bananas are berries ----------
def ban1(d, img, lt):
    banana(d, CX, 1050, 330 * pop(lt / 0.4))
    if lt > 0.7: check(d, CX + 300, 1550, 90 * pop((lt - 0.7) / 0.3))

def ban2(d, img, lt):
    strawberry(d, CX, 1250, 260)
    if lt > 0.6: xmark(d, CX, 1300, 170 * pop((lt - 0.6) / 0.3))

def ban3(d, img, lt):
    flower(d, CX, 1250, 230 * pop(lt / 0.4), lt * 0.5)

def ban4(d, img, lt):
    r = 240
    d.ellipse([CX - r, 1260 - r, CX + r, 1260 + r], fill=(255, 240, 190), outline=(255, 221, 60), width=26)
    for k in range(3):
        a = k * 2 * math.pi / 3 + math.pi / 2
        d.line([CX, 1260, CX + 110 * math.cos(a), 1260 + 110 * math.sin(a)], fill=(220, 200, 150), width=10)
    for k in range(9):
        a = k * 2 * math.pi / 9
        if lt > 0.4 + k * 0.06:
            d.ellipse([CX + 70 * math.cos(a) - 12, 1260 + 70 * math.sin(a) - 12, CX + 70 * math.cos(a) + 12, 1260 + 70 * math.sin(a) + 12], fill=(60, 40, 20))
    d.text((CX, 1580), "banana, sliced", font=ImageFont.truetype(F_BOLD, 52), fill=(255, 240, 190), anchor="mm")

def ban5(d, img, lt):
    strawberry(d, CX, 1230, 280 * (1 + 0.04 * math.sin(lt * 6)))

def ban6(d, img, lt):
    # grapes
    for k, (dx, dy) in enumerate([(0, 0), (-45, -55), (45, -55), (-90, -110), (0, -110), (90, -110), (-45, -165), (45, -165)]):
        if lt > k * 0.04: d.ellipse([260 + dx - 42, 1400 + dy - 42, 260 + dx + 42, 1400 + dy + 42], fill=(130, 60, 180))
    # tomato
    if lt > 0.3:
        d.ellipse([CX - 120, 1170, CX + 120, 1400], fill=(240, 60, 40))
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.5
            d.line([CX, 1180, CX + 60 * math.cos(a), 1180 + 40 * math.sin(a) + 20], fill=(60, 170, 70), width=14)
    # avocado
    if lt > 0.6:
        d.ellipse([820 - 110, 1180, 820 + 110, 1440], fill=(70, 120, 40))
        d.ellipse([820 - 85, 1205, 820 + 85, 1415], fill=(200, 225, 120))
        d.ellipse([820 - 50, 1300, 820 + 50, 1400], fill=(130, 80, 40))

def cta(d, img, lt):
    follow_button(d, CX, 1250, pop(lt / 0.4) * (1 + 0.03 * math.sin(lt * 8)))

BANANA = dict(
    bg=((40, 14, 50), (110, 30, 70)),
    chords=[[261.63, 329.63, 392.0], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]],
    scenes=[
        dict(lines=["Bananas are", "BERRIES."], hl={"BERRIES"}, size=130, voice="Bananas are berries.", draw=ban1),
        dict(lines=["Strawberries", "are NOT."], hl={"NOT"}, size=130, voice="Strawberries are not.", draw=ban2),
        dict(lines=["A true berry grows", "from ONE flower..."], hl={"ONE"}, voice="A true berry grows from one flower,", draw=ban3),
        dict(lines=["...with its seeds", "INSIDE."], hl={"INSIDE"}, size=118, voice="with its seeds inside.", draw=ban4),
        dict(lines=["Strawberries wear", "theirs on the", "OUTSIDE."], hl={"OUTSIDE"}, size=104, voice="Strawberries wear theirs on the outside.", draw=ban5),
        dict(lines=["Grapes, tomatoes, and", "even AVOCADOS", "are berries too."], hl={"AVOCADOS"}, voice="Grapes, tomatoes, and even avocados are berries too.", draw=ban6),
        dict(lines=["Follow for a new", "fact EVERY day."], hl={"EVERY"}, voice="Follow for a new fact every day!", draw=cta),
    ])

ICE = (150, 210, 255)
def sn1(d, img, lt): snowflake(d, CX, 1200, 240 * (1 + 0.04 * lt), lt * 0.4, (*ICE, 220))
def sn2(d, img, lt): snowflake(d, CX, 1200, 250, 0.2 + lt * 0.3, (255, 255, 255, 230), w=6)
def sn3(d, img, lt):
    crystals = [(380, 1150), (700, 1050), (560, 1330), (820, 1380), (300, 1450)]
    for cx, cy in crystals: snowflake(d, cx, cy, 70, lt * 0.5, (*ICE, 220), w=5)
    path = [(80, 860)] + crystals + [(1000, 1620)]
    prog = ease(lt / 2.2) * (len(path) - 1)
    for k in range(len(path) - 1):
        if k + 1 <= prog: d.line([path[k], path[k + 1]], fill=(255, 240, 150, 230), width=9)
        elif k < prog:
            fr = prog - k; a, b = path[k], path[k + 1]
            d.line([a, (a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr)], fill=(255, 240, 150, 230), width=9)
def sn4(d, img, lt):
    cols = [(255, 59, 48), (255, 149, 0), (255, 214, 10), (52, 199, 89), (0, 122, 255), (175, 82, 222)]
    m = ease((lt - 0.5) / 1.0)
    for k, c in enumerate(cols):
        x0 = 140 + k * 140; xx = x0 + (CX - 70 - x0) * m
        cc = tuple(int(c[j] + (255 - c[j]) * m) for j in range(3))
        d.rounded_rectangle([xx, 1000, xx + 130, 1500], 30, fill=(*cc, 235))
def sn5(d, img, lt):
    r = 260 * ease(lt / 0.5)
    d.ellipse([CX - r, 1200 - r, CX + r, 1200 + r], fill=(255, 255, 255, 50))
    snowflake(d, CX, 1200, 200, lt * 0.6, (255, 255, 255, 255), w=12)
def sn6(d, img, lt):
    s_ = ease(lt / 0.5)
    for k, col in enumerate([(210, 240, 255), (120, 190, 240), (40, 120, 210)]):
        off = k * 90
        d.polygon([(150 + off * 0.5, 1600), (CX, 1000 + off * s_), (W - 150 - off * 0.5, 1600)], fill=(*col, 255))
def cta(d, img, lt):
    follow_button(d, CX, 1250, pop(lt / 0.4) * (1 + 0.03 * math.sin(lt * 8)))

SNOW = dict(
    bg=((8, 14, 38), (22, 48, 92)),
    chords=[[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66], [164.81, 207.65, 246.94]],
    scenes=[
        dict(lines=["SNOW ISN'T", "WHITE."], hl={"WHITE"}, size=150, cy=700, voice="Snow isn't actually white.", draw=sn1),
        dict(lines=["Every snowflake is", "actually CLEAR ice."], hl={"CLEAR"}, voice="Every snowflake is made of clear ice.", draw=sn2),
        dict(lines=["Light bounces off", "MILLIONS of", "tiny crystals..."], hl={"MILLIONS"}, cy=560, voice="Light bounces off millions of tiny crystals,", draw=sn3),
        dict(lines=["...mixing EVERY", "color together."], hl={"EVERY"}, voice="mixing every color together.", draw=sn4),
        dict(lines=["So your brain", "sees WHITE."], hl={"WHITE"}, size=130, voice="So your brain sees white.", draw=sn5),
        dict(lines=["Pack it into thick", "glacier ice, and", "it turns BLUE."], hl={"BLUE"}, cy=560, voice="Pack it into thick glacier ice, and it turns blue.", draw=sn6),
        dict(lines=["Follow for a new", "fact EVERY day."], hl={"EVERY"}, voice="Follow for a new fact every day!", draw=cta),
    ])


VIDEOS = [
    dict(slug="snow", style="simple", spec=SNOW,
         title="Snow Isn't Actually White ❄️ #shorts",
         description="Every snowflake is clear ice, so why does snow look white? 🤯 Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #science #snow",
         sources=[]),  # posted before source logging began
    dict(slug="octopus", style="simple", spec=OCTOPUS,
         title="An Octopus Has 3 Hearts (and Blue Blood) 🐙 #shorts",
         description="Two hearts for the gills, one for the body, and one of them stops when it swims 😳 Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #animals #octopus",
         sources=[]),  # posted before source logging began
    dict(slug="banana", style="simple", spec=BANANA,
         title="Bananas Are Berries… Strawberries Aren't 🍌🍓 #shorts",
         description="Botany is weird. Avocados are berries too 🥑 Which one surprised you most? 👇 Follow for a new fact every day!",
         hashtags="#shorts #didyouknow #facts #food #funfacts",
         sources=[]),  # posted before source logging began
]
