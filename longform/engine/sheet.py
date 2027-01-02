"""FILM=slug python3 sheet.py [beats]   -> sh/film_N.jpg: the middle of every shot, 20 per page, with beat number and words. LOOK AT EVERY PAGE."""
from core import *; from concurrent.futures import ThreadPoolExecutor; import io; from PIL import Image,ImageDraw,ImageFont
P,T=plan(); want=[int(a) for a in sys.argv[1:]] or range(len(P)); J=[]
for i in want:
    b=P[i]; o=0
    for s in b["shots"]:
        for q in((.25,.9) if "g" in s else (.5,)): J.append((i,(o+s["n"]*q)/25,s.get("id") or s["g"],b["text"]))
        o+=s["n"]
def one(j):
    i,t,nm,tx=j; b=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.2f}","-i",f"{WK}/seg/{i:03d}.mp4","-frames:v","1","-vf","scale=480:-2","-f","image2pipe","-c:v","mjpeg","-"],capture_output=True).stdout
    im=Image.new("RGB",(480,300)); 
    if b: im.paste(Image.open(io.BytesIO(b)),(0,0))
    ImageDraw.Draw(im).text((4,273),f"{i} {nm} {tx[:58]}",fill=(255,255,0),font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf",13)); return im
with ThreadPoolExecutor(4) as e: R=list(e.map(one,J))
for n in range(0,len(R),20):
    g=R[n:n+20]; s=Image.new("RGB",(1920,300*((len(g)+3)//4))); [s.paste(x,(k%4*480,k//4*300)) for k,x in enumerate(g)]; p=f"{WK}/sh/film_{n//20}.jpg"; s.save(p,quality=82); print(p)
