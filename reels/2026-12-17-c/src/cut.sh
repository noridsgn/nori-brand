# best takes from NORI's screen recording -> base.mov (1080x1920) + voice.wav (-14 LUFS)
# soft joins: 0.3 s dissolve on picture + 0.3 s crossfade on sound (every clip has room before/after its words)
set -e; rm -f seg*.mov; i=0
for p in "15.15 18.35" "24.6 27.6" "48.1 49.65" "51.6 55.0" "236.2 241.8"; do set -- $p; d=$(python3 -c "print(round($2-$1,3))")
 ffmpeg -y -v error -ss $1 -i raw.mp4 -t $d -vf "scale=1208:1920:flags=lanczos,crop=1080:1920,unsharp=5:5:0.6,fps=30,format=yuv420p,settb=1/30" -c:v libx264 -crf 14 -preset fast -c:a pcm_s16le -ar 48000 seg$i.mov; i=$((i+1)); done
X=0.3
ffmpeg -y -v error -i seg0.mov -i seg1.mov -i seg2.mov -i seg3.mov -i seg4.mov -filter_complex "\
[0:v][1:v]xfade=transition=fade:duration=$X:offset=2.9[v1];[v1][2:v]xfade=transition=fade:duration=$X:offset=5.6[v2];[v2][3:v]xfade=transition=fade:duration=$X:offset=6.85[v3];[v3][4:v]xfade=transition=fade:duration=$X:offset=9.95,format=yuv420p[v];\
[0:a][1:a]acrossfade=d=$X[a1];[a1][2:a]acrossfade=d=$X[a2];[a2][3:a]acrossfade=d=$X[a3];[a3][4:a]acrossfade=d=$X[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 14 -preset fast -c:a pcm_s16le base.mov
ffmpeg -y -v error -i base.mov -vn -af "highpass=f=80,afftdn=nr=12:nf=-50,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=3,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000" voice.wav
