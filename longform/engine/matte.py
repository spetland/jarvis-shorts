import cv2,numpy as np; from core import *
MODEL=f"{CACHE}/isnet-general-use.onnx"
def sess(n=1):
    import onnxruntime as ort; o=ort.SessionOptions(); o.intra_op_num_threads=n; return ort.InferenceSession(MODEL,o,providers=["CPUExecutionProvider"])
def matte(s,bgr,size=1024):
    h,w=bgr.shape[:2]; x=cv2.resize(bgr,(size,size),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255-.5
    y=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; y=(y-y.min())/(y.max()-y.min()+1e-6); return cv2.resize(y,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
def keep(m,f=.04):
    b=(m>.35).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(b)
    if c<2: return m
    big=st[1:,4].max(); ok=np.isin(l,[j for j in range(1,c) if st[j,4]>big*f]); return m*cv2.dilate(ok.astype(np.uint8),np.ones((15,15)))
def crop_vf(i,z=(1,.5,.5),W=1920,H=1080):
    f,w,h,d=info(i); cw=min(w,h*W/H)/z[0]; ch=cw*H/W; x=min(max(0,w*z[1]-cw/2),w-cw); y=min(max(0,h*z[2]-ch/2),h-ch); return f"crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)}:exact=1,scale={W}:{H}:flags=lanczos,setsar=1"
def frame(i,t,vf="null"):
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-i",raw(i),"-frames:v","1","-vf",vf,"-f","image2pipe","-c:v","bmp","-"],capture_output=True).stdout; return cv2.imdecode(np.frombuffer(b,np.uint8),1)
def seq(i,ss,n,z=(1,.5,.5),sp=1,k=3):
    """frames + animal masks for a moving cut-out, cached; masks every k-th frame, optical flow between"""
    d=f"{WK}/cut/{i}_{ss}_{'_'.join(map(str,z))}_{sp}"; done=f"{d}/done"
    if os.path.exists(done) and int(open(done).read())>=n: return d
    os.makedirs(d,exist_ok=True); sel=f"select='not(mod(n,{sp}))'," if sp>1 else ""
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-ss",str(ss),"-i",raw(i),"-vf",sel+crop_vf(i,z)+(","+FILM.GRADE[str(i)] if str(i) in FILM.GRADE else "")+",setpts=N/25/TB","-r","25","-frames:v",str(n),"-q:v","2",f"{d}/%04d.jpg"],check=True)
    s=sess(1); N=len([f for f in os.listdir(d) if f.endswith("jpg")]); ks=sorted(set(list(range(0,N,k))+[N-1])); dis=cv2.DISOpticalFlow_create(1); im=lambda a:cv2.imread(f"{d}/{a+1:04d}.jpg"); M={a:keep(matte(s,im(a))) for a in ks}
    g=lambda a:cv2.cvtColor(cv2.resize(im(a),(960,540)),cv2.COLOR_BGR2GRAY); yy,xx=np.mgrid[0:540,0:960].astype(np.float32)
    def warp(a,b): f=dis.calc(g(a),g(b),None); return cv2.remap(cv2.resize(M[b],(960,540),interpolation=cv2.INTER_AREA),xx+f[...,0],yy+f[...,1],cv2.INTER_LINEAR)
    for a,b in zip(ks,ks[1:]+[None]):
        cv2.imwrite(f"{d}/m{a+1:04d}.png",(M[a]*255).astype(np.uint8))
        if b is None: break
        for q in range(a+1,b): w=(q-a)/(b-a); cv2.imwrite(f"{d}/m{q+1:04d}.png",(cv2.resize(warp(q,a)*(1-w)+warp(q,b)*w,(1920,1080),interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype(np.uint8))
    open(done,"w").write(str(n)); return d
def still(i,t,box=None,lo=.3,hi=.9,er=5,green=False,solo=True):
    """one clean cut-out as BGRA float; box = x,y,w,h as fractions of the frame"""
    p=f"{WK}/cut/still_{hashlib.md5(repr((i,t,box,lo,hi,er,green,solo)).encode()).hexdigest()[:10]}.png"
    if os.path.exists(p): return cv2.imread(p,-1).astype(np.float32)
    f=frame(i,t); h,w=f.shape[:2]
    if box: x,y,a,b=box; f=f[int(y*h):int((y+b)*h),int(x*w):int((x+a)*w)]
    m=matte(sess(4),f); hd=(m>.5).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(hd)
    if c<2: raise SystemExit(f"no subject found in {i}@{t}")
    if solo: hd=(l==1+st[1:,4].argmax()).astype(np.uint8)
    core=cv2.GaussianBlur(cv2.erode(hd,np.ones((er,er))).astype(np.float32),(0,0),er*.6); a=np.clip((m-lo)/(hi-lo),0,1)*np.clip(core*1.6,0,1); col=f.astype(np.float32)
    if green: col[...,1]=np.minimum(col[...,1],np.maximum(col[...,2]*.86,col[...,0]))
    ys,xs=np.where(a>.5); o=np.dstack([col,a*255])[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(p,o.clip(0,255).astype(np.uint8)); return o.astype(np.float32)
