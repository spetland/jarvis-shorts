# sheet.sh scenes... -> one tile per shot middle
rm -f q_*.jpg; python3 - "$@" > q.txt <<'P'
import sys
from plan import plan
P,T=plan()
for a in sys.argv[1:]:
    b=P[int(a)]; o=0
    for s in b["shots"]: print(a.zfill(2),round((o+s["n"]*.5)/25,2)); o+=s["n"]
P
k=100; while read s t; do ffmpeg -nostdin -y -loglevel error -ss $t -i seg2/$s.mp4 -frames:v 1 -vf "scale=480:-2,drawtext=text=$s:x=6:y=6:fontsize=22:fontcolor=yellow:borderw=2" q_$k.jpg; k=$((k+1)); done < q.txt
n=$((k-100)); ffmpeg -nostdin -y -loglevel error -start_number 100 -i q_%d.jpg -vf tile=4x$(( (n+3)/4 )) -frames:v 1 $OUT
