import sys,os,json,numpy as np
sys.path.insert(0,"/home/user/jarvis-shorts")
import engine_v2 as e
from story import B
k,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs("vo",exist_ok=True)
import hashlib
for i,x in enumerate(B):
    if i%n!=k: continue
    h=hashlib.md5(x["text"].encode()).hexdigest()[:10]; p=f"vo/{h}.npz"
    if os.path.exists(p): continue
    a,sr,sp=e.speak(x["text"],"bm_george",0.97)
    np.savez(p,a=a,sr=sr,sp=np.array(sp))
print("done",k)
