"""Colour looks. A film gives every chapter its own look:  LOOKS={"open":"ember","WEEK 1":"gold",...}   (key = small title of the chapter)
One beat can switch look with fx="look:crimson". Pick colours that mean something in the story, and a different set from the last three films.
accent = lines, small titles, last word of big phrases; grad = bottom of giant type; grade = ffmpeg colour for the footage; sat = how much colour is left.
Extra: bars=True (wide cinema frame, for flashbacks), grain (old film)."""
def _h(s): return tuple(int(s[i:i+2],16) for i in(4,2,0))             # "RRGGBB" -> BGR
def L(accent,grad,grade="",sat=1.1,bars=False,grain=0): return dict(accent=_h(accent),grad=_h(grad),grade=grade,sat=sat,bars=bars,grain=grain)
LOOK=dict(
 ember   =L("FF9A3C","FF7A2E","colorbalance=rs=-.07:bs=.09:rh=.09:bh=-.10",1.18),          # orange light, teal shadows
 gold    =L("FFC93C","FFB020","colorbalance=rm=.05:bm=-.08:rh=.05:bh=-.10",1.28),          # late sun
 rose    =L("FF8FA3","FF6F91","colorbalance=rs=.06:gs=-.03:bs=.07:rm=.09:gm=-.05:bm=.04:rh=.05",1.15),    # tender, newborn
 coral   =L("FF6B5A","FF4D4D","colorbalance=rs=.03:rm=.06:bm=-.03:bs=.05",1.22),
 rust    =L("FF6A2B","E8431F","colorbalance=rs=.10:gs=-.02:rm=.14:gm=-.02:bm=-.15:bs=-.06:rh=.05:bh=-.10,eq=contrast=1.06",.88),   # heat, drought
 crimson =L("FF3B3B","C81E2B","colorbalance=rs=.05:rm=.05:gm=-.05:bm=-.02,eq=contrast=1.10:brightness=-.03",.62),   # danger
 midnight=L("5CC8FF","2F7BFF","colorbalance=rs=-.10:gs=-.02:bs=.13:rm=-.09:bm=.11,eq=contrast=1.08:brightness=-.045",.62),   # fear, night
 violet  =L("C79BFF","8E5BFF","colorbalance=rs=.03:gs=-.04:bs=.12:rm=.04:gm=-.05:bm=.07:rh=.06",.95),   # dusk, a decision
 memory  =L("F2DDB0","C99A5B","colorbalance=rm=.10:gm=.02:bm=-.10:rh=.05:bh=-.10",.22,bars=True,grain=9),   # the past
 storm   =L("6FE3E1","2BB5C9","colorbalance=rs=-.06:bs=.08:rm=-.05:gm=.02:bm=.05,eq=brightness=-.02",.45),   # before rain
 emerald =L("7CF29A","22C96B","colorbalance=gs=.02:gm=.05:bm=-.03:rh=.03:bh=-.05",1.38),   # life comes back
 aqua    =L("4FE0E6","16A8D8","colorbalance=rs=-.06:gs=.03:bs=.07:gm=.02:bm=.05",1.25),    # sea
 ice     =L("BFEFFF","6DB8FF","colorbalance=rs=-.05:bs=.07:rm=-.03:bm=.06:bh=.03",.85),    # snow
 sunset  =L("FF7E9D","FF8A3C","colorbalance=rs=.05:bs=.09:rm=.07:gm=-.02:rh=.08:bh=-.06",1.3),
 lime    =L("D6F24A","8FD61F","colorbalance=gm=.04:bm=-.07:rh=.03",1.25),
 clean   =L("FFFFFF","FFD27A","",1.12))
def vf(k):
    l=LOOK[k]; return ",".join(x for x in(f"eq=saturation={l['sat']}",l["grade"],f"noise=alls={l['grain']}:allf=t" if l["grain"] else "") if x)
