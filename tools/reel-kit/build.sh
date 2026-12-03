#!/bin/bash
# build.sh <reel> <out name>   (EXTRA env = extra seconds of tail)
set -e; cd /home/claude/work; R=$1; D=$(python3 -c "import json,os;print(json.load(open('$R/map.json'))['dur']+float(os.environ.get('EXTRA','0')))")
rm -rf /tmp/fr_$R; node kit/render.js $R/reel.html /tmp/fr_$R $D 30 ${SUB:-2} 2
python3 kit/nunc.py $R /tmp/fr_$R ${SUB:-2} /tmp/${R}_a.mp4 0 2 & python3 kit/nunc.py $R /tmp/fr_$R ${SUB:-2} /tmp/${R}_b.mp4 1 2; wait
printf "file /tmp/${R}_a.mp4\nfile /tmp/${R}_b.mp4\n" > /tmp/${R}_l.txt; ffmpeg -loglevel error -y -f concat -safe 0 -i /tmp/${R}_l.txt -c copy /tmp/${R}_v.mp4
python3 kit/mix.py $R; ffmpeg -loglevel error -y -i /tmp/${R}_v.mp4 -i $R/mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $R/$2
rm -rf /tmp/fr_$R; echo DONE $R $2
