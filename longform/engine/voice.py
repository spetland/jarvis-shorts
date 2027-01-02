"""FILM=slug python3 voice.py K N   (part K of N; run parts in parallel)"""
import sys; from core import *; sys.path.insert(0,ROOT); import engine_v2 as e
k,n=int(sys.argv[1]),int(sys.argv[2])
for i,x in enumerate(B):
    if i%n!=k or os.path.exists(vkey(x)): continue
    a,sr,sp=e.speak(x["text"],FILM.VOICE,FILM.SPEED); np.savez(vkey(x),a=a,sr=sr,sp=np.array(sp))
print("voice part done",k)
