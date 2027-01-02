import cv2,os,subprocess,numpy as np,math,functools
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080; M2="../m2"; IF="/usr/share/fonts/opentype/inter/"
AM=(86,182,250); SAND=(150,214,250); WH=(244,250,255)          # BGR
c01=lambda x:max(0.,min(1.,x)); ez=lambda x:(lambda x:x*x*(3-2*x))(c01(x)); eo=lambda x:1-(1-c01(x))**4
def F(n,s): return ImageFont.truetype("anton.ttf" if n=="A" else IF+n+".otf",s)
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
def label(im,a,b,x,y,t,w=520):
    im*=1-.62*SHD*ez(t/.7)
    line(im,x,y,x+w*eo(t/.9),y+4,AM,c01(t/.2)); rise(im,a,x,y+24,t-.15,"Inter-SemiBold",42,WH,2)
    if b: text(im,b,x,y+88,"Inter-Medium",27,(205,218,228),ez((t-.5)/.6),shadow=.4)
def vid(id_,ss,n,vf="scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080",w=W,h=H):
    p=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-threads","1","-ss",str(ss),"-i",f"../raw/{id_}.mp4","-vf",vf+",setpts=N/25/TB","-r","25","-frames:v",str(n),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); last=None
    for i in range(n):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3: last=np.frombuffer(b,np.uint8).reshape(h,w,3).astype(np.float32)
        yield last.copy()
    p.stdout.close(); p.wait()
def plate(name,i):
    d=f"{M2}/fr_{name}"; n=len([f for f in os.listdir(d) if f[0]=="m"]); i=min(i,n-1)
    return cv2.imread(f"{d}/{i+1:04d}.jpg").astype(np.float32),cv2.imread(f"{d}/m{i+1:04d}.png",0).astype(np.float32)/255
VIG=(lambda y,x:1-.42*np.clip(((x/960-1)**2+(y/540-1)**2)/2,0,1)**1.2)(*np.mgrid[0:H,0:W].astype(np.float32))[...,None]
SKY=np.linspace(1,0,H,dtype=np.float32)[:,None,None]
def dusk(im,k,tint=(.80,.86,1.0)): return im*(1-k+k*np.array(tint,np.float32)*.5)
# 1 ---- title: the mother walks in front of the words
def g_title(n):
    for i in range(n):
        t=i/25; f,m=plate("title",i); m3=m[...,None]; k=ez((t-.3)/1.3); im=(f*(1-.58*k))*(1-m3)+f*(1+.04*k)*m3
        a=ez((t-.5)/1.2); s=1+.0
        text(im,"18 MONTHS",W/2,138,"A",380,WH,a,sp=12,behind=m*.995,anchor="c",grad=(120,196,250),r=26)
        line(im,W/2-190*eo((t-1.2)/1),846,W/2+190*eo((t-1.2)/1),850,AM,c01((t-1.2)/.3))
        text(im,"A CHEETAH MOTHER AGAINST THE ODDS",W/2,876,"Inter-SemiBold",40,WH,ez((t-1.4)/.8),sp=8,anchor="c")
        text(im,"Told with footage of many different cheetahs, some filmed in parks and zoos",W/2,985,"Inter-Medium",27,(215,225,232),ez((t-1.8)/.8),anchor="c"); yield im*VIG
