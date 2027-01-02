"""FILM=slug python3 audio.py   voice + original music + ambience -> audio.m4a, captions.srt, chapters.txt"""
import numpy as np,math,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from core import *
SR=48000; P,T=plan(); n=int(T*SR); rng=np.random.default_rng(3)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],"band",fs=SR,output="sos"),x); lp=lambda x,a:sosfilt(butter(2,a,"low",fs=SR,output="sos"),x)
V=np.zeros(n,np.float32)
for b in P:
    a,sr,_=vo(B[b["i"]]); g=math.gcd(SR,sr); a=resample_poly(a.astype(np.float32),SR//g,sr//g); p=int((b["t"]+b["lead"])*SR); V[p:p+len(a)]+=a[:n-p]
V=sosfilt(butter(2,70,"high",fs=SR,output="sos"),V); V/=np.abs(V).max()
# ---- music: slow pads and sparse soft piano, one mood per chapter
ch=[b["t"] for b in P if b["ch"]]; names=["open"]+[b["ch"][0] for b in P if b["ch"]]; starts=[0]+ch+[T]
N=lambda m:440*2**((m-69)/12)
PR={"warm":[[50,57,62,66,69],[47,54,62,66,71],[43,50,59,62,66],[45,52,61,64,69]],
    "hope":[[48,55,64,67,72],[45,52,60,64,71],[41,48,57,60,67],[43,50,59,62,69]],
    "dark":[[45,52,57,60,64],[41,48,57,60,64],[38,45,53,57,62],[40,47,55,59,64]],
    "tense":[[38,45,50,53,57],[38,45,51,55,58],[36,43,51,55,60],[38,45,50,52,57]]}
MD=dict(FILM.MOODS); mood={nm:MD.get(nm,("dark" if nm=="open" else ("warm","hope","tense","dark")[k%4])) for k,nm in enumerate(names)}
L=np.zeros(n,np.float32); R=np.zeros(n,np.float32)
def put(s,t0,g,pan=0):
    p=int(t0*SR)
    if p>=n: return
    s=s[:n-p].astype(np.float32); L[p:p+len(s)]+=s*g*(1-pan)*.7; R[p:p+len(s)]+=s*g*(1+pan)*.7
def piano(f,d=4.5):
    t=np.arange(int(d*SR))/SR; s=sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(.8+.55*k)) for k,a in((1,1),(2,.42),(3,.16),(4,.07)))
    return s*np.minimum(1,t/.008)
def pad(f,d):
    t=np.arange(int(d*SR))/SR; s=sum(np.sin(2*np.pi*f*dt*t+p)+.25*np.sin(4*np.pi*f*dt*t+p) for dt,p in((.9985,0),(1.0015,1.7)))
    a=min(1.8,d/3); return s*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)
bar=6.4
for name,s0,s1 in zip(names,starts,starts[1:]):
    pr=PR[mood[name]]; t=s0+(.3 if s0 else 0); k=0; r=np.random.default_rng(len(name)*7)
    while t<s1-1.5:
        c=pr[k%4]; d=min(bar*1.25,s1-t+.8)
        for j,m in enumerate(c): put(pad(N(m),d),t,.030 if j else .05,(-.5,.5,-.3,.3,0)[j])
        if not(mood[name]=="dark" and k%2):
            for q,(o,m) in enumerate(((0,c[3]),(1.6,c[4]),(3.2,c[2]+12),(4.8,c[3]+12))):
                if r.random()<(.55 if mood[name] in("tense","dark") else .85) and t+o<s1-1.5: put(piano(N(m)),t+o+r.uniform(0,.03),r.uniform(.07,.11),r.uniform(-.35,.35))
        t+=bar; k+=1
# heartbeat under every beat marked fx="pulse"
tt=np.arange(int(.5*SR))/SR; th=np.sin(2*np.pi*(48*tt+18*(1-np.exp(-tt*25))/25))*np.exp(-tt*9)
def spans(tag):
    o=[]
    for b in P:
        if tag in b["fx"]:
            e=b["t"]+b["n"]/FPS
            if o and abs(o[-1][1]-b["t"])<.05: o[-1][1]=e
            else: o.append([b["t"],e])
    return o
for i0,i1 in spans("pulse"):
    t=i0
    while t<i1: put(th,t,.22*min(1,(t-i0+1)/6)); put(th,t+.3,.13*min(1,(t-i0+1)/6)); t+=1.15
# soft low swell and two held piano notes under each graphic reveal and chapter card
def swell(f,d=4.2):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.minimum(1,t/.45)**2*np.exp(-np.maximum(0,t-.45)*1.05)*np.minimum(1,(d-t)/.5)
AT=dict(strip=lambda g:tuple(g["ats"]),title=lambda g:(g.get("at",.35)+.3,),big=lambda g:(g.get("at",.35)+.2,),crowd=lambda g:(g.get("turn",3.9)+.7,),panels=lambda g:(g.get("turn",1.5)+.9,),lights=lambda g:(g.get("turn",1.25)+.2,),wipe=lambda g:(.4,),meter=lambda g:(.3,),versus=lambda g:(g.get("first",.3),g.get("turn",1.6))); ev=[0.05]+[x+.35 for x in ch]
for b in P:
    o=0
    for x in b["shots"]:
        if "g" in x: g=x["gx"]; ev+=[b["t"]+o+k for k in AT[g["kind"]](g)]
        o+=x["n"]/25
