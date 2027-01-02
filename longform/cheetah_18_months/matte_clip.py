# decode plate at 25fps conform -> frames/NAME/%04d.jpg + matte every k-th frame, flow-interpolated between
import sys,os,subprocess,cv2,numpy as np
from mt import *
name,id_,ss,n,k,vf=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
d=f"fr_{name}"; os.makedirs(d,exist_ok=True)
subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss",ss,"-i",f"../raw/{id_}.mp4","-vf",vf+",setpts=N/25/TB","-r","25","-frames:v",str(n),"-q:v","2",f"{d}/%04d.jpg"],check=True)
s=sess(2); F=sorted(f for f in os.listdir(d) if f.endswith("jpg")); n=len(F); ks=sorted(set(list(range(0,n,k))+[n-1])); dis=cv2.DISOpticalFlow_create(1)
im=lambda i:cv2.imread(f"{d}/{F[i]}"); M={}
def keep(m):
    b=(m>.35).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(b); 
    if c<2: return m
    big=st[1:,4].max(); ok=np.isin(l,[j for j in range(1,c) if st[j,4]>big*.04]); return m*cv2.dilate(ok.astype(np.uint8),np.ones((15,15)))
for a in ks: M[a]=keep(matte(s,im(a)))
g=lambda i:cv2.cvtColor(cv2.resize(im(i),(960,540)),cv2.COLOR_BGR2GRAY); yy,xx=np.mgrid[0:540,0:960].astype(np.float32)
def warp(i,a):
    f=dis.calc(g(i),g(a),None); return cv2.remap(cv2.resize(M[a],(960,540),interpolation=cv2.INTER_AREA),xx+f[...,0],yy+f[...,1],cv2.INTER_LINEAR)
for a,b in zip(ks,ks[1:]+[None]):
    cv2.imwrite(f"{d}/m{a+1:04d}.png",(M[a]*255).astype(np.uint8))
    if b is None: break
    for i in range(a+1,b):
        w=(i-a)/(b-a); m=warp(i,a)*(1-w)+warp(i,b)*w; cv2.imwrite(f"{d}/m{i+1:04d}.png",(cv2.resize(m,(1920,1080),interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype(np.uint8))
print("done",name,n,flush=True)