# 2 ---- 125 real cubs on the plain
def g_dots(n):
    import random; R=random.Random(11); base=next(vid("33660358",3,1)); base=cv2.GaussianBlur(base,(0,0),7); bg=np.zeros_like(base); hz=430
    sky=cv2.resize(base[:500],(W,hz)); gr=cv2.resize(base[520:],(W,H-hz)); bg[:hz]=sky*np.array([.42,.40,.50],np.float32); bg[hz:]=gr*np.array([.34,.40,.48],np.float32); bg=cv2.GaussianBlur(bg,(0,0),5)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); glow=np.exp(-(((xx-960)/900)**2+((yy-hz)/150)**2))[...,None]; bg+=glow*np.array([30,95,190],np.float32)*.75
    sp=[cv2.imread(f"{M2}/cub{i}.png",-1).astype(np.float32) for i in range(5) if os.path.exists(f"{M2}/cub{i}.png")]
    A=bg.copy(); B=bg.copy(); D=np.zeros((H,W),np.float32); Z=np.zeros((H,W),np.float32); S=np.zeros((H,W),np.float32); rows=[18,17,16,15,14,13,12,11,9]; L0=[]; ID=np.zeros((H,W),np.int32); AR=[]
    for r,c in enumerate(rows):
        q=(r/8)**1.25; yb=hz+72+q*(1050-hz-72); hh=78+q*190; span=1560+q*420
        for j in range(c):
            x=W/2+((j+.5)/c-.5)*span+R.uniform(-.16,.16)*span/c; y=yb+R.uniform(-9,9)*(1+q); s=R.choice(sp); h=int(hh*R.uniform(.9,1.08)); w=int(s.shape[1]*h/s.shape[0]); o=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA)
            if R.random()<.5: o=o[:,::-1]
            x0,y0=int(x-w/2),int(y-h); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h); o=o[Y0-y0:Y1-y0,X0-x0:X1-x0]; L0.append((r,q,x,y,w,h,X0,Y0,X1,Y1,o,R.random())); ID[Y0:Y1,X0:X1][o[...,3]>128]=len(L0); AR.append((o[...,3]>128).sum())
    vis=np.bincount(ID.ravel(),minlength=len(L0)+1)[1:]/np.maximum(AR,1); keep=set()
    for lo,hi,rs in ((180,520,(5,6)),(560,860,(6,7,8)),(900,1180,(4,5)),(1180,1420,(7,8)),(1430,1760,(5,6)),(600,1300,(2,3))):
        e=[k for k,l in enumerate(L0) if lo-60<=l[2]<=hi+60 and 2<=l[0]<=8 and all(abs(l[2]-L0[m][2])>110 for m in keep)]; keep.add(max(e,key=lambda k:min(vis[k],.97)*10-abs(L0[k][0]-rs[0])*.25))
    for k,(r,q,x,y,w,h,X0,Y0,X1,Y1,o,rnd) in enumerate(L0):
        a=o[...,3:]/255; lit=.62+.38*q; sel=k in keep
        sd=np.exp(-(((xx[Y0:min(H,Y1+14),X0:X1]-x)/(w*.42))**2+((yy[Y0:min(H,Y1+14),X0:X1]-y+3)/(h*.07))**2))[...,None]*.6
        for L in(A,B): L[Y0:min(H,Y1+14),X0:X1]*=1-sd
        col=o[...,:3]*np.array([.80,.92,1.08],np.float32)*lit; al=a if sel else a*.62
        A[Y0:Y1,X0:X1]=A[Y0:Y1,X0:X1]*(1-a)+col*a; B[Y0:Y1,X0:X1]=B[Y0:Y1,X0:X1]*(1-al)+((col/lit*1.18) if sel else np.array([14,16,20],np.float32))*al
        g=a[...,0]>.4; D[Y0:Y1,X0:X1][g]=9 if sel else rnd; Z[Y0:Y1,X0:X1][g]=q
        S[Y0:Y1,X0:X1]=np.maximum(S[Y0:Y1,X0:X1]*(1-a[...,0]),a[...,0]) if sel else S[Y0:Y1,X0:X1]*(1-a[...,0])
    print("survivor visibility",[round(float(vis[k]),2) for k in keep],flush=True)
    halo=cv2.GaussianBlur(S,(0,0),34)*1.5; D=np.where(D==0,.5,D); D2=np.where(D>5,0,D)
    for i in range(n):
        t=i/25; t1=3.9; ap=np.clip((t*1.25-.15-Z*.9)/.7,0,1)[...,None]; X=np.clip((t-t1-D2*1.15)/.7,0,1)[...,None]; X=X*X*(3-2*X)
        im=bg*(1-ap)+A*ap; im=im*(1-X)+B*X; k=ez((t-t1-.5)/1.3); im=im+halo[...,None]*(1-S[...,None])*np.array([40,120,210],np.float32)*k
        c=125 if t<t1 else max(6,round(125-119*ez((t-t1)/1.9))); a=ez(t/.6)
        m=text(im,str(c),W/2-16,52,"A",230,WH if c>6 else (120,206,255),a,anchor="r",r=22)
        text(im,"CUBS" if t<t1+.5 else "SURVIVED",W/2+26,70,"A",104,WH,a,sp=3); 
        if t>t1+.5: text(im,"About 4.8% made it to adolescence",W/2+30,213,"Inter-Medium",30,(215,225,232),ez((t-t1-.9)/.6))
        else: text(im,"Serengeti Plains study",W/2+30,213,"Inter-Medium",30,(215,225,232),a)
        yield im*VIG
