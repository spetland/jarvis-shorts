"""Graphics. Each film lists its own in GFX={"name":dict(kind=...,...)} and uses them as the shot 'G:name'. See RUNBOOK.md for every kind."""
import cv2,math,functools,random
from PIL import Image,ImageDraw,ImageFont
from core import *
import matte as mt
from looks import LOOK
W,H=1920,1080; IF="/usr/share/fonts/opentype/inter/"
AM=(86,182,250); SAND=(150,214,250); WH=(244,250,255)          # BGR: amber, sand, warm white
HOT=(120,206,255); GLOW=(70,165,255); GOLD=(110,190,250)
def use(k):                                                        # switch every accent colour to a look
    global AM,SAND,HOT,GLOW,GOLD
    l=LOOK[k]; a=np.array(l["accent"],np.float32); AM=tuple(float(v) for v in a); HOT=AM; GOLD=tuple(float(v) for v in l["grad"]); SAND=tuple(float(v) for v in a*.6+np.array(WH)*.4); GLOW=tuple(float(v) for v in np.array(l["grad"],np.float32)*.95)
c01=lambda x:max(0.,min(1.,x)); ez=lambda x:(lambda x:x*x*(3-2*x))(c01(x)); eo=lambda x:1-(1-c01(x))**4
def F(n,s): return ImageFont.truetype(E+"/anton.ttf" if n=="A" else IF+n+".otf",s)
@functools.lru_cache(400)
def tx(s,font,size,sp=0):
    f=F(font,size); w=sum(f.getlength(c)+sp for c in s) if sp else f.getlength(s); im=Image.new("L",(int(w)+40,int(size*1.6)+40)); d=ImageDraw.Draw(im); x=20
    if sp:
        for c in s: d.text((x,20),c,font=f,fill=255); x+=f.getlength(c)+sp
    else: d.text((20,20),s,font=f,fill=255)
    a=np.asarray(im,np.float32)/255; ys=np.where(a.max(1)>0)[0]; return a[max(0,ys[0]-4):ys[-1]+5]
@functools.lru_cache(400)
def sh(s,font,size,sp,r):
    a=np.pad(tx(s,font,size,sp),r*2); return cv2.GaussianBlur(a,(0,0),r)
def put(im,m,x,y,col,a=1,behind=None,add=False):
    x,y=int(round(x)),int(round(y)); h,w=m.shape; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or a<=0: return
    k=m[y0-y:y1-y,x0-x:x1-x]*a
    if behind is not None: k=k*(1-behind[y0:y1,x0:x1])
    k=k[...,None]; r=im[y0:y1,x0:x1]
    if isinstance(col,np.ndarray): col=col[y0-y:y1-y] if col.shape[1]==1 else col[y0-y:y1-y,x0-x:x1-x]
    else: col=np.array(col,np.float32)
    if add: r+=k*col
    else: r+=k*(col-r)
def text(im,s,x,y,font="A",size=100,col=WH,a=1,sp=0,behind=None,anchor="l",shadow=.55,r=18,grad=None):
    m=tx(s,font,size,sp); w,h=m.shape[1]-40,m.shape[0]
    if anchor=="c": x-=w/2
    if anchor=="r": x-=w
    if shadow: put(im,sh(s,font,size,sp,r),x-20-2*r,y-2*r+r*.35,(8,10,14),a*shadow,behind)
    if grad is not None: g=np.linspace(0,1,h)[:,None,None]; col=(np.array(col,np.float32)*(1-g)+np.array(grad,np.float32)*g).astype(np.float32)
    put(im,m,x-20,y,col,a,behind); return w,h
def rise(im,s,x,y,t,font="A",size=100,col=WH,sp=0,dur=.8,**k):      # letters come up out of a clean edge
    p=eo(t/dur)
    if p<=0: return
    m=tx(s,font,size,sp); h,w=m.shape; o=int((1-p)*h); v=np.zeros_like(m); v[o:]=m[:h-o] if o else m
    if k.get("shadow",1): put(im,sh(s,font,size,sp,18),x-20-36,y-30,(8,10,14),.5*p)
    put(im,v,x-20,y,col,1)
def line(im,x0,y0,x1,y1,col,a=1):
    if x1>x0: r=im[int(y0):int(y1),int(x0):int(x1)]; r+=a*(np.array(col,np.float32)-r)
