import json,numpy as np,subprocess
from scipy.io import wavfile
SR=48000
G=[.38,.22,.42,.28,.45,.18,.3,.15,.42,.3,.3,.42,.22,.19,.42,.2,.3,.35,.32,.3,.45,.3,.28]
S=json.load(open('segs.json'));sr,x=wavfile.read('clean.wav');x=x.astype(np.float32)/32768
out=[np.zeros(int(.12*SR))]
for k,(a,b) in enumerate(S):
    g=G[k] if k<len(G) else 0
    pre=.09;post=.12
    # keep the natural breath-space around a phrase, never overlapping its neighbour
    if k: pre=min(pre,(a-S[k-1][1])/2)
    if k<len(G): post=min(post,(S[k+1][0]-b)/2)
    y=x[int((a-pre)*SR):int((b+post)*SR)].copy();f=int(.02*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    out.append(y)
    if k<len(G):
        nx=min(.09,(S[k+1][0]-b)/2);out.append(np.zeros(max(0,int((g-post-nx)*SR))))
out.append(np.zeros(int(1.5*SR)))
wavfile.write('tight.wav',SR,(np.concatenate(out)*32767).clip(-32767,32767).astype(np.int16))
run=lambda a:subprocess.run(a,check=True,capture_output=True,text=True)
c='atempo=1.06,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2'
r=run(['ffmpeg','-y','-hide_banner','-i','tight.wav','-af',c+',loudnorm=I=-14.5:TP=-1.5:LRA=7:print_format=json','-f','null','-']).stderr
m=json.loads(r[r.rindex('{'):r.rindex('}')+1])
run(['ffmpeg','-y','-v','error','-i','tight.wav','-af',c+f",loudnorm=I=-14.5:TP=-1.5:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000",'voice.wav'])
