import numpy as np,hashlib,json,os
from story import B
FPS=25
meta={}
for l in open("../meta.txt"):
    p=l.replace(",","").split()
    if len(p)>1:
        a,c=p[1].split("/"); meta[p[0]]=[float(a)/float(c)]
import glob
for f in glob.glob("../fr/*.txt"):
    q=open(f).read().split()
    if len(q)>=4 and q[0] in meta: meta[q[0]]+= [int(q[1]),int(q[2]),float(q[3])]
def vo(x):
    z=np.load(f"vo/{hashlib.md5(x['text'].encode()).hexdigest()[:10]}.npz"); return z["a"],int(z["sr"]),z["sp"]
def plan():
    t=0; out=[]
    for i,x in enumerate(B):
        a,sr,sp=vo(x); lead=0.35 if x["ch"] else 0.0
        if x["ch"]: lead=1.6
        n=round((lead+len(a)/sr+x["pause"])*FPS)
        W=[float(s.split(";")[1]) if ";" in s else 1 for s in x["shots"]]; c=np.round(np.cumsum([0]+W)/sum(W)*n).astype(int)
        cand=[lead+float(sp[j][0])-.12 for j,wd in enumerate(x["text"].split()) if j and x["text"].split()[j-1][-1] in ".,?!"]   # cut on the sentence, not through it
        for q in range(1,len(c)-1):
            near=[v for v in cand if abs(v-c[q]/FPS)<(1.3 if x["shots"][q][:2]=="G:" or x["shots"][q-1][:2]=="G:" else .95)]
            if near:
                v=round(min(near,key=lambda v:abs(v-c[q]/FPS))*FPS)
                if v-c[q-1]>=32 and c[q+1]-v>=32: c[q]=v
        sh=[]
        for s,a0,a1 in zip(x["shots"],c[:-1],c[1:]):
            s=s.split(";")[0]; fr=int(a1-a0)
            if s[:2]=="G:": sh.append(dict(g=s[2:],n=fr)); continue
            id_,r=s.split("@"); r=[float(v) for v in r.split(",")]; f,w,h,d=meta[id_][:4]
            need=fr/f; st=r[0]; warn=""
            if st+need>d-0.08:
                st=max(0,d-0.1-need); warn=f"shift {r[0]}->{st:.1f}"
                if need>d-0.1: warn="TOO LONG"
            z=(r[1:]+[1,.5,.5][len(r)-1:]) if len(r)<4 else r[1:]
            sh.append(dict(id=id_,ss=st,n=fr,f=f,w=w,h=h,z=z,warn=warn))
        out.append(dict(i=i,t=t/FPS,n=n,lead=lead,shots=sh,ov=x["ov"],ch=x["ch"],text=x["text"])); t+=n
    return out,t/FPS
if __name__=="__main__":
    P,T=plan(); print("total",T,int(T//60),round(T%60))
    use={}
    for b in P:
        for s in b["shots"]:
            if "g" in s: print(b["i"],"graphic",s["g"],s["n"]/25); continue
            if s["warn"]: print(b["i"],s["id"],s["warn"],round(s["n"]/25,1))
            if s["n"]>25*8.5: print("LONG",b["i"],s["id"],s["n"]/25)
            e=(round(s["ss"],1),round(s["ss"]+s["n"]/s["f"],1)); use.setdefault(s["id"],[]).append((e,b["i"]))
    for k,v in use.items():
        v.sort()
        for (a,i),(c,j) in zip(v,v[1:]):
            if c[0]<a[1]-0.3: print("overlap",k,a,i,c,j)