# 3 ---- the lion and 78%
def g_lions(n):
    for i in range(n):
        t=i/25; f,m=plate("lion",i); m3=m[...,None]; k=ez((t-.5)/1.4); w=np.array([.55,.74,.98],np.float32); im=f*(1-k+k*w*.74)*(1-m3)+f*np.array([.93,.98,1.04],np.float32)*m3
        c=round(78*ez((t-1.6)/2.3)); a=ez((t-1.4)/.8)
        text(im,f"{c}",700,190,"A",560,WH,a,behind=m,anchor="r",grad=(110,190,250),r=28); text(im,"%",1200,190,"A",560,WH,a,behind=m,grad=(110,190,250),r=28)
        label(im,"DEATHS BLAMED ON LIONS","Cheetah cubs, Serengeti Plains study",110,892,t-2.6,560); yield im*VIG
# 4 ---- the run: speed, then distance
def g_run(n):
    cut=6.2; N1=int(cut*25); sc=.85; ox,oy=W-int(W*sc),130; T=np.float32([[sc,0,ox],[0,sc,oy]]); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); top=1-.62*(1-np.clip(yy/620,0,1))[...,None]; bot=1-.80*SHD
    def spd(t): return 58*ez((t-.05)/1.7) if t<4.1 else 58-28*ez((t-4.1)/1.0)
    for i in range(min(n,N1)):
        t=i/25; v=spd(t); f,m=plate("walk",i); F_=cv2.warpAffine(f,T,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101); M_=cv2.warpAffine(m,T,(W,H),flags=cv2.INTER_AREA); m3=M_[...,None]
        fs,ms=cv2.resize(F_,(960,540),interpolation=cv2.INTER_AREA),cv2.resize(cv2.dilate(M_,np.ones((9,9))),(960,540)); k=int(3+v*1.5)|1; w=(1-ms)+1e-3; q=cv2.blur(cv2.blur(fs*w[...,None],(k,3)),(k,1))/cv2.blur(cv2.blur(w,(k,3)),(k,1))[...,None]; bg=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)
        im=bg*np.array([.50,.58,.68],np.float32)*top*(1-m3)+F_*np.array([.96,1.0,1.04],np.float32)*m3
        a=ez(t/.5); text(im,f"{round(v)}",930,62,"A",410,WH,a,sp=4,behind=M_,anchor="r",grad=(110,190,250),r=26); text(im,"MPH",985,62,"A",410,WH,a,sp=4,behind=M_,grad=(110,190,250),r=26)
        im*=1-(1-bot)*a; x0,x1,y=120,1800,1010
        for k in range(0,61): xk=x0+(x1-x0)*k/60; h=26 if k%10==0 else 12; line(im,xk-1,y-h,xk+1,y,WH,a*(.9 if k<=v else .30))
        for k in range(0,61,10): text(im,str(k),x0+(x1-x0)*k/60,y+14,"Inter-Medium",24,(215,225,232),a,anchor="c",shadow=.4)
        xv=x0+(x1-x0)*v/60; line(im,x0,y,xv,y+4,AM); put(im,BLOB,xv-60,y-58,(70,165,255),.95,add=True)
        nm="FASTEST RUN RECORDED" if t<4.2 else "A TYPICAL CHASE"; aa=ez((t-.8)/.6) if t<4.2 else ez((t-4.5)/.5); text(im,nm,120,852,"Inter-SemiBold",42,WH,aa,sp=2); text(im,"367 runs by wild cheetahs, tracked by GPS collar",120,914,"Inter-Medium",27,(215,225,232),ez((t-1.0)/.6))
        yield im*VIG
    # distance over the real savanna, seen from the air
    L,HH=1760,560; cw,ch_=L+160,HH+160; fld=np.zeros((ch_,cw),np.float32); tint=np.zeros((ch_,cw),np.float32); tint[80:80+HH,80:80+L]=1
    for k in range(0,21):
        x=80+int(k*L/20); fld[80:80+HH,x-(3 if k%10==0 else 1):x+(4 if k%10==0 else 2)]=1 if k%10==0 else .55
    fld[78:84,78:82+L]=1; fld[76+HH:82+HH,78:82+L]=1
    for k in range(100):
        x=80+int(k*2*L/200)+4
        for y in(80+HH//3,80+2*HH//3): fld[y-7:y+7,x:x+2]=.45
    for fi in(0,1):
        for a,d in enumerate((10,20,30,40,50,40,30,20,10)):
            g=cv2.resize(tx(str(d),"A",60),None,fx=1,fy=1); xx0=int(80+(fi*10+a+1)*L/20-g.shape[1]/2); fld[80+HH-100:80+HH-100+g.shape[0],xx0:xx0+g.shape[1]]=np.maximum(fld[80+HH-100:80+HH-100+g.shape[0],xx0:xx0+g.shape[1]],g*.75)
    src=np.float32([[80,80],[80+L,80],[80+L,80+HH],[80,80+HH]]); dst=np.float32([[330,470],[1590,470],[1830,960],[90,960]]); P=cv2.getPerspectiveTransform(src,dst); FL=cv2.warpPerspective(fld,P,(W,H),flags=cv2.INTER_AREA); TI=cv2.warpPerspective(tint,P,(W,H)); FG=cv2.GaussianBlur(FL,(0,0),7)
    fr,mr=plate("walk",77); ys,xs=np.where(mr>.5); sp=np.dstack([fr,mr*255])[ys.min():ys.max(),xs.min():xs.max()][:,::-1]; sp=cv2.resize(sp,(330,int(330*sp.shape[0]/sp.shape[1])),interpolation=cv2.INTER_AREA)
    for i,f in enumerate(vid("33660356",2,max(1,n-N1))):
        t=i/25; im=dusk(f,.9,(.70,.84,1.0)); a=ez(t/.8); im*=1-.28*TI[...,None]*a; rv=np.clip((t*1900-xx)/260,0,1); im+=(FL*.85+FG*.5)[...,None]*rv[...,None]*np.array([225,240,250],np.float32)*.8
        d=190*ez((t-.35)/2.3); xe=80+d*L/200; tr=np.zeros((ch_,cw),np.float32); mid=80+HH//2
        if d>.5: tr[mid-9:mid+9,80:int(xe)]=np.linspace(.25,1,int(xe)-80)[None]
        TR=cv2.warpPerspective(tr,P,(W,H)); im+=(TR[...,None]*np.array([90,190,255],np.float32)+cv2.GaussianBlur(cv2.resize(TR,(480,270)),(0,0),7).repeat(4,0).repeat(4,1)[...,None]*np.array([40,130,255],np.float32)*1.5)
        p=cv2.perspectiveTransform(np.float32([[[xe,mid]]]),P)[0,0]; put(im,BLOB,p[0]-60,p[1]-60,(70,165,255),.9*c01(d/5),add=True); q=sp; put(im,q[...,3]/255,p[0]-230,p[1]-q.shape[0]+18,q[...,:3],c01(t/.5))
        text(im,f"{round(d)}",120,60,"A",300,WH,ez(t/.4),grad=(120,196,250),r=24); wd=tx(f"{round(d)}","A",300).shape[1]-40; text(im,"YARDS",120+wd+28,86,"A",92,AM,ez(t/.4)); text(im,"THE AVERAGE RUN",1796,96,"A",84,WH,ez((t-.2)/.6),sp=3,anchor="r"); text(im,"Less than two football fields",1796,212,"Inter-SemiBold",36,SAND,ez((t-3.1)/.6),anchor="r"); text(im,"Royal Veterinary College, Nature, 2013",1796,1012,"Inter-Medium",24,(215,225,232),ez((t-.6)/.6),anchor="r",shadow=.7)
        yield im*VIG
TOP=1-.72*(1-np.clip(np.arange(H)/330,0,1)**1.3)[:,None,None].astype(np.float32)
yb,xb=np.mgrid[-60:60,-60:60].astype(np.float32); rr=np.sqrt(xb**2+yb**2); BLOB=np.exp(-(rr/24)**2)*.8+np.exp(-(rr/7)**2)*1.2; BLOB*=np.clip((60-rr)/12,0,1)
# 5 ---- four chances, one meal
def g_four(n):
    pw=480; C=[("37399013",11.5,.52),("30972324",.4,.80),("39157033",3.5,.36),("39157029",3,.33)]; V=[]
    for id_,ss,cx in C:
        vf="scale=-2:1080,crop=540:1080:min(max(iw*%.2f-270\\,0)\\,iw-540):0"%cx
        if id_=="30972324": vf="scale=-2:1700,crop=540:1080:min(max(iw*%.2f-270\\,0)\\,iw-540):330"%cx
        if id_=="39157029": vf="scale=-2:1620,crop=540:1080:min(max(iw*.30-270\\,0)\\,iw-540):40,huesaturation=colors=r+m:saturation=-0.75:intensity=-0.25:strength=3"
        V.append(vid(id_,ss,n,vf,540,1080))
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); sl=xx+(yy-540)*.10
    for i in range(n):
        t=i/25; im=np.zeros((H,W,3),np.float32)
        for j,v in enumerate(V):
            f=next(v); x0=j*480-30; M_=np.clip((sl-(j*480+(5 if j else -200))),0,1)*np.clip((((j+1)*480-5 if j<3 else 2300)-sl),0,1); a=eo((t-j*.10)/.8)
            big=np.zeros((H,W,3),np.float32); X0=max(0,x0); X1=min(W,x0+540); big[:,X0:X1]=f[:,X0-x0:X1-x0]; 
            if x0+540<W or j==3: pass
            if j<3: k=ez((t-1.55-j*.28)/.45); g=big.mean(2,keepdims=True); big=big*(1-k)+g*np.array([.95,.9,.88],np.float32)*.26*k
            else: k=ez((t-2.4)/.7); big=big*(.82+.26*k)
            im+=big*M_[...,None]*a
        for j in range(4):
            g=ez((t-.3-j*.1)/.5); k=ez((t-1.55-j*.28)/.45) if j<3 else 0; xc=j*480+240
            if j<3: text(im,"NO MEAL",xc-36,880,"A",76,(185,195,202),k,sp=3,anchor="c")
            else: text(im,"A MEAL",xc-36,864,"A",104,(120,206,255),ez((t-2.5)/.6),sp=3,anchor="c",r=24)
        im*=TOP; text(im,"ONLY ABOUT 1 RUN IN 4 WORKS",W/2,70,"A",112,WH,ez((t-.2)/.6),sp=3,anchor="c",r=26); yield im
