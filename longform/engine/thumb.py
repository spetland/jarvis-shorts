"""FILM=slug python3 thumb.py   -> up/thumbnail.jpg + sh/thumb_check.jpg (how it looks on a phone: LOOK at it)
THUMB=dict(bg=(clip,sec) or None, hero=dict(i=clip,t=sec,box=...), words=("1 IN 5","DIED"), side="left"|"right", threat=dict(i=,t=,box=) optional, scale=1.0, full=False)
full=True keeps the real frame (no cut-out) and only darkens it under the words: best when the shot itself is heartbreaking."""
import cv2; from gfx import *
T=FILM.THUMB; side=T.get("side","left"); hx=T.get("hx",1380 if side=="left" else 540); tx_=90 if side=="left" else W-90; an="l" if side=="left" else "r"
def sharp(c,a): return (c+a*(c-cv2.GaussianBlur(c,(0,0),2.4))).clip(0,255)
if T.get("full"):
    h=T["hero"]; im=mt.frame(h["i"],h["t"],mt.crop_vf(h["i"],tuple(h.get("crop",(1,.5,.5)))) ).astype(np.float32); im=sharp(im,.6); im=(im-118)*1.18+118; im*=np.array(T.get("tint",(.84,.98,1.12)),np.float32)
    d=np.clip((XX if side=="left" else W-XX)/(W*T.get("split",.62)),0,1)**1.5; im*=(.10+.90*d)[...,None]; g=np.exp(-(((XX-hx)/620)**2+((YY-T.get("hy",640))/520)**2))[...,None]; im*=.70+.68*g
else:
    i,s=T["bg"]; bg=cv2.GaussianBlur(mt.frame(i,s,mt.crop_vf(i,tuple(T.get("bgcrop",(1,.5,.5))))).astype(np.float32),(0,0),4); g=np.exp(-(((XX-hx)/640)**2+((YY-620)/520)**2))[...,None]; im=bg*np.array([.22,.32,.46],np.float32)*(.35+1.1*g)+g*np.array([20,95,190],np.float32)*.55
    def paste(c,x,hh,y1,gain,con,shade):
        o=mt.still(**c); w=int(o.shape[1]*hh/o.shape[0]); o=cv2.resize(o,(w,hh),interpolation=cv2.INTER_AREA if hh<o.shape[0] else cv2.INTER_LANCZOS4).clip(0,255); c=((sharp(o[...,:3],.6)-110)*con+110)*np.array(gain,np.float32); sh_=np.exp(-(((XX-x)/(w*.5))**2+((YY-y1+12)/(hh*.07))**2))[...,None]
        im[:]*=1-.7*sh_*shade; put(im,o[...,3]/255,x-w/2,y1-hh,c.clip(0,255).astype(np.float32),1)
    if T.get("threat"): paste(T["threat"],T.get("tx",1500),T.get("th",980),1120,(.5,.6,.75),1.25,0)
    paste(T["hero"],hx,int(T.get("hh",820)),T.get("hy1",1050),(1.0,1.06,1.14),1.15,1)
a,b=T["words"][0],T["words"][1] if len(T["words"])>1 else None; mw=T.get("mw",900); s1=fit(a,"A",T.get("s1",330),mw,4); s2=fit(b,"A",T.get("s2",400),mw,4) if b else 0; h1=tx(a,"A",s1,4).shape[0]; h2=tx(b,"A",s2,4).shape[0] if b else 0; y=(H-h1-h2-44)/2-20
text(im,a,tx_,y,"A",s1,(70,200,255),1,sp=4,anchor=an,shadow=1,r=30,grad=(30,140,255))
if b: text(im,b,tx_,y+h1+44,"A",s2,WH,1,sp=4,anchor=an,shadow=1,r=30)
o=cv2.resize(im.clip(0,255).astype(np.uint8),(1280,720),interpolation=cv2.INTER_AREA); p=f"{WK}/up/thumbnail.jpg"; q=94
while True:
    cv2.imwrite(p,o,[1,q]); q-=4
    if os.path.getsize(p)<1.9e6: break
c=np.full((720,1700,3),24,np.uint8); c[:,:1280]=o; c[20:200,1330:1650]=cv2.resize(o,(320,180),interpolation=cv2.INTER_AREA); c[230:322,1330:1494]=cv2.resize(o,(164,92),interpolation=cv2.INTER_AREA); cv2.rectangle(c,(1590,175),(1645,196),(0,0,0),-1); cv2.putText(c,"8:27",(1595,192),0,.5,(255,255,255),1); cv2.imwrite(f"{WK}/sh/thumb_check.jpg",c); print(p,os.path.getsize(p)//1000,"KB")
