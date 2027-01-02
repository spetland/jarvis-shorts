"""FILM=slug python3 render.py [beat numbers]   renders changed beats, 4 at a time"""
import sys; from core import *; from concurrent.futures import ThreadPoolExecutor
GR="curves=master='0/0 .22/.185 .5/.5 .78/.815 1/1',colorbalance=rs=-.015:bs=.03:rh=.035:bh=-.045"
SRC=hashlib.md5(b"".join(open(f"{E}/{f}","rb").read() for f in("render.py","gfx.py","looks.py"))).hexdigest()
def key(b,last,nx): g=[s["gx"] for s in b["shots"] if "g" in s]; c=[FILM.GRADE.get(s["id"]) for s in b["shots"] if "id" in s]; return hashlib.md5((json.dumps([b["shots"],b["n"],b["ov"],b["ch"],b["fx"],b["look"],b["nl"],b["cue"],b["lead"],g,c,FILM.TIMELINE,last,nx],sort_keys=True,default=str)+SRC).encode()).hexdigest()
def block(b,last,nx):
    import gfx,cv2; from looks import LOOK,vf; gfx.use(b["look"]); LK=LOOK[b["look"]]; lv=","+vf(b["look"]); NC=12; cv2.setNumThreads(1); i=b["i"]; out=f"{WK}/seg/{i:03d}.mp4"; kf=out+".key"; k=key(b,last,nx)
    if os.path.exists(out) and os.path.exists(kf) and open(kf).read()==k: return 0
    if os.path.exists(kf): os.remove(kf)
    inp=[]; fl=[]; S=b["shots"]; N=len(S); soft="soft" in b["fx"]; dz=[8 if j<N-1 and (soft or "g" in S[j] or "g" in S[j+1]) and min(S[j]["n"],S[j+1]["n"])>24 else 0 for j in range(N)]; tail=",fps=25,settb=1/25"
    for j,s in enumerate(S):
        n=s["n"]+dz[j]
        if "g" in s:
            g=f"{WK}/seg/g_{i:03d}_{j}.mp4"; gfx.render(s["g"],s["n"],g,s["gx"]); inp+=["-i",g]; fl.append(f"[{j}:v]format=yuv420p,setsar=1,tpad=stop_mode=clone:stop_duration=2,setpts=N/25/TB,trim=end_frame={n}{tail}[s{j}]"); continue
        z,cx,cy=s["z"]; w,h=s["w"],s["h"]; cw=min(w,h*16/9)/z; ch=cw*9/16; x=min(max(0,w*cx-cw/2),w-cw); y=min(max(0,h*cy-ch/2),h-ch); inp+=["-threads","1","-ss",f"{s['ss']:.3f}","-t",f"{n*s['sp']/s['f']+.4:.3f}","-i",raw(s["id"])]
        f=f"[{j}:v]"+(f"select='not(mod(n,{s['sp']}))'," if s["sp"]>1 else "")+f"crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)}:exact=1,scale=1920:1080:flags=lanczos,setsar=1"+(","+FILM.GRADE[s["id"]] if s["id"] in FILM.GRADE else "")+(",unsharp=5:5:.5" if cw<1500 else "")
        fl.append(f+f",{GR}{lv},vignette=PI/7.5,format=yuv420p,tpad=stop_mode=clone:stop_duration=1,setpts=N/25/TB,trim=end_frame={n}{tail}[s{j}]")
    cur="s0"; pos=S[0]["n"]
    for j in range(1,N): fl.append(f"[{cur}][s{j}]xfade=transition=fade:duration=0.32:offset={pos/25:.2f}[x{j}]" if dz[j-1] else f"[{cur}][s{j}]concat=n=2:v=1{tail}[x{j}]"); cur=f"x{j}"; pos+=S[j]["n"]
    D=b["n"]/25; fx=[]
    BL=next((float(f[6:]) for f in b["fx"].split() if f[:6]=="bloom:"),None)      # fx="bloom:1.5": the picture starts almost grey and colour floods in from that second
    if BL is not None: fl.append(f"[{cur}]hue=s='0.12+0.98*min(max((t-{BL})/2.6,0),1)'[bl]"); cur="bl"
    if LK["bars"]: fl.append(f"[{cur}]drawbox=0:0:iw:132:black:fill,drawbox=0:ih-132:iw:132:black:fill[br]"); cur="br"
    if last: fx.append(f"fade=out:st={D-1.5:.2f}:d=1.5")
    ov=b["ch"] or b["ov"] or b["nl"] or ""; ex=["-c:v","libx264","-preset","veryfast","-crf","17","-g","50","-pix_fmt","yuv420p","-video_track_timescale","12800","-threads","1"]; tmp=f"{WK}/seg/t{i:03d}.mp4"
    fl.append(f"[{cur}]"+",".join((fx if not ov else [])+["tpad=stop_mode=clone:stop_duration=1","format=yuv420p"])+"[out]")
    r=subprocess.run(["ffmpeg","-nostdin","-y","-v","error"]+inp+["-filter_complex_threads","1","-filter_complex",";".join(fl),"-map","[out]","-frames:v",str(b["n"]),"-r","25"]+(["-c:v","libx264","-preset","ultrafast","-crf","8","-threads","1",tmp] if ov else ex+[out]),capture_output=True,text=True)
    if r.returncode: print("ERR",i,r.stderr[-500:],flush=True); return 1
    if ov:
        rd=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-i",tmp,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); wr=subprocess.Popen(["ffmpeg","-nostdin","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-"]+(["-vf",",".join(fx)] if fx else [])+ex+[out],stdin=subprocess.PIPE); bad=0
        for q in range(b["n"]):
            by=rd.stdout.read(1920*1080*3); t=q/25
            if len(by)<1920*1080*3: print("SHORT",i,q,flush=True); bad=1; break
            f=None; go=False; tail=b["n"]-q-1
            if b["ch"]: T=min(5.4,D-.9); f=(lambda f:gfx.ov_chapter(f,t-.3,T,b["ch"])); go=.3<=t<T+.3
            elif not b["ov"]: pass
            elif b["ov"][:6]=="WORDS|": f=(lambda f:gfx.ov_words(f,t,b["cue"],b["ov"],D)); go=True
            elif b["ov"]=="END": f=(lambda f:gfx.ov_end(f,t-(D-9.4),9.4)); go=t>=D-9.4
            elif b["ov"][:5]=="HOOK|": T=D; f=(lambda f:gfx.ov_hook(f,t,T,b["ov"])); go=True
            else: a=max(.4,D*.25); T=min(4.8,D-a-.2); f=(lambda f:gfx.ov_lower(f,t-a,T,b["ov"])); go=a<=t<a+T
            inb=b["ch"] and q<NC; outb=b["nl"] and tail<NC
            if go or inb or outb:
                im=np.frombuffer(by,np.uint8).reshape(1080,1920,3).astype(np.float32)
                if go: im=f(im)
                if inb or outb: l=LOOK[b["look"] if inb else b["nl"]]; im=gfx.band(im,1+(q+1)/NC if inb else 1-tail/NC,[l["accent"],l["grad"],[v*.16 for v in l["grad"]]])
                by=im.clip(0,255).astype(np.uint8).tobytes()
            wr.stdin.write(by)
        wr.stdin.close(); wr.wait(); rd.stdout.close(); rd.wait(); os.remove(tmp)
        if bad: return 1
    nf=int(subprocess.check_output(["ffprobe","-v","error","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",out],text=True).strip().strip(",") or 0)
    if nf!=b["n"]: print("FRAMES",i,nf,"wanted",b["n"],flush=True); return 1
    open(kf,"w").write(k); print("ok",i,flush=True); return 0
if __name__=="__main__":
    P,T=plan()
    if len(sys.argv)>2 and sys.argv[1]=="one": i=int(sys.argv[2]); b=P[i]; sys.exit(block(b,i==len(P)-1,i+1<len(P) and bool(P[i+1]["ch"])))
    todo=[int(a) for a in sys.argv[1:]] or sorted(range(len(P)),key=lambda i:-P[i]["n"]*(6 if any("g" in s for s in P[i]["shots"]) else 2 if P[i]["ov"] or P[i]["ch"] else 1))
    todo=[i for i in todo if not(os.path.exists(f"{WK}/seg/{i:03d}.mp4.key") and open(f"{WK}/seg/{i:03d}.mp4.key").read()==key(P[i],i==len(P)-1,i+1<len(P) and bool(P[i+1]["ch"])))]
    with ThreadPoolExecutor(4) as e: R=list(e.map(lambda i:subprocess.run([sys.executable,__file__,"one",str(i)],cwd=E).returncode,todo))
    bad=[i for i,r in zip(todo,R) if r]; print("RENDERED",len(todo)-len(bad),"FAILED",bad); sys.exit(bool(bad))