# 6 ---- lights going out, then the land
def g_range(n):
    cut=int(5.0*25); rng=np.random.default_rng(5); hw,hh=960,540; NB=44; LY=np.zeros((NB,hh,hw),np.float32); order=rng.permutation(1000)
    for q in range(1000):
        z=rng.random()**1.6; y=250+z*275; x=rng.uniform(12,hw-12); r=1.0+2.6*z; b=NB-1 if order[q]<70 else int(rng.integers(0,NB-1)); R=int(r*7)+2; X,Y=int(x),int(y); ya,xa=np.mgrid[-R:R+1,-R:R+1].astype(np.float32); g=np.exp(-(xa**2+ya**2)/(r*r))+.30*np.exp(-(xa**2+ya**2)/(r*r*9))
        y0,y1,x0,x1=max(0,Y-R),min(hh,Y+R+1),max(0,X-R),min(hw,X+R+1); LY[b,y0:y1,x0:x1]+=g[y0-Y+R:y1-Y+R,x0-X+R:x1-X+R]*(.55+.45*z)*rng.uniform(.7,1.1)
    for i,f in enumerate(vid("33660362",1,min(n,cut))):
        t=i/25; g=f.mean(2,keepdims=True); im=(g*.5+f*.5)*np.array([.42,.27,.22],np.float32); im=np.where(True,im,im); w=np.array([ez((t-.05)/.7)*(1-(ez((t-1.25-2.1*b/(NB-1))/.45) if b<NB-1 else 0))*(.9+.1*math.sin(t*2.1+b)) for b in range(NB)],np.float32); w[-1]*=1+.35*ez((t-3.2)/.8)
        l=cv2.resize(np.tensordot(w,LY,1),(W,H),interpolation=cv2.INTER_CUBIC).clip(0); im+=l[...,None]*np.array([70,170,255],np.float32)+np.clip(l-.75,0,1)[...,None]*150
        k=ez((t-1.25)/2.2); c=100000-93000*k
        text(im,f"{int(round(c/500)*500):,}",120,128,"A",300,WH,ez(t/.4),grad=(120,196,250),r=24)
        if t<1.25: text(im,"WILD CHEETAHS, AROUND 1900",128,62,"Inter-SemiBold",42,WH,ez(t/.5),sp=2)
        else: text(im,"TODAY, FEWER THAN",128,62,"Inter-SemiBold",42,SAND,ez((t-1.7)/.7),sp=2); text(im,"ADULTS LEFT IN THE WILD",128,452,"Inter-SemiBold",42,WH,ez((t-3.1)/.6),sp=2)
        text(im,"Each light is 100 cheetahs",1796,74,"Inter-Medium",27,(215,225,232),ez((t-.3)/.6),anchor="r"); yield im*VIG
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    for i,f in enumerate(vid("33660369",1,max(0,n-cut))):
        t=i/25; e=W*.90*ez((t-.35)/1.7); m=np.clip((e-xx)/6,0,1)[...,None]; g=f.mean(2,keepdims=True); im=f*np.array([.9,1.0,1.1],np.float32)*(1-m)+g*np.array([.36,.34,.33],np.float32)*m; ed=np.exp(-((xx-e)/5)**2)+.4*np.exp(-((xx-e)/45)**2); im+=ed[...,None]*np.array([80,175,255],np.float32)*c01((t-.35)/.2)
        text(im,f"{round(90*ez((t-.35)/1.7))}%",120,330,"A",430,WH,ez((t-.2)/.5),grad=(150,190,215),r=26); text(im,"OF THEIR LAND IS GONE",130,800,"A",92,WH,ez((t-.9)/.6),sp=3); text(im,"Cheetah Conservation Fund",132,930,"Inter-Medium",27,(215,225,232),ez((t-1.1)/.6)); yield im*VIG
