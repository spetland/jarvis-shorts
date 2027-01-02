import sys; sys.path.insert(0,"../m2")
import cv2,numpy as np
from gfx import *
from mt import sess,matte
s=sess(2); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def paste(im,rgba,x,y,h,gain=(1,1,1),con=1.0,fade=None,flip=False):
    r=rgba[:,::-1] if flip else rgba; w=int(r.shape[1]*h/r.shape[0]); r=cv2.resize(r,(w,int(h)),interpolation=cv2.INTER_LANCZOS4 if h>r.shape[0] else cv2.INTER_AREA).astype(np.float32).clip(0,255); c=(r[...,:3]-110)*con+110; c=c*np.array(gain,np.float32); a=r[...,3]/255
    if fade: a=a*np.clip((h*fade[1]-np.arange(int(h)))/(h*(fade[1]-fade[0])),0,1)[:,None]
    L=np.zeros((H,W),np.float32); put(im,a,x,y,c.clip(0,255).astype(np.float32),1); x,y=int(x),int(y); X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+int(h)); L[Y0:Y1,X0:X1]=a[Y0-y:Y1-y,X0-x:X1-x]; return L
def cut(img,box=None):
    if box: x,y,w,h=box; img=img[y:y+h,x:x+w]
    m=matte(s,img); ys,xs=np.where(m>.5); m=np.clip((m-.06)/.9,0,1); return np.dstack([img,(m*255)])[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32)
def sharp(r,a=.7):
    c=r[...,:3]; r=r.copy(); r[...,:3]=(c+a*(c-cv2.GaussianBlur(c,(0,0),2.2))).clip(0,255); return r
def clean(r,lo,hi,er=3):
    a=r[...,3]/255; h=(a>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(h); h=(l==1+st[1:,4].argmax()).astype(np.uint8); core=cv2.GaussianBlur(cv2.erode(h,np.ones((er,er))).astype(np.float32),(0,0),er*.6); a=np.clip((a-lo)/(hi-lo),0,1)*np.clip(core*1.6,0,1); r=r.copy(); r[...,3]=a*255; return r
def degreen(r):
    c=r[...,:3].copy(); lim=np.maximum(c[...,2]*.86,c[...,0]); c[...,1]=np.minimum(c[...,1],lim); r=r.copy(); r[...,:3]=c; return r
cub=sharp(cv2.imread("../m2/cub0.png",-1).astype(np.float32),.5); cub[...,:3]=cub[...,:3]
lion=cv2.imread("th/l2.png"); lion=sharp(clean(cut(lion,(440,1120,420,420)),.55,.95,5))
hy=sharp(cut(cv2.imread("th/hy.png"),(140,500,660,660)),.5); face=sharp(degreen(clean(cut(cv2.imread("th/e.png")),.3,.9,7)),.5)
def words(im,a,b,x,y,sa,sb,anchor="l",cb=WH):
    for t,yy0,sz,c,g in((a,y,sa,WH,None),(b,y+int(sa*.80)+34,sb,(70,190,255),(40,140,250))): text(im,t,x,yy0,"A",sz,c,1,sp=4,anchor=anchor,shadow=.95,r=26,grad=g)
def ground(top,bot,hz,gx,gy,gr):
    t=np.clip(yy/H,0,1)[...,None]; im=np.array(top,np.float32)*(1-t)+np.array(bot,np.float32)*t; g=np.exp(-(((xx-gx)/gr)**2+((yy-gy)/(gr*.62))**2))[...,None]; return im+g*np.array([30,120,235],np.float32)*.85
def shadow(im,x,y,w): im*=(1-.75*np.exp(-(((xx-x)/w)**2+((yy-y)/(w*.13))**2)))[...,None]
# A: one cub, two hunters
im=ground((18,14,14),(10,22,46),0,960,700,620)
paste(im,lion,-95,40,1010,(.62,.80,1.02),1.25,(.62,1.0)); paste(im,hy,1100,175,840,(.74,.70,.80),1.2,(.60,1.0))
im+=np.exp(-(((xx-960)/330)**2+((yy-760)/360)**2))[...,None]*np.array([25,110,220],np.float32)*.55
shadow(im,960,1040,240); S=paste(im,cub,960-265,420,615,(1.0,1.12,1.22),1.18)
text(im,"1 IN 20",W/2+22,48,"A",330,WH,1,sp=6,anchor="c",shadow=1,r=30,grad=(90,200,255)); cv2.imwrite("th/A.png",im.clip(0,255).astype(np.uint8))
# B: mother's stare, cub, words
im=ground((16,14,14),(8,26,58),0,560,520,760); paste(im,face,-330,-10,1500,(.95,1.02,1.10),1.2); im*=(1-.55*np.clip((xx-1000)/700,0,1))[...,None]; shadow(im,1410,1040,240); paste(im,cub,1200,545,490,(1.0,1.12,1.22),1.15)
words(im,"ONLY","1 IN 20",1090,50,190,310); cv2.imwrite("th/B.png",im.clip(0,255).astype(np.uint8))
# C: real family, predators in the sky
m=cv2.imread("th/m2.png"); P=m[120:120+1740,820:820+3020]; P=cv2.resize(P,(W,int(1740*W/3020)),interpolation=cv2.INTER_AREA)[:H].astype(np.float32); print(P.shape)
cv2.imwrite("th/C.png",cv2.copyMakeBorder(P.clip(0,255).astype(np.uint8),0,H-P.shape[0],0,0,cv2.BORDER_REPLICATE))
o=[cv2.resize(cv2.imread(f"th/{k}.png"),(960,540),interpolation=cv2.INTER_AREA) for k in "AB"]; [cv2.imwrite(f"up/thumbnail_{n}.jpg",cv2.resize(cv2.imread(f"th/{k}.png"),(1280,720),interpolation=cv2.INTER_AREA),[1,94]) for k,n in (("A","1_hunters"),("B","2_mother"))]; o+=[np.hstack([cv2.copyMakeBorder(cv2.resize(x,(240,135),interpolation=cv2.INTER_AREA),20,20,20,700,cv2.BORDER_CONSTANT) for x in o])]; o=[np.vstack([np.hstack(o[:2]),o[2]])]; cv2.imwrite("th/sheet.jpg",np.hstack(o))