def fit(s,font,size,mx,sp=0):                                   # shrink type until it fits the width
    while size>24 and tx(s,font,size,sp).shape[1]-40>mx: size=int(size*.94)
    return size
def vid(i,ss,n,z=(1,.5,.5),sp=1,w=W,h=H,extra=""):
    sel=f"select='not(mod(n,{sp}))'," if sp>1 else ""; gr=","+FILM.GRADE[str(i)] if str(i) in FILM.GRADE else ""
    p=subprocess.Popen(["ffmpeg","-nostdin","-v","fatal","-threads","1","-ss",str(ss),"-i",raw(i),"-vf",sel+mt.crop_vf(i,z,w,h)+gr+extra+",setpts=N/25/TB","-r","25","-frames:v",str(n),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); last=None
    for q in range(n):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3: last=np.frombuffer(b,np.uint8).reshape(h,w,3).astype(np.float32)
        if last is None: raise RuntimeError(f"no frames from {i}@{ss}")
        yield last.copy()
    p.stdout.close(); p.wait()
VIG=(lambda y,x:1-.42*np.clip(((x/960-1)**2+(y/540-1)**2)/2,0,1)**1.2)(*np.mgrid[0:H,0:W].astype(np.float32))[...,None]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); TOP=1-.72*(1-np.clip(np.arange(H)/330,0,1)**1.3)[:,None,None].astype(np.float32)
yb,xb=np.mgrid[-60:60,-60:60].astype(np.float32); rr=np.sqrt(xb**2+yb**2); BLOB=np.exp(-(rr/24)**2)*.8+np.exp(-(rr/7)**2)*1.2; BLOB*=np.clip((60-rr)/12,0,1)
SHD=(np.clip((np.arange(H)-520)/560,0,1)**1.4)[:,None,None].astype(np.float32); PALE=(215,225,232)
def label(im,a,b,x,y,t,w=520):
    im*=1-.62*SHD*ez(t/.7); line(im,x,y,x+w*eo(t/.9),y+4,AM,c01(t/.2)); rise(im,a,x,y+24,t-.15,"Inter-SemiBold",42,WH,2)
    if b: text(im,b,x,y+88,"Inter-Medium",27,PALE,ez((t-.5)/.6),shadow=.4)
def plates(g,n):
    d=mt.seq(g["id"],g.get("ss",0),n,tuple(g.get("crop",(1,.5,.5))),g.get("speed",1)); N=len([f for f in os.listdir(d) if f[0]=="m"])
    for q in range(n): j=min(q,N-1)+1; yield cv2.imread(f"{d}/{j:04d}.jpg").astype(np.float32),cv2.imread(f"{d}/m{j:04d}.png",0).astype(np.float32)/255
def num(v,g): s=f"{v:,.{g.get('dec',0)}f}"; return g.get("pre","")+s+g.get("suf","")
# title / big: giant words or a counting number standing BEHIND the living animal
def g_big(g,n):
    ttl=g["kind"]=="title"; cnt=g.get("to") is not None; s_end=num(g["to"],g) if cnt else g["text"]; size=fit(s_end,"A",g.get("size",380 if ttl else 560),g.get("width",1700),g.get("sp",8)); x=g.get("x",W/2); y=g.get("y",138 if ttl else 170); an=g.get("anchor","c"); t0=g.get("at",.35); cut=g.get("cutout",True)
    src=plates(g,n) if cut else ((f,None) for f in vid(g["id"],g.get("ss",0),n,tuple(g.get("crop",(1,.5,.5))),g.get("speed",1)))
    for q,(f,m) in enumerate(src):
        t=q/25; k=ez((t-t0+.2)/1.2); m3=m[...,None] if cut else 0; im=f*(1-g.get("dim",.55)*k)*(1-m3)+f*(1+.04*k)*m3; a=ez((t-t0)/.8)
        s=num(g.get("frm",0)+(g["to"]-g.get("frm",0))*ez((t-t0)/g.get("count",2.0)),g) if cnt else g["text"]
        text(im,s,x,y,"A",size,WH,a,sp=g.get("sp",8),behind=m,anchor=an,grad=GOLD,r=26)
        if ttl:
            yy=g.get("suby",876); w=190*eo((t-t0-.7)/1); line(im,W/2-w,yy-30,W/2+w,yy-26,AM,c01((t-t0-.7)/.3)); text(im,g["sub"].upper(),W/2,yy,"Inter-SemiBold",fit(g["sub"].upper(),"Inter-SemiBold",40,1700,8),WH,ez((t-t0-.9)/.8),sp=8,anchor="c")
            if g.get("note"): text(im,g["note"],W/2,985,"Inter-Medium",27,PALE,ez((t-t0-1.3)/.8),anchor="c")
        elif g.get("label"): label(im,g["label"].upper(),g.get("source",""),110,g.get("ly",872),t-t0-(g.get("count",2.0)*.6 if cnt else .4),560)
        yield im*VIG