# 7 ---- seven times, behind the tree
def g_seven(n):
    for i,f in enumerate(vid("16680510",1,n)):
        t=i/25; l=cv2.GaussianBlur(f.min(2),(0,0),1.0); hz=700; m=1-np.clip((l-88)/34,0,1); m[hz:]=1; m=cv2.GaussianBlur(m,(0,0),.8); k=ez(t/1.0); im=f*(1-.30*k*(1-m[...,None])); text(im,"7X",120,92,"A",620,WH,ez((t-.2)/.8),sp=10,behind=m,grad=(110,190,250),r=24)
        label(im,"MORE LIKELY TO SURVIVE","Kalahari cubs, compared with the Serengeti",110,872,t-.7,560); yield im*VIG
# 8 ---- the thief
def g_thief(n):
    for i in range(n):
        t=i/25; f,m=plate("thief",i); m3=m[...,None]; k=ez(t/1.0); im=f*(1-.50*k)*(1-m3)+f*m3; text(im,"1 IN 10",W/2+40,150,"A",560,WH,ez((t-.2)/.8),sp=16,behind=m,anchor="c",grad=(110,190,250),r=26)
        label(im,"OR MORE KILLS ARE STOLEN","Serengeti. About 78% of the thieves were spotted hyenas",110,872,t-.6,560); yield im*VIG
