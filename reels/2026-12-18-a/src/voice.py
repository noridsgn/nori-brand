import subprocess,numpy as np,json
from scipy.io import wavfile
SR=48000
subprocess.run(['ffmpeg','-y','-v','error','-i','voice-raw.m4a','-ac','1','-ar',str(SR),'-af',
 'adeclip,highpass=f=80,afftdn=nr=10:nf=-60,equalizer=f=260:t=q:w=1:g=-2.5,equalizer=f=3400:t=q:w=1:g=2.5,treble=g=2:f=9000,deesser=i=0.3','clean.wav'],check=True)
sr,x=wavfile.read('clean.wav');x=x.astype(np.float32)/32768
h=480;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
on=e>-46;segs=[];i=0
while i<n:
    if on[i]:
        j=i
        while j<n and on[j:j+16].any(): j+=1
        if j-i>6: segs.append([i*h/SR,j*h/SR])
        i=j
    i+=1
W=[dict(w=x["w"],s=x["s"],e=x["e"]) for x in json.load(open("words-raw.json"))]
LONG={0:.42}
json.dump(segs,open('segs.json','w'))
for k,(a,b) in enumerate(segs):
    print(k,round(a,2),round(b,2),'gap',round(segs[k+1][0]-b,2) if k+1<len(segs) else '',' '.join(w['w'].strip() for w in W if a-.15<=(w['s']+w['e'])/2<=b+.15))
print('speech',sum(b-a for a,b in segs))
