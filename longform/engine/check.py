"""FILM=slug python3 check.py plan            timing, clips that are too short, footage used twice, length, opening
   FILM=slug python3 check.py film FILE       final checks on the finished file (must say PASS before anything is uploaded)"""
from core import *
def planned():
    P,T=plan(); bad=0; U={}; g=sum(1 for b in P for s in b["shots"] if "g" in s); sh=sum(len(b["shots"]) for b in P)
    print(f"length {int(T//60)}:{T%60:04.1f}  beats {len(P)}  shots {sh}  graphics {g}  average shot {T/sh:.1f}s")
    for b in P:
        for s in b["shots"]:
            if "g" in s: continue
            if s["warn"]: print("  ",b["i"],s["id"],s["warn"]); bad+="TOO LONG" in s["warn"]
            if s["n"]<30: print("  ",b["i"],s["id"],"very short shot",s["n"]); 
            if s["n"]>25*11: print("  ",b["i"],s["id"],f"long shot {s['n']/25:.0f}s: split it")
            a,e=s["ss"],s["ss"]+s["n"]*s["sp"]/s["f"]
            for (i2,a2,e2,z2) in U.get(s["id"],[]):
                o=min(e,e2)-max(a,a2)
                if o>.6: print("  ",b["i"],s["id"],f"repeats {o:.1f}s already seen in beat {i2}")
            U.setdefault(s["id"],[]).append((b["i"],a,e,s["z"]))
    many=[(k,len(v)) for k,v in U.items() if len(v)>4]; print("   used more than 4 times:",many) if many else None
    for b in P:
        g0=next((sum(s["n"] for s in b["shots"][:q])/25 for q,s in enumerate(b["shots"]) if "g" in s),None)
        if b["ch"] and g0 is not None and g0<5.5: print("  ",b["i"],"chapter title covers a graphic: give the title its own line"); bad+=1
    k=next((b["t"]+sum(s["n"] for s in b["shots"][:q])/25 for b in P for q,s in enumerate(b["shots"]) if s.get("g") and FILM.GFX[s["g"]]["kind"]=="title"),None); print(f"title card at {k:.0f}s" if k else "NO TITLE CARD")
    w=len(P[0]["text"].split()); print(f"first line: {w} words, {P[0]['n']/25:.1f}s"); 
    if w>14: print("   FIRST LINE TOO LONG: 14 words at most"); bad+=1
    if k and k>45: print("   TITLE TOO LATE: hook must be under 45 s"); bad+=1
    if T>870: print("   TOO LONG FOR BUFFER (15 min)"); bad+=1
    print("PLAN OK" if not bad else f"PLAN HAS {bad} PROBLEMS"); return bad
def film(p):
    from concurrent.futures import ThreadPoolExecutor; import re; P,T=plan(); bad=[]; nf=sum(b["n"] for b in P)
    o=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_packets","-show_entries","stream=codec_type,width,height,nb_read_packets:format=duration,size","-of","json",p])); v=[s for s in o["streams"] if s["codec_type"]=="video"][0]; d=float(o["format"]["duration"]); mb=int(o["format"]["size"])/1e6
    if (v["width"],v["height"])!=(1920,1080): bad.append("size")
    if int(v["nb_read_packets"])!=nf: bad.append(f"frames {v['nb_read_packets']} wanted {nf}")
    if abs(d-T)>.3: bad.append(f"duration {d} wanted {T}")
    N=8; q=d/N                                        # one full decode, in 8 pieces, looking for errors, black and frozen picture
    def piece(k): return subprocess.run(["ffmpeg","-nostdin","-hide_banner","-threads","1","-ss",f"{k*q:.2f}","-t",f"{q+1:.2f}","-i",p,"-an","-vf","scale=480:-2,blackdetect=d=1.2:pix_th=.06,freezedetect=n=-58dB:d=2.5","-f","null","-"],capture_output=True,text=True).stderr
    with ThreadPoolExecutor(4) as e: R=list(e.map(piece,range(N)))
    for k,r in enumerate(R):
        for m in re.finditer(r"black_start:([\d.]+).*?black_duration:([\d.]+)",r):
            if k*q+float(m[1])<d-3: bad.append(f"black {float(m[2]):.1f}s at {k*q+float(m[1]):.0f}s")
        for m in re.finditer(r"freeze_start: ([\d.]+)",r): bad.append(f"frozen picture at {k*q+float(m[1]):.0f}s")
        for m in re.finditer(r"(?i)(error while decoding|corrupt|invalid data).*",r): bad.append(m[0][:80])
    a=subprocess.run(["ffmpeg","-nostdin","-hide_banner","-i",p,"-vn","-af","ebur128=peak=true,silencedetect=n=-60dB:d=1.5","-f","null","-"],capture_output=True,text=True).stderr; I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",a)[-1]); pk=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",a)[-1])
    if not -24<I<-13: bad.append(f"loudness {I}")
    if pk>-.3: bad.append(f"clipping {pk}")
    s=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",a) if float(x)<d-4]
    if s: bad.append(f"silence at {s}")
    print(f"{p}: {d:.1f}s {mb:.1f}MB {v['nb_read_packets']} frames loudness {I} peak {pk}"); print("PASS" if not bad else "FAIL: "+"; ".join(bad)); return bad
c=sys.argv[1]; sys.exit(bool(planned() if c=="plan" else film(sys.argv[2])))