G=dict(title=g_title,dots=g_dots,lions=g_lions,run=g_run,four=g_four,range=g_range,seven=g_seven,thief=g_thief)
def render(name,n,out):
    p=subprocess.Popen(["ffmpeg","-nostdin","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-","-threads","1","-c:v","libx264","-preset","ultrafast","-crf","10","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    for im in G[name](n): p.stdin.write(im.clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
MON={"DAY 1":0,"WEEK 6":1.4,"MONTH 6":6,"MONTH 18":18}; PREV={"DAY 1":0,"WEEK 6":0,"MONTH 6":1.4,"MONTH 18":6}
SHD=(np.clip((np.arange(H)-520)/560,0,1)**1.4)[:,None,None].astype(np.float32)
def ov_chapter(f,t,T,ch):
    im=f.copy(); im*=1-.80*SHD*ez(t/.7); a,b=ch
    line(im,120,716,120+110*eo((t-.1)/.8),721,AM,c01(t/.2)); rise(im,a,120,742,t-.2,"Inter-SemiBold",38,AM,9); rise(im,b.upper(),116,800,t-.35,"A",150,WH,3,dur=.95)
    if a in MON:
        x0,x1,y=120,1800,1018; k=eo((t-.3)/1.2); line(im,x0,y,x0+(x1-x0)*k,y+2,(210,220,228),.55)
        for q in range(19):
            x=x0+(x1-x0)*q/18
            if x<=x0+(x1-x0)*k: line(im,x-1,y-(12 if q%6==0 else 6),x+1,y+3,WH,.8)
        text(im,"18 MONTHS",x1,y-50,"Inter-SemiBold",24,(215,225,232),ez((t-1.1)/.6),sp=3,anchor="r",shadow=.4)
        p=PREV[a]+(MON[a]-PREV[a])*ez((t-.9)/1.8); xp=x0+(x1-x0)*p/18; line(im,x0,y-1,xp,y+4,AM,ez((t-.5)/.5)); put(im,BLOB,xp-60,y-59,(70,165,255),.95*ez((t-.6)/.5),add=True)
    o=ez((T-t)/.6); return f+(im-f)*o
def ov_lower(f,t,T,s):
    a,b=s.split("|"); im=f.copy(); im*=1-.72*SHD*ez(t/.6); line(im,120,838,120+90*eo(t/.8),843,AM,c01(t/.2)); rise(im,a.upper(),120,862,t-.12,"Inter-SemiBold",32,SAND,5); rise(im,b.upper(),117,912,t-.25,"A",92,WH,2,dur=.9); o=ez((T-t)/.6); return f+(im-f)*o
def ov_end(f,t,T):
    im=f*(1-.45*ez(t/1.2)); text(im,"RELATERIPPLES",W/2,96,"A",170,WH,ez((t-.3)/.9),sp=8,anchor="c",grad=(120,196,250),r=24); text(im,"REAL ANIMALS.  REAL FACTS.",W/2,292,"Inter-SemiBold",34,WH,ez((t-.7)/.9),sp=8,anchor="c"); return im
if __name__=="__main__":                                      # preview: gfx.py name n sec sec sec
    import sys; cv2.setNumThreads(1); name,n=sys.argv[1],int(sys.argv[2]); want={int(float(s)*25):k for k,s in enumerate(sys.argv[3:])}; out={}
    for i,im in enumerate(G[name](n)):
        if i in want: out[want[i]]=cv2.resize(im.clip(0,255).astype(np.uint8),(960,540),interpolation=cv2.INTER_AREA)
        if len(out)==len(want): break
    cv2.imwrite(f"pv_{name}.jpg",np.hstack([out[k] for k in sorted(out)]))