# crowd: every one of N real babies; give `left` (only these stay lit, count falls) or `lost` (these go dark, count climbs). Use whichever is smaller
def g_crowd(g,n):
    R=random.Random(11); LOST="lost" in g; N=g["total"]; Mn=g["lost"] if LOST else g["left"]; base=next(vid(g["id"],g.get("ss",0),1,tuple(g.get("crop",(1,.5,.5))))); base=cv2.GaussianBlur(base,(0,0),7); hz=430; bg=np.zeros_like(base); hy=int(H*g.get("horizon",.48))
    bg[:hz]=cv2.resize(base[:hy],(W,hz))*np.array([.42,.40,.50],np.float32); bg[hz:]=cv2.resize(base[hy+20:],(W,H-hz))*np.array([.34,.40,.48],np.float32); bg=cv2.GaussianBlur(bg,(0,0),5); bg+=np.exp(-(((XX-960)/900)**2+((YY-hz)/150)**2))[...,None]*np.array(g.get("glow",[v*.72 for v in GLOW]),np.float32)*.75
    sp=[mt.still(*c) if not isinstance(c,dict) else mt.still(**c) for c in g["cut"]]; rows=[]; nr=max(3,min(9,round(math.sqrt(N/1.55)))); wt=np.linspace(1.3,.75,nr); rows=np.maximum(1,np.round(wt/wt.sum()*N)).astype(int); rows[0]+=N-rows.sum()
    A=bg.copy(); Bm=bg.copy(); D=np.zeros((H,W),np.float32); Z=np.zeros((H,W),np.float32); S=np.zeros((H,W),np.float32); L0=[]; ID=np.zeros((H,W),np.int32); AR=[]; asp=np.mean([s.shape[1]/s.shape[0] for s in sp]); big=(125/N)**.45*min(1,(.95/asp)**.8)
    for r,c in enumerate(rows):
        q=(r/max(1,nr-1))**1.25; yb_=hz+72*min(big,1.6)+q*(1050-hz-72*min(big,1.6)); hh=(78+q*190)*min(big,1.5); span=1560+q*420
        for j in range(c):
            x=W/2+((j+.5)/c-.5)*span+R.uniform(-.16,.16)*span/c; y=yb_+R.uniform(-9,9)*(1+q); s=R.choice(sp); h=int(hh*R.uniform(.9,1.08)); w=int(s.shape[1]*h/s.shape[0]); o=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA)
            if R.random()<.5: o=o[:,::-1]
            x0,y0=int(x-w/2),int(y-h); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h); o=o[Y0-y0:Y1-y0,X0-x0:X1-x0]; L0.append((r,q,x,y,w,h,X0,Y0,X1,Y1,o,R.random())); ID[Y0:Y1,X0:X1][o[...,3]>128]=len(L0); AR.append((o[...,3]>128).sum())
    vis=np.bincount(ID.ravel(),minlength=len(L0)+1)[1:]/np.maximum(AR,1); keepers=set()
    for c in range(Mn):
        xc=W*(c+.5)/Mn; e=[k for k,l in enumerate(L0) if k not in keepers and 130<l[2]<W-130 and l[0]>=min(2,nr-2)]; keepers.add(max(e,key=lambda k:min(vis[k],.97)*6-abs(L0[k][2]-xc)/(W/Mn)*2+R.random()*.6-3*any(abs(L0[k][2]-L0[m][2])<110 for m in keepers)))
    for k,(r,q,x,y,w,h,X0,Y0,X1,Y1,o,rnd) in enumerate(L0):
        a=o[...,3:]/255; lit=.62+.38*q; sel=(k in keepers)!=LOST; Y2=min(H,Y1+14); sd=np.exp(-(((XX[Y0:Y2,X0:X1]-x)/(w*.42))**2+((YY[Y0:Y2,X0:X1]-y+3)/(h*.07))**2))[...,None]*.6
        for L_ in(A,Bm): L_[Y0:Y2,X0:X1]*=1-sd
        col=o[...,:3]*np.array([.80,.92,1.08],np.float32)*lit; al=a if sel else a*.62; A[Y0:Y1,X0:X1]=A[Y0:Y1,X0:X1]*(1-a)+col*a; Bm[Y0:Y1,X0:X1]=Bm[Y0:Y1,X0:X1]*(1-al)+((col/lit*(1.0 if LOST else 1.18)) if sel else np.array([14,16,20],np.float32))*al
        u=a[...,0]>.4; D[Y0:Y1,X0:X1][u]=9 if sel else rnd; Z[Y0:Y1,X0:X1][u]=q; S[Y0:Y1,X0:X1]=np.maximum(S[Y0:Y1,X0:X1]*(1-a[...,0]),a[...,0]) if sel else S[Y0:Y1,X0:X1]*(1-a[...,0])
    halo=cv2.GaussianBlur(S,(0,0),34)*(0 if LOST else 1.5); D=np.where(D==0,.5,D); D2=np.where(D>5,0,D); t1=g.get("turn",3.9)
    FL=g.get("fill"); mo=np.random.default_rng(4); MO=np.stack([mo.uniform(0,W,70),mo.uniform(120,H,70),mo.uniform(-26,-9,70),mo.uniform(-7,7,70),mo.uniform(.10,.34,70),mo.uniform(0,6.3,70)],1)    # fill: the animals arrive row by row until this second, and the number counts them
    for i in range(n):
        t=i/25; ap=np.clip((t*(1.25 if FL is None else 1.6/FL)-.15-Z*.9)/(.7 if FL is None else .55),0,1)[...,None]; X=np.clip((t-t1-D2*1.15)/.7,0,1)[...,None]; X=X*X*(3-2*X); im=bg*(1-ap)+A*ap; im=im*(1-X)+Bm*X; k=ez((t-t1-.5)/1.3); im=im+halo[...,None]*(1-S[...,None])*np.array(GLOW,np.float32)*.8*k
        for x_,y_,vx,vy,a_,ph in MO: put(im,BLOB,(x_+vx*t)%W-60,y_+vy*t+6*math.sin(t*.7+ph)-60,GLOW,a_*(.7+.3*math.sin(t*1.3+ph)),add=True)      # drifting dust keeps the picture alive
        c=(N if FL is None else round(N*c01(t/FL)**1.0)) if t<t1 else round(Mn*ez((t-t1)/1.9)) if LOST else max(Mn,round(N-(N-Mn)*ez((t-t1)/1.9))); a=ez(t/.6); text(im,f"{c:,}",W/2-16,52,"A",230,HOT if (LOST and t>t1) or c<=Mn else WH,a,anchor="r",r=22); late=t>t1+(0 if LOST else .5); text(im,(g["after"] if late else g["before"]).upper(),W/2+26,70,"A",104,WH,a,sp=3)
        text(im,g["note2"] if late else g.get("note1",""),W/2+30,213,"Inter-Medium",30,PALE,ez((t-t1-.9)/.6) if late else a) if (g.get("note2") if late else g.get("note1")) else None; yield im*VIG
