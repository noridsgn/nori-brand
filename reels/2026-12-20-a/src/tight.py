# NORI (20 Dec): «الفيديو والكلام بطيء، خله أسرع شوي». The pauses between phrases (≈0.5 s each, 10 s in all) are cut to ≈0.2 s and the voice goes ×1.06 more (×1.145 of the clean take). No word is cut.
# voice-108.wav + words-108.json -> voice.wav + words.json + wt.js + dur.txt
import json,subprocess,numpy as np
from scipy.io import wavfile
SR,x=wavfile.read('voice-108.wav');x=x.astype(np.float32)/32768;TEMPO=1.06
h=480;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9);on=e>-42;S=[];i=0
while i<n:
    if on[i]:
        j=i
        while j<n and on[j:j+12].any(): j+=1
        if j-i>4:S.append([i*h/SR,j*h/SR])
        i=j
    i+=1
W=json.load(open('words-108.json'))
LONG={0:.26,1:.3,3:.3,10:.26,12:.26,15:.24,17:.3}        # a breath before/after the big moments (index = phrase)
out=[np.zeros(int(.1*SR),np.float32)];M=[];pos=.1
for k,(a,b) in enumerate(S):
    pre=min(.07,(a-S[k-1][1])/2) if k else .07;post=min(.1,(S[k+1][0]-b)/2) if k+1<len(S) else .15
    y=x[int((a-pre)*SR):int((b+post)*SR)].copy();f=int(.015*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    M.append((a-pre,b+post,pos));out.append(y);pos+=len(y)/SR
    if k+1<len(S):
        g=max(0,LONG.get(k,.2)-post-min(.07,(S[k+1][0]-b)/2));out.append(np.zeros(int(g*SR),np.float32));pos+=int(g*SR)/SR
out.append(np.zeros(int(1.6*SR),np.float32))
wavfile.write('tight.wav',SR,(np.concatenate(out)*32767).clip(-32767,32767).astype(np.int16))
subprocess.run(['ffmpeg','-y','-v','error','-i','tight.wav','-af',f'atempo={TEMPO},loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000','voice.wav'],check=True)
def mp(t):
    for a,b,p in M:
        if t<=b:return (p+max(0,t-a))/TEMPO
    return (M[-1][2]+t-M[-1][0])/TEMPO
N=[];last=-1
for t,w in W:
    v=max(mp(t),last+.07);last=v;N.append((round(v,2),w))
json.dump(N,open('words.json','w'),ensure_ascii=False);open('wt.js','w').write('window.WT='+json.dumps(N,ensure_ascii=False)+';')
end=round((pos+.15)/TEMPO+1.25,1);open('dur.txt','w').write(str(end));print(len(S),'phrases',[(k,round(a,1)) for k,(a,b) in enumerate(S)]);print('END',end,' '.join(f'{i}:{t}' for i,(t,_) in enumerate(N)))
