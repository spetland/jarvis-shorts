import cv2,subprocess,numpy as np
from mt import *
s=sess(1); W=[]
for k,(t,(x,y,w,h)) in enumerate([(27.5,(2300,620,580,580)),(27.7,(2260,600,660,620)),(28.0,(2200,600,700,660)),(28.2,(2180,600,700,680)),(28.5,(2130,600,720,720))]):
    subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss",str(t),"-i","../raw/37399014.mp4","-frames:v","1","cc.png"]); c=cv2.imread("cc.png")[y:y+h,x:x+w]; m=matte(s,c)
    b=(m>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b); j=1+st[1:,4].argmax(); m=m*cv2.dilate((l==j).astype(np.uint8),np.ones((7,7)))
    X,Y,A,B=st[j][:4]; print(k,X,Y,A,B,c.shape); cv2.imwrite(f"n{k}.png",np.dstack([c,(m*255).astype(np.uint8)])[max(0,Y-4):Y+B+4,max(0,X-4):X+A+4])
    W.append(cv2.resize(np.vstack([c,(c*m[...,None]+np.array([200,60,200])*(1-m[...,None])).astype(np.uint8)]),(380,760)))
cv2.imwrite("t.jpg",np.hstack(W))