# panels: 2 to 5 real shots side by side; the ones not in `win` go dark one by one
def g_panels(g,n):
    C=g["shots"]; K=len(C); pw=W/K; V=[vid(c[0],c[1],n,(c[2],c[3],c[4]),1,int(pw+60)//2*2,H) for c in C]; w=int(pw+60)//2*2; win=g["win"]; t1=g.get("turn",1.5); sl=XX+(YY-540)*.10; order=[j for j in range(K) if j not in win]
    for i in range(n):
        t=i/25; im=np.zeros((H,W,3),np.float32)
        for j,v in enumerate(V):
            f=next(v); x0=int(j*pw-30); X0=max(0,x0); X1=min(W,x0+w); M_=np.clip(sl-(j*pw+(5 if j else -200)),0,1)*np.clip((((j+1)*pw-5) if j<K-1 else W+400)-sl,0,1); big=np.zeros((H,W,3),np.float32); big[:,X0:X1]=f[:,X0-x0:X1-x0]
            if j in order: k=ez((t-t1-order.index(j)*.28)/.45); big=big*(1-k)+big.mean(2,keepdims=True)*np.array([.95,.9,.88],np.float32)*.26*k
            else: big=big*(.82+.26*ez((t-t1-.9)/.7))
            im+=big*M_[...,None]*eo((t-j*.10)/.8)
        for j in range(K):
            s=(g["lose"] if j in order else g["gain"]) ; s=s[j] if isinstance(s,(list,tuple)) else s; sz=fit(s.upper(),"A",76 if j in order else 104,pw-70,3); text(im,s.upper(),(j+.5)*pw-36,956-sz,"A",sz,(185,195,202) if j in order else HOT,ez((t-t1-order.index(j)*.28)/.45) if j in order else ez((t-t1-1)/.6),sp=3,anchor="c",r=24)
        im*=TOP; text(im,g["head"].upper(),W/2,70,"A",fit(g["head"].upper(),"A",112,1700,3),WH,ez((t-.2)/.6),sp=3,anchor="c",r=26); yield im
# lights: a population falling, one light per `each` animals, over a real night landscape
def g_lights(g,n):
    rng=np.random.default_rng(5); hw,hh=960,540; NB=44; LY=np.zeros((NB,hh,hw),np.float32); UP=g["to"]>g["frm"]; hi,lo_=max(g["frm"],g["to"]),min(g["frm"],g["to"]); tot=min(1400,round(hi/g["each"])); left=max(1,round(lo_/g["each"])); order=rng.permutation(tot); t1=g.get("turn",1.25)
    for q in range(tot):
        z=rng.random()**1.6; y=250+z*275; x=rng.uniform(12,hw-12); r=1.0+2.6*z; b=NB-1 if order[q]<left else int(rng.integers(0,NB-1)); R=int(r*7)+2; X,Y=int(x),int(y); ya,xa=np.mgrid[-R:R+1,-R:R+1].astype(np.float32); u=np.exp(-(xa**2+ya**2)/(r*r))+.30*np.exp(-(xa**2+ya**2)/(r*r*9)); y0,y1,x0,x1=max(0,Y-R),min(hh,Y+R+1),max(0,X-R),min(hw,X+R+1); LY[b,y0:y1,x0:x1]+=(1.0 if tot>700 else 1.35)*u[y0-Y+R:y1-Y+R,x0-X+R:x1-X+R]*(.55+.45*z)*rng.uniform(.7,1.1)
    for i,f in enumerate(vid(g["id"],g.get("ss",0),n,tuple(g.get("crop",(1,.5,.5))))):
        t=i/25; im=(f.mean(2,keepdims=True)*.5+f*.5)*np.array([.42,.27,.22],np.float32); w=np.array([ez((t-.05)/.7)*(1 if b==NB-1 else ez((t-t1-2.1*b/(NB-1))/.45) if UP else 1-ez((t-t1-2.1*b/(NB-1))/.45))*(.9+.1*math.sin(t*2.1+b)) for b in range(NB)],np.float32); w[-1]*=1+.35*ez((t-t1-1.95)/.8); l=cv2.resize(np.tensordot(w,LY,1),(W,H),interpolation=cv2.INTER_CUBIC).clip(0); im+=l[...,None]*np.array(GLOW,np.float32)+np.clip(l-.75,0,1)[...,None]*150
        st=g.get("step",1); c=g["frm"]+(g["to"]-g["frm"])*ez((t-t1)/2.2); text(im,f"{int(round(c/st)*st):,}",120,128,"A",300,WH,ez(t/.4),grad=GOLD,r=24); late=t>t1
        text(im,(g["after"] if late else g["before"]).upper(),128,62,"Inter-SemiBold",42,SAND if late else WH,ez((t-t1-1.85)/.5) if late else ez(t/.5),sp=2)
        if g.get("label"): text(im,g["label"].upper(),128,452,"Inter-SemiBold",42,WH,ez((t-t1-1.85)/.6),sp=2)
        text(im,g.get("key",f"Each light is {g['each']:,}"),1796,74,"Inter-Medium",27,PALE,ez((t-.3)/.6),anchor="r"); yield im*VIG
# wipe: colour drains from a real landscape as the percentage climbs
def g_wipe(g,n):
    for i,f in enumerate(vid(g["id"],g.get("ss",0),n,tuple(g.get("crop",(1,.5,.5))))):
        t=i/25; e=W*g["to"]/100*ez((t-.35)/1.7); m=np.clip((e-XX)/6,0,1)[...,None]; im=f*np.array([.9,1.,1.1],np.float32)*(1-m)+f.mean(2,keepdims=True)*np.array([.36,.34,.33],np.float32)*m; im+=(np.exp(-((XX-e)/5)**2)+.4*np.exp(-((XX-e)/45)**2))[...,None]*np.array(GLOW,np.float32)*c01((t-.35)/.2)
        text(im,f"{round(g['to']*ez((t-.35)/1.7))}%",120,330,"A",430,WH,ez((t-.2)/.5),grad=GOLD,r=26); text(im,g["label"].upper(),130,800,"A",fit(g["label"].upper(),"A",92,1650,3),WH,ez((t-.9)/.6),sp=3); text(im,g.get("source",""),132,930,"Inter-Medium",27,PALE,ez((t-1.1)/.6)) if g.get("source") else None; yield im*VIG
# meter: a number climbing on a ruler in front of a cut-out animal in motion
def g_meter(g,n):
    mx=g["max"]; maj=g["tick"]; x0,x1,y=120,1800,1010
    for i,(f,m) in enumerate(plates(g,n)):
        t=i/25; v=g["to"]*ez((t-g.get("at",.3))/g.get("count",2.2)); m3=m[...,None]; a=ez(t/.5); im=f*(1-.5*a)*(1-m3)+f*m3; text(im,num(v,g),g.get("x",W-130),62,"A",fit(num(g["to"],g),"A",g.get("size",400),1500,4),WH,a,sp=4,behind=m,anchor=g.get("anchor","r"),grad=GOLD,r=26); im*=1-.80*SHD*a; K=int(round(mx/maj*5))
        for k in range(K+1): xk=x0+(x1-x0)*k/K; line(im,xk-1,y-(26 if k%5==0 else 12),xk+1,y,WH,a*(.9 if k/K*mx<=v else .3))
        for k in range(int(mx//maj)+1): text(im,f"{k*maj:,}",x0+(x1-x0)*k*maj/mx,y+14,"Inter-Medium",24,PALE,a,anchor="c",shadow=.4)
        xv=x0+(x1-x0)*v/mx; line(im,x0,y,xv,y+4,AM); put(im,BLOB,xv-60,y-58,GLOW,.95,add=True); text(im,g["label"].upper(),120,852,"Inter-SemiBold",42,WH,ez((t-.8)/.6),sp=2); text(im,g.get("source",""),120,914,"Inter-Medium",27,PALE,ez((t-1)/.6)) if g.get("source") else None; yield im*VIG
# versus: two real animals, split screen, one number each
def g_versus(g,n):
    V=[vid(c["id"],c.get("ss",0),n,tuple(c.get("crop",(1,.5,.5))),1,1020,H) for c in(g["a"],g["b"])]; sl=XX+(YY-540)*.10; t1=(g.get("first",.3),g.get("turn",1.6))
    for i in range(n):
        t=i/25; A_,B_=next(V[0]),next(V[1]); im=np.zeros((H,W,3),np.float32)
        for j,(f,x0) in enumerate(((A_,-30),(B_,930))):
            X0,X1=max(0,x0),min(W,x0+1020); big=np.zeros((H,W,3),np.float32); big[:,X0:X1]=f[:,X0-x0:X1-x0]; k=ez((t-t1[j])/.9); M_=np.clip(955-sl,0,1) if j==0 else np.clip(sl-965,0,1); im+=big*M_[...,None]*(.30+.62*k)
        im*=1-.80*SHD
        for j,c in enumerate((g["a"],g["b"])): xc=(470,1450)[j]; k=ez((t-t1[j]-.2)/.7); text(im,c["big"],xc,745,"A",fit(c["big"],"A",190,760,4),WH,k,sp=4,anchor="c",grad=GOLD,r=24); text(im,c["small"].upper(),xc,968,"Inter-SemiBold",fit(c["small"].upper(),"Inter-SemiBold",38,820,3),WH,k,sp=3,anchor="c")
        if g.get("head"): im*=TOP; text(im,g["head"].upper(),W/2,64,"A",fit(g["head"].upper(),"A",92,1700,3),WH,ez((t-.1)/.6),sp=3,anchor="c",r=26)
        yield im*VIG
# strip: 2 to 5 real shots that slide on one after another, each in step with a word:  shots=[(id,ss,zoom,cx,cy)], ats=["@word",...], caps=["GREEN",...]
STRIP=("FFC93C","4FE0E6","FF6B5A","C79BFF","7CF29A")
def g_strip(g,n):
    C=g["shots"]; K=len(C); pw=W/K; w=int(pw+110)//2*2; V=[vid(c[0],c[1],n,(c[2],c[3],c[4]),1,w,H) for c in C]; sl=XX+(YY-540)*.10; at=g["ats"]; cols=[tuple(int(h[i:i+2],16) for i in(4,2,0)) for h in g.get("colors",STRIP)]
    for i in range(n):
        t=i/25; im=np.full((H,W,3),(16,13,12),np.float32)
        for j,v in enumerate(V):
            f=next(v); k=eo((t-at[j]+.15)/.75)
            if k<=0: continue
            dy=int((1-k)*H*(1 if j%2 else -1)); x0=int(j*pw-55); X0=max(0,x0); X1=min(W,x0+w); a=j*pw+(5 if j else -300); b=(j+1)*pw-5 if j<K-1 else W+300; M_=np.clip(sl-a,0,1)*np.clip(b-sl,0,1); big=np.zeros((H,W,3),np.float32); y0,y1=max(0,dy),min(H,H+dy); big[y0:y1,X0:X1]=f[y0-dy:y1-dy,X0-x0:X1-x0]; mm=np.zeros((H,W),np.float32); mm[y0:y1]=1
            tint=np.array(cols[j%5],np.float32)/255; big=big*(.80+.30*tint); bot=np.clip((YY-620)/460,0,1)[...,None]**1.5; big=big*(1-.75*bot)+np.array(cols[j%5],np.float32)*.16*bot; m=(M_*mm)[...,None]; im=im*(1-m)+big*m
            cap=g["caps"][j].upper(); xc=(j+.5)*pw-38; q=ez((t-at[j]-.25)/.45); sz=fit(cap,"A",120,pw-90,3); text(im,cap,xc,985-sz,"A",sz,WH,q,sp=3,anchor="c",r=22); ww=(pw*.28)*eo((t-at[j]-.3)/.7); line(im,max(0,xc-ww),1000,min(W,xc+ww),1007,cols[j%5],c01(q))
        yield im
KIND=dict(strip=g_strip,title=g_big,big=g_big,crowd=g_crowd,panels=g_panels,lights=g_lights,wipe=g_wipe,meter=g_meter,versus=g_versus)
def render(name,n,out,g=None):
    p=subprocess.Popen(["ffmpeg","-nostdin","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-","-threads","1","-c:v","libx264","-preset","ultrafast","-crf","10","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE); g=g or FILM.GFX[name]; c=0
    for im in KIND[g["kind"]](g,n): p.stdin.write(im.clip(0,255).astype(np.uint8).tobytes()); c+=1
    p.stdin.close(); p.wait(); assert c==n,(name,c,n)
# ---- overlays drawn on real footage
def ov_chapter(f,t,T,ch):
    im=f.copy(); im*=1-.80*SHD*ez(t/.7); a,b=ch[:2]; line(im,120,716,120+110*eo((t-.1)/.8),721,AM,c01(t/.2)); rise(im,a.upper(),120,742,t-.2,"Inter-SemiBold",38,AM,9); rise(im,b.upper(),116,800,t-.35,"A",fit(b.upper(),"A",150,1650,3),WH,3,dur=.95); TL=FILM.TIMELINE
    if TL and len(ch)>2:      # TIMELINE=(length,"18 MONTHS"); ch=("WEEK 6","The first walk",1.4)
        ln,nm=TL; prev=[x["ch"][2] for x in B if x["ch"] and len(x["ch"])>2]; j=prev.index(ch[2]); p0=prev[j-1] if j else 0; x0,x1,y=120,1800,1018; k=eo((t-.3)/1.2); line(im,x0,y,x0+(x1-x0)*k,y+2,(210,220,228),.55)
        for q in range(19):
            x=x0+(x1-x0)*q/18
            if x<=x0+(x1-x0)*k: line(im,x-1,y-(12 if q%6==0 else 6),x+1,y+3,WH,.8)
        text(im,nm.upper(),x1,y-50,"Inter-SemiBold",24,PALE,ez((t-1.1)/.6),sp=3,anchor="r",shadow=.4); p=p0+(ch[2]-p0)*ez((t-.9)/1.8); xp=x0+(x1-x0)*p/ln; line(im,x0,y-1,xp,y+4,AM,ez((t-.5)/.5)); put(im,BLOB,xp-60,y-59,GLOW,.95*ez((t-.6)/.5),add=True)
    return f+(im-f)*ez((T-t)/.6)
def ov_lower(f,t,T,s):
    a,b=s.split("|"); im=f.copy(); im*=1-.72*SHD*ez(t/.6); line(im,120,838,120+90*eo(t/.8),843,AM,c01(t/.2)); rise(im,a.upper(),120,862,t-.12,"Inter-SemiBold",32,SAND,5); rise(im,b.upper(),117,912,t-.25,"A",fit(b.upper(),"A",92,1650,2),WH,2,dur=.9); return f+(im-f)*ez((T-t)/.6)
def hook_line(im,s,a):
    w=s.split(); sz=fit(s,"A",165,1700,3); h=" ".join(w[:-1]); g=sz*.26; w1=tx(h,"A",sz,3).shape[1]-40 if h else -g; w2=tx(w[-1],"A",sz,3).shape[1]-40; x=W/2-(w1+g+w2)/2
    if h: text(im,h,x,815,"A",sz,WH,a,sp=3,r=26,shadow=.9)
    text(im,w[-1],x+w1+g,815,"A",sz,AM,a,sp=3,r=26,shadow=.9,grad=GOLD)
def ov_hook(f,t,T,s):                                            # opening words, big and instant, in step with the voice: ov="HOOK|text"
    s=s.split("|",1)[1].upper(); im=f.copy(); im*=1-.62*SHD; hook_line(im,s,ez((t+.12)/.3)); return f+(im-f)*ez((T-t)/.35)
def ov_words(f,t,cue,s,D):                                      # ov="WORDS|phrase from the line": each word lands as it is spoken, the last one in the chapter colour
    w=s.split("|",1)[1].upper().split(); e=min(D,cue[-1]+1.3); k0=ez((t-cue[0]+.25)/.4)*ez((e-t)/.4)
    if k0<=0: return f
    im=f*(1-.66*SHD*k0); sz=fit(" ".join(w),"A",172,1640,3); gap=sz*.26; ww=[tx(x,"A",sz,3).shape[1]-40 for x in w]; x=W/2-(sum(ww)+gap*(len(w)-1))/2
    for j,(s_,q) in enumerate(zip(w,ww)): rise(im,s_,x,800,t-cue[j]+.10,"A",sz,AM if j==len(w)-1 else WH,3,dur=.5); x+=q+gap
    return f+(im-f)*ez((e-t)/.4)
def band(im,k,cols):                                            # k 0..1 colour bands sweep in until they cover the frame, 1..2 they sweep off: joins two chapters
    s=(XX+(H-YY)*.45)/(W+H*.45)
    for j,c in enumerate(cols):
        d=j*.16; a=eo2((k-d)/(1-.32)) if k<1 else 1; b=eo2((k-1-(len(cols)-1-j)*.16)/(1-.32)) if k>1 else 0; m=(np.clip((a*1.02-s)*60,0,1)*np.clip((s-b*1.02+.02)*60,0,1))[...,None]; im=im*(1-m)+np.array(c,np.float32)*m
    return im
eo2=lambda x:(lambda x:x*x*(3-2*x))(c01(x))
def ov_end(f,t,T): im=f*(1-.45*ez(t/1.2)); text(im,"RELATERIPPLES",W/2,96,"A",170,WH,ez((t-.3)/.9),sp=8,anchor="c",grad=GOLD,r=24); text(im,"REAL ANIMALS.  REAL FACTS.",W/2,292,"Inter-SemiBold",34,WH,ez((t-.7)/.9),sp=8,anchor="c"); return im
if __name__=="__main__":                                          # FILM=slug python3 gfx.py NAME FRAMES sec sec sec -> work/<slug>/pv_NAME.jpg
    cv2.setNumThreads(2); name,n=sys.argv[1],int(sys.argv[2]); gg,lk=next((s["gx"],b["look"]) for b in plan()[0] for s in b["shots"] if s.get("g")==name); use(lk); want=[int(float(s)*25) for s in sys.argv[3:]]; out=[]
    for i,im in enumerate(KIND[gg["kind"]](gg,n)):
        if i in want: out.append(cv2.resize(im.clip(0,255).astype(np.uint8),(960,540),interpolation=cv2.INTER_AREA))
        if i>=max(want): break
    cv2.imwrite(f"{WK}/pv_{name}.jpg",np.hstack(out)); print(f"{WK}/pv_{name}.jpg")
