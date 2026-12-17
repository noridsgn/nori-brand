# SFX bed timed to NORI's words. CC0 files from nori-brand/sfx. python3 sfx.py sfx.wav
import sys,json,glob,os,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
SR=48000;END=36.2;SFX=os.environ.get('SFX','/home/claude/nori-brand/sfx')
W=json.load(open('words.json'));T=lambda i:W[i][0];out=np.zeros((int(SR*END)+SR*3,2))
def load(p):
    sr,x=wavfile.read(sorted(glob.glob(os.path.join(SFX,'*',p)))[0]);x=x.astype(float)
    if x.ndim==1:x=np.stack([x,x],1)
    x=x[:,:2];x/=np.abs(x).max() or 1
    return resample_poly(x,SR,sr,axis=0) if sr!=SR else x
def put(x,t,g,m=None):
    if m:x=x[:int(m*SR)].copy();f=min(len(x),int(.05*SR));x[-f:]*=np.linspace(1,0,f)[:,None]
    i=int(t*SR);n=min(len(x),len(out)-i)
    if n>0 and i>=0:out[i:i+n]+=x[:n]*g
wh=load('whoosh_soft.wav');pop=load('ihsan_pop_04_pop_sound.wav');hit=load('low_thud.wav');clk=load('ihsan_ui_click_05_click_tick.wav');tick=load('ihsan_tick_05_metal_tick_1.wav');ding=load('ding.wav')
for i in(7,15,24,46,51,60,70):put(wh,T(i)-.3,.28)
for k in range(8):put(clk,max(0,-.55+1.78*(k/8)**.82+.22),.16,.1)        # versions dropping on the stack
put(hit,T(3)+.04,.42,1.2);put(tick,T(3)+.05,.3,.35);put(pop,T(4)-.06,.3);put(ding,T(6)+.08,.16)
for i in(9,10):put(clk,T(i),.4,.2)
put(pop,T(10)-.05,.28);put(wh,T(12)-.02,.2)
put(pop,T(16)-.08,.32);put(tick,T(18)+.36,.32,.3);put(wh,T(19)-.05,.22);put(pop,T(20)-.08,.36);put(hit,T(20),.2,.6)
for i in(27,28,31,35):put(pop,T(i)-.06,.24)
put(hit,T(32)-.02,.36,.9);put(wh,T(39)-.12,.24);put(wh,T(41)-.1,.3);put(clk,T(41)+.15,.3,.2);put(clk,T(42)+.1,.3,.2);put(clk,T(44)+.1,.3,.2)
for k in range(6):put(pop,T(44)+.02+k*.06,.1)
put(pop,T(47)-.08,.2);put(hit,T(50)+.12,.46,1.2);put(tick,T(50)+.12,.34,.4);put(wh,T(50)+.16,.24)
for i in(52,53):put(wh,T(i)-.14,.2)
put(hit,T(54)+.05,.34,.8);put(wh,T(57)+.2,.14);put(ding,T(59)+.04,.28);put(pop,T(59),.24)
for j in range(3):put(wh,T(60)+j*.07-.1,.1)
put(wh,T(65)-.25,.2)
for j in range(5):put(clk,T(71)+j*.1,.2,.1)
put(pop,T(72)-.03,.3);put(pop,T(74)-.02,.3);put(clk,T(74)+.85,.42,.2);put(ding,T(74)+.9,.18)
out=out[:int(SR*END)];out*=.42/np.abs(out).max();wavfile.write(sys.argv[1],SR,(out*32767).astype(np.int16))
