"""Shared by every step. FILM=<slug> picks longform/films/<slug>.py; everything heavy lives in longform/work/<slug>/."""
import os,sys,json,subprocess,hashlib,importlib.util,numpy as np
E=os.path.dirname(os.path.abspath(__file__)); L=os.path.dirname(E); ROOT=os.path.dirname(L)
SLUG=os.environ.get("FILM") or sys.exit("set FILM=<slug>"); WK=f"{L}/work/{SLUG}"; FPS=25
for d in("raw","vo","seg","cut","sh","v","up"): os.makedirs(f"{WK}/{d}",exist_ok=True)
CACHE=os.path.expanduser("~/.cache/jarvis/film"); os.makedirs(CACHE,exist_ok=True)
class Film: pass
def _load():
    f=Film(); f.B=[]
    def b(text,shots,pause=.45,ov=None,ch=None,fx=""): f.B.append(dict(text=" ".join(text.split()),shots=shots.split(),pause=pause,ov=ov,ch=ch,fx=fx))
    sp=importlib.util.spec_from_file_location("film_"+SLUG,f"{L}/films/{SLUG}.py"); m=importlib.util.module_from_spec(sp); m.b=b; sp.loader.exec_module(m)
    for k,d in dict(TITLE="",GFX={},LOOKS={},GRADE={},MOODS={},AMB="wind",THUMB={},META={},TIMELINE=None,CALM=None,VOICE="bm_george",SPEED=.97).items(): setattr(f,k,getattr(m,k,d))
    return f
FILM=_load(); B=FILM.B
raw=lambda i:f"{WK}/raw/{i}.mp4"
def info(i,_c={}):
    p=f"{WK}/clips.json"
    if not _c and os.path.exists(p): _c.update(json.load(open(p)))
    i=str(i)
    if i not in _c:
        o=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate:stream_side_data=rotation:format=duration","-of","json",raw(i)])); s=o["streams"][0]; a,c=s["r_frame_rate"].split("/"); w,h=s["width"],s["height"]
        if any(abs(int(float(x.get("rotation",0))))%180==90 for x in s.get("side_data_list",[])): w,h=h,w
        _c[i]=[float(a)/float(c),w,h,float(o["format"]["duration"])]; t=p+str(os.getpid()); json.dump(_c,open(t,"w")); os.replace(t,p)
    return _c[i]
vkey=lambda x:f"{WK}/vo/{hashlib.md5((x['text']+FILM.VOICE+str(FILM.SPEED)).encode()).hexdigest()[:10]}.npz"
def vo(x): z=np.load(vkey(x)); return z["a"],int(z["sr"]),z["sp"]
def parse(s):
    """'ID@start[,zoom,cx,cy][*speed][;weight]' or 'G:name[;weight]' (speed 2 plays every 2nd frame: use on 50/60 fps clips for real-time motion)"""
    w=1.
    if ";" in s: s,w=s.split(";"); w=float(w)
    if s[:2]=="G:": return dict(g=s[2:],w=w)
    sp=1
    if "*" in s: s,sp=s.split("*")
    i,r=s.split("@"); r=[float(v) for v in r.split(",")]; r+= [0,1,.5,.5][len(r):]
    return dict(id=i,ss=r[0],z=r[1:],sp=int(sp),w=w)
_nw=lambda s:[w for w in ("".join(c for c in x.lower() if c.isalnum()) for x in s.split())]
def cues(g,x,sp,lead,o):
    """any graphic setting written as "@some words" becomes the moment those words are spoken, counted from the start of the shot"""
    r=dict(FILM.GFX[g]); W_=_nw(x["text"])
    def at(v):
        if not(isinstance(v,str) and v[:1]=="@"): return v
        q=_nw(v[1:]); j=next((j for j in range(len(W_)) if W_[j:j+len(q)]==q),None)
        if j is None: raise SystemExit(f"graphic {g}: words not in the narration: {v}")
        return round(max(.1,lead+float(sp[j][0])-o),2)
    for k,v in r.items(): r[k]=[at(u) for u in v] if k=="ats" else at(v)
    return r
def plan():
    t=0; out=[]; cur=FILM.LOOKS.get("open","ember")
    for i,x in enumerate(B):
        a,sr,sp=vo(x); lead=1.6 if x["ch"] else (.0 if i==0 else .0); n=round((lead+len(a)/sr+x["pause"])*FPS); S=[parse(s) for s in x["shots"]]; W=[s["w"] for s in S]
        c=np.round(np.cumsum([0]+W)/sum(W)*n).astype(int); ws=x["text"].split(); cand=[lead+float(sp[j][0])-.12 for j in range(1,len(ws)) if ws[j-1][-1] in ".,?!"]
        for q in range(1,len(c)-1):
            near=[v for v in cand if abs(v-c[q]/FPS)<(1.3 if "g" in S[q] or "g" in S[q-1] else .95)]
            if near:
                v=round(min(near,key=lambda v:abs(v-c[q]/FPS))*FPS)
                if v-c[q-1]>=32 and c[q+1]-v>=32: c[q]=v
        sh=[]
        for s,a0,a1 in zip(S,c[:-1],c[1:]):
            fr=int(a1-a0)
            if "g" in s: sh.append(dict(g=s["g"],n=fr,gx=cues(s["g"],x,sp,lead,int(a0)/FPS))); continue
            f,w,h,d=info(s["id"]); need=fr*s["sp"]/f; st=s["ss"]; warn=""
            if st+need>d-.08: st=max(0,d-.1-need); warn="TOO LONG for the clip" if need>d-.1 else f"start moved {s['ss']}->{st:.1f}"
            sh.append(dict(id=s["id"],ss=st,n=fr,f=f,w=w,h=h,z=s["z"],sp=s["sp"],warn=warn))
        if x["ch"]: cur=FILM.LOOKS.get(x["ch"][0],cur)
        lk=next((f[5:] for f in x["fx"].split() if f[:5]=="look:"),cur); cue=None
        if x["ov"] and x["ov"][:6]=="WORDS|":
            q=_nw(x["ov"][6:]); A=_nw(x["text"]); j=next((j for j in range(len(A)) if A[j:j+len(q)]==q),None)
            if j is None: raise SystemExit(f"beat {i}: WORDS must be spoken in the line: {x['ov']}")
            cue=[round(lead+float(sp[j+k][0]),2) for k in range(len(q))]+[round(lead+float(sp[j+len(q)-1][1]),2)]
        out.append(dict(look=lk,cue=cue,i=i,t=t/FPS,n=n,lead=lead,shots=sh,ov=x["ov"],ch=x["ch"],fx=x["fx"],text=x["text"])); t+=n
    for a,b in zip(out,out[1:]): a["nl"]=b["look"] if b["ch"] else None
    out[-1]["nl"]=None
    return out,t/FPS
