# NORI's words (voice-clean.m4a ASR, ×1.08), starts snapped to the real onsets in voice.wav. Captions follow what he SAID.
# «لا لا، مو هذا… هذا هذا» is his own idea (20 Dec): «سهم» first reads as a stock, then the real arrow shows. «انت بس» at the end is cut (he agreed).
import json,numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('voice.wav');x=x.astype(np.float32)/32768
h=480;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9);on=e>-42;S=[];i=0
while i<n:
    if on[i]:
        j=i
        while j<n and on[j:j+12].any(): j+=1
        if j-i>4:S.append((i*h/sr,j*h/sr))
        i=j
    i+=1
A=[(w['s']/1.08,w['e']/1.08) for s in json.load(open('../voice-clean.m4a.words.json')) for w in s['words']]
TXT='أشهر سهم بالعالم… لا لا، مو هذا. هذا هذا. ما حد رسمه. بلوقو فيديكس، بين حرف الإي وحرف الإكس. فيه سهم أبيض. وناس وايد ما انتبهوا له. هذا اسمه الفراغ السلبي: المسافة بين الأشكال تصير شكل ثاني. بس السهم مو صدفة. فيه سبب خلاه يشتغل. والشكل المخفي له معنى. سهم لشركة توصيل، يعني حركة سريعة. وهني الفرق بين لوقو ذكي ولوقو متعب. الشكل المخفي يزيد اللوقو، ما يعقّده. علّق «فراغ» ويوصل لك بالخاص ملف فيه 8 لوقوات بالفراغ السلبي. وتمرين على اسم براندك.'.split()
assert len(TXT)==len(A)==83,(len(TXT),len(A))
W=[];last=0
for (s,e_),t in zip(A,TXT):
    m=(s+e_)/2;k=max(S,key=lambda g:min(e_,g[1])-max(s,g[0]));v=max(s,k[0]) if min(e_,k[1])-max(s,k[0])>0 else s
    v=max(v,last+.08);last=v;W.append((round(v,2),t))
json.dump(W,open('words.json','w'),ensure_ascii=False);open('wt.js','w').write('window.WT='+json.dumps(W,ensure_ascii=False)+';')
print(' '.join(f'{i}:{t}' for i,(t,_) in enumerate(W)))
