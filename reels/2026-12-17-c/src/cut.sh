# best takes from NORI's 4-min screen recording -> base.mov (1080x1920) + voice.wav (-14 LUFS)
set -e; rm -f seg*.mov list.txt; i=0
for p in "15.15 18.35" "24.85 27.35" "48.35 49.4" "51.85 55.0" "236.45 241.8"; do set -- $p; d=$(python3 -c "print(round($2-$1,3))"); o=$(python3 -c "print(round($2-$1-.03,3))")
 ffmpeg -y -v error -ss $1 -i raw.mp4 -t $d -vf "scale=1208:1920:flags=lanczos,crop=1080:1920,unsharp=5:5:0.6,fps=30,format=yuv420p" -af "afade=t=in:d=0.02,afade=t=out:st=$o:d=0.03" -c:v libx264 -crf 14 -preset fast -c:a pcm_s16le -ar 48000 seg$i.mov
 echo "file seg$i.mov" >> list.txt; i=$((i+1)); done
ffmpeg -y -v error -f concat -i list.txt -c copy base.mov
ffmpeg -y -v error -i base.mov -vn -af "highpass=f=80,afftdn=nr=12:nf=-50,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=3,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000" voice.wav
