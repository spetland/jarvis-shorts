set -e
for i in $(seq -w 0 69); do echo "file 'seg2/$i.mp4'"; done > list2.txt
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i list2.txt -i good.m4a -map 0:v -map 1:a -c copy -movflags +faststart final2.mp4
