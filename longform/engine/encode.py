"""FILM=slug python3 encode.py     -> up/film_hd.mp4 (master) and up/film_upload.mp4 (under 99 MB, even quality). Resumes if stopped. 15-25 min: run it in the background.
Quality is kept even: every scene starts at crf 46 and only the busiest ones are raised, a little at a time, until the film fits. Never cap a scene by bitrate (it turns blocky)."""
from core import *; from concurrent.futures import ThreadPoolExecutor
P,T=plan(); N=len(P); os.makedirs(f"{WK}/av1",exist_ok=True); seg=lambda i:f"{WK}/seg/{i:03d}.mp4"
miss=[i for i in range(N) if not os.path.exists(seg(i)+".key")]
if miss: sys.exit(f"scenes not rendered: {miss}")
open(f"{WK}/l1.txt","w").writelines(f"file '{seg(i)}'\n" for i in range(N))
ff=lambda *a:subprocess.run(["ffmpeg","-nostdin","-y","-v","error",*a],check=True,env={**os.environ,"SVT_LOG":"1"})
ff("-f","concat","-safe","0","-i",f"{WK}/l1.txt","-i",f"{WK}/audio.m4a","-map","0:v","-map","1:a","-c","copy","-movflags","+faststart",f"{WK}/up/film_hd.mp4")
HS={i:hashlib.md5(open(seg(i),'rb').read()).hexdigest()[:8] for i in range(N)}      # by picture content: unchanged scenes are never encoded twice
def enc(i,crf):
    o=f"{WK}/av1/{HS[i]}_{i:03d}_{crf}.mp4"
    if not os.path.exists(o): ff("-i",seg(i),"-an","-c:v","libsvtav1","-preset","8","-crf",str(crf),"-g","250","-pix_fmt","yuv420p","-svtav1-params","lp=1:tune=0","-video_track_timescale","12800",o+".t.mp4"); os.replace(o+".t.mp4",o)
    return o
with ThreadPoolExecutor(4) as e: pick=dict(zip(range(N),e.map(lambda i:enc(i,46),sorted(range(N),key=lambda i:-P[i]["n"]))))
pick={i:enc(i,46) for i in range(N)}; B=97.5e6-T*128000/8*1.02-4e5; size=lambda:sum(os.path.getsize(p) for p in pick.values()); print("first pass",round(size()/1e6,1),"MB, room for",round(B/1e6,1),flush=True); top=46
for crf in(49,52,54,56,58):
    order=sorted(range(N),key=lambda i:-os.path.getsize(pick[i])/P[i]["n"])
    for k in range(0,N,4):
        if size()<=B: break
        with ThreadPoolExecutor(4) as e:
            for i,o in zip(order[k:k+4],e.map(lambda i:enc(i,crf),order[k:k+4])): pick[i]=o
        top=crf
    if size()<=B: break
else: sys.exit("DOES NOT FIT: film too long or too busy; shorten it")
open(f"{WK}/l2.txt","w").writelines(f"file '{pick[i]}'\n" for i in range(N))
ff("-f","concat","-safe","0","-i",f"{WK}/l2.txt","-i",f"{WK}/audio.m4a","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","128k","-movflags","+faststart",f"{WK}/up/film_upload.mp4")
mb=os.path.getsize(f"{WK}/up/film_upload.mp4")/1e6; print("DONE",round(mb,1),"MB, highest crf",top); sys.exit(mb>99)
