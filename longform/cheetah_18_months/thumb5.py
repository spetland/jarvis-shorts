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

im=ground((20,13,10),(8,17,36),0,960,800,470)
paste(im,lion,-150,10,1150,(.50,.66,.88),1.32,(.60,.98)); paste(im,hy,1035,95,985,(.66,.60,.68),1.28,(.58,.98))
g=np.exp(-(((xx-960)/300)**2+((yy-800)/330)**2))[...,None]; im+=g*np.array([30,125,235],np.float32)*.60
beam=np.clip(1-np.abs(xx-960)/(120+yy*.22),0,1)**1.5*np.clip((yy-380)/500,0,1); im+=beam[...,None]*np.array([60,130,200],np.float32)*.35
shadow(im,960,1040,200); paste(im,cub,960-215,560,490,(1.02,1.14,1.24),1.15)
im*=(1-.45*np.clip((430-yy)/430,0,1)*np.exp(-((xx-960)/520)**2))[...,None]
text(im,"ONLY 4.8%",W/2+4,62,"A",204,(70,200,255),1,sp=4,anchor="c",shadow=1,r=30,grad=(30,135,255)); text(im,"SURVIVE",W/2+2,300,"A",232,WH,1,sp=5,anchor="c",shadow=1,r=30)
o=cv2.resize(im.clip(0,255).astype(np.uint8),(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite("up/thumbnail_4.8_percent.jpg",o,[1,95])
c=np.zeros((720,1620,3),np.uint8); c[:,:1280]=o; c[20:155,1330:1570]=cv2.resize(o,(240,135),interpolation=cv2.INTER_AREA); cv2.imwrite("th/sheet.jpg",c)
