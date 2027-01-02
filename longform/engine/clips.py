"""Find and fetch real footage.  FILM=slug python3 clips.py ids FILE...        ids + titles out of saved Pexels search pages
                                                       clips.py get ID ID ...     download (largest free version), 4 at a time
                                                       clips.py sheet NAME ID ... contact sheets work/<slug>/sh/NAME*.jpg: LOOK at every clip"""
import re,io,time; from core import *; from concurrent.futures import ThreadPoolExecutor as P
def ids(fs):
    o={}
    for f in fs:
        for m in re.finditer(r'pexels\.com/(?:download/)?video/([a-z0-9-]*?)-?(\d{5,9})/?',open(f,errors="ignore").read()): o[m[2]]=o.get(m[2]) or m[1]
    for i,t in o.items(): print(i,t,"(have)" if os.path.exists(raw(i)) else "")
def get(i):
    p=raw(i)
    if os.path.exists(p): return
    for k in range(4):
        r=subprocess.run(["curl","-sL","-m","240","-A","Mozilla/5.0","-o",p+".part","-w","%{http_code}",f"https://www.pexels.com/download/video/{i}/"],capture_output=True,text=True).stdout.strip()
        if r=="200" and os.path.getsize(p+".part")>1e5:
            os.rename(p+".part",p)
            if os.path.getsize(p)>150e6:      # huge camera files: keep a clean, smaller 1440p master
                subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-i",p,"-an","-t","40","-vf","scale=-2:'min(1440,ih)'","-c:v","libx264","-preset","ultrafast","-crf","16","-pix_fmt","yuv420p",p+".s.mp4"]); os.replace(p+".s.mp4",p)
            return
        time.sleep(6*(k+1))
    print("FAILED",i,r,flush=True)
def sheet(name,ii):
    from PIL import Image,ImageDraw
    def one(i):
        try: f,w,h,d=info(i)
        except Exception: return None
        row=Image.new("RGB",(6*300,190))
        for k in range(6):
            t=d*(k+.5)/6; b=subprocess.run(["ffmpeg","-v","error","-threads","1","-skip_frame","nokey","-noaccurate_seek","-ss",f"{t:.2f}","-i",raw(i),"-frames:v","1","-vf","scale=300:170:force_original_aspect_ratio=decrease","-f","image2pipe","-c:v","mjpeg","-"],capture_output=True).stdout
            if b: row.paste(Image.open(io.BytesIO(b)),(k*300,18)); ImageDraw.Draw(row).text((k*300+4,172),f"{t:.1f}s",fill=(255,255,0))
        ImageDraw.Draw(row).text((4,2),f"{i}  {w}x{h}  {d:.0f}s  {f:.0f}fps",fill=(255,255,0)); return row
    with P(4) as e: R=[r for r in e.map(one,ii) if r]
    for n in range(0,len(R),9):
        g=R[n:n+9]; s=Image.new("RGB",(1800,190*len(g))); [s.paste(x,(0,190*j)) for j,x in enumerate(g)]; p=f"{WK}/sh/{name}{n//9}.jpg"; s.save(p,quality=80); print(p)
c,*a=sys.argv[1:]
if c=="ids": ids(a)
elif c=="get":
    with P(4) as e: list(e.map(get,a))
    print("have",sum(os.path.exists(raw(i)) for i in a),"of",len(a))
else: sheet(a[0],a[1:] or sorted(f[:-4] for f in os.listdir(f"{WK}/raw") if f.endswith(".mp4") and f.count(".")==1))
