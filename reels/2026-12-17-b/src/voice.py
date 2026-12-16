# NORI's voice: clean.wav -> tight.wav (long pauses cut, no words cut) -> voice.wav (-14 LUFS); prints raw->tight map
import json,subprocess,numpy as np
from scipy.io import wavfile
SR=48000
S=[[1.2,3.72],[5.78,6.33],[6.58,7.51],[9.06,10.2],[10.78,11.54],[11.93,12.97],[14.79,17.11],[17.97,18.46],[18.94,19.41]]
G=[.45,.28,.5,.3,.24,.45,.35,.2]   # silence kept after each phrase
sr,x=wavfile.read('clean.wav');x=x.astype(np.float32)/32768
out=[np.zeros(int(.15*SR))];t=.15;MAP=[]
for k,(a,b) in enumerate(S):
    a2=a-.06;b2=b+.08
    y=x[int(a2*SR):int(b2*SR)].copy();f=int(.015*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    MAP.append([a2,b2,t]);out.append(y);t+=len(y)/SR
    g=G[k] if k<len(G) else 1.3
    out.append(np.zeros(int(g*SR)));t+=g
wavfile.write('tight.wav',SR,(np.concatenate(out)*32767).clip(-32767,32767).astype(np.int16))
json.dump(MAP,open('map.json','w'));print('dur',round(t,2))
run=lambda a:subprocess.run(a,check=True,capture_output=True,text=True)
c='acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2'
r=run(['ffmpeg','-y','-hide_banner','-i','tight.wav','-af',c+',loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-']).stderr
m=json.loads(r[r.rindex('{'):r.rindex('}')+1])
run(['ffmpeg','-y','-v','error','-i','tight.wav','-af',c+f",loudnorm=I=-14:TP=-1.5:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000",'voice.wav'])