for t0 in ev:
    m=next(nm for nm,u,v in zip(names,starts,starts[1:]) if u<=t0<v); c=PR[mood[m]][0]; put(swell(N(c[0]-5 if c[0]>45 else c[0])),t0,.20); put(piano(N(c[0]+12),5),t0+.25,.10,-.2); put(piano(N(c[3]+12),5),t0+.45,.06,.25)
M=np.stack([L,R],1); ir=rng.normal(0,1,(int(2.4*SR),2))*np.exp(-np.arange(int(2.4*SR))/(.55*SR))[:,None]; ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(lp(M[:,c],4500),ir[:,c])[:n] for c in(0,1)],1); M=M*.75+wet*.38
# ---- ambience: AMB = wind | water | ice | forest | none; fx "night" adds crickets, "rain" adds a storm, "quiet" mutes the music
ts=np.arange(n)/SR; slow=lambda a,b,c:.55+.25*np.sin(2*np.pi*ts/a+b)+.2*np.sin(2*np.pi*ts/c); lo,hi,am=dict(wind=(110,650,.055),water=(60,380,.075),ice=(260,1500,.045),forest=(300,2200,.022),none=(110,650,0))[FILM.AMB]
A=np.stack([bp(rng.normal(0,1,n),lo,hi)*slow(7 if FILM.AMB=="water" else 11,.3+c,17.3) for c in(0,1)],1)*am
def env(a,b,f=1.5): return np.clip((ts-a)/f,0,1)*np.clip((b-ts)/f,0,1)
cr=np.zeros(n); ra=np.zeros((n,2)); S=np.zeros(n)
if spans("night") and FILM.AMB not in("water","ice"):
    q=np.sin(2*np.pi*4300*ts)*(np.sin(2*np.pi*27*ts)>0)*np.clip(np.sin(2*np.pi*1.55*ts)*3,0,1)+.6*np.sin(2*np.pi*3850*ts)*(np.sin(2*np.pi*31*ts)>.2)*np.clip(np.sin(2*np.pi*1.2*ts+1)*3,0,1); cr=lp(q,6000)*.012*sum(env(a,b) for a,b in spans("night"))
for a,b in spans("rain"):
    cr*=1-.85*env(a-1,b+1); ra+=np.stack([bp(rng.normal(0,1,n),900,7000) for c in(0,1)],1)*.05*env(a-.5,b+1.5,2.5)[:,None]
    for t0,g in((a+1.0,.5),(b-1.6,.38)):
        d=5; q=np.arange(d*SR)/SR; x=lp(rng.normal(0,1,d*SR),130)*np.exp(-q*.9)*np.minimum(1,q/.12)*(1+.6*np.sin(2*np.pi*2.3*q)*np.exp(-q)); x/=np.abs(x).max(); p=int(max(0,t0)*SR); x=x[:n-p]; S[p:p+len(x)]+=x*g
amb=A+ra+(cr+S)[:,None]
for a,b in spans("quiet"): M*=(1-.92*env(a,b,.8))[:,None]
# ---- duck and mix
e=fftconvolve(np.abs(V),np.ones(int(.35*SR))/(.35*SR),"same"); duck=1-.55*np.clip(e/.05,0,1); duck=fftconvolve(duck,np.ones(int(.4*SR))/(.4*SR),"same")
M/=np.abs(M).max(); out=V[:,None]*.9+M*.34*duck[:,None]+amb*(.45+.55*duck[:,None])
f=int(3*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out=np.tanh(out*.9); sf.write(f"{WK}/mix.wav",out/np.abs(out).max()*.9,SR,subtype="PCM_16")
# ---- subtitles
def tc(x): return f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(x%1*1000):03d}"
q=[]
for b in P:
    sp=vo(B[b["i"]])[2]; w=b["text"].split(); cur=[]; o=b["t"]+b["lead"]
    for i,x in enumerate(w):
        cur.append(i); ln=sum(len(w[j])+1 for j in cur)
        if x[-1] in ".?!" or ln>60 or(x[-1]=="," and ln>34) or i==len(w)-1: q.append((o+sp[cur[0]][0],o+sp[cur[-1]][1]+.15," ".join(w[j] for j in cur))); cur=[]
q=[(a,min(z,q[i+1][0]) if i+1<len(q) else z,s) for i,(a,z,s) in enumerate(q)]
open(f"{WK}/up/captions.srt","w").write("\n".join(f"{i+1}\n{tc(a)} --> {tc(z)}\n{s}\n" for i,(a,z,s) in enumerate(q)))
import re
LU=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",subprocess.run(["ffmpeg","-nostdin","-hide_banner","-i",f"{WK}/mix.wav","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr)[-1])
subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-i",f"{WK}/mix.wav","-af",f"volume={-15-LU:.2f}dB,alimiter=limit=0.80:level=disabled","-c:a","aac","-b:a","256k",f"{WK}/audio.m4a"],check=True)
C="\n".join(f"{int(s//60)}:{int(s%60):02d} {nm}" for nm,s in zip([FILM.META.get("open","The story")]+[b["ch"][1] if b["ch"][0].upper()==b["ch"][1].upper() else f"{b['ch'][0].capitalize()}: {b['ch'][1]}" for b in P if b["ch"]],starts)); open(f"{WK}/up/chapters.txt","w").write(C+"\n"); print("audio",round(T,1),"s"); print(C)
