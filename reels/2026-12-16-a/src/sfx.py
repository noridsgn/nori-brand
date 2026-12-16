# SFX bed timed to NORI's words. CC0 files from nori-brand/sfx. python3 sfx.py sfx.wav
import sys,json,glob,os,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
SR=48000;END=38.6;SFX=os.environ.get('SFX','/home/claude/nori-brand/sfx')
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
for i in(6,9,14,25,36,41,46,50,56,62,68,71):put(wh,T(i)-.3,.26)
put(pop,T(3),.14);put(ding,T(5),.22);put(pop,T(5)-.04,.3)
for k in range(8):put(pop,T(9)+.15+k*.07,.16);put(clk,T(9)+.2+k*.07,.16,.1)
put(pop,T(15)-.04,.3);put(ding,T(15),.14);put(wh,T(17)-.1,.14);put(hit,T(18),.42,1.0);put(pop,T(18)-.04,.22)
put(wh,T(22)-.2,.16);put(tick,T(24)-.04,.4,.35);put(hit,T(24)+.25,.4,1.1)
def keys(a,b,n):
    for k in range(n):put(clk,a+(b-a)*k/n+.012*(k%3),.2+.05*(k%2),.09)
keys(T(27)-.1,T(30)+.05,16);put(tick,T(30)+.15,.35,.3)
put(pop,T(33)-.06,.26);put(wh,T(34),.16);put(wh,T(35)-.05,.16)
keys(T(36)+.05,T(38)+.05,14);put(tick,T(38)+.08,.35,.3)
for k in range(12):put(clk,T(38)+.15+k*.085,.1+.01*k,.07)
put(pop,T(39)-.02,.22);put(pop,T(49)-.1,.26);put(pop,T(52)-.1,.26)
keys(T(58)-.12,T(58)+.25,6);put(hit,T(60),.3,.8);put(pop,T(60)-.04,.28)
for k in range(4):put(clk,T(61)+.05+k*.09,.3,.12)
put(tick,T(61)+.5,.35,.3);put(wh,T(65),.2);put(hit,T(67)+.1,.5,1.2);put(ding,T(67)+.12,.3)
for k in range(3):put(wh,T(68)+k*.07,.1)
put(wh,T(69)-.1,.16);keys(T(72)-.05,T(72)+.4,5);put(pop,T(73),.32);put(pop,T(75)-.02,.3);put(clk,T(75)+.85,.45,.2);put(ding,T(75)+.9,.2)
out=out[:int(SR*END)];out*=.42/np.abs(out).max();wavfile.write(sys.argv[1],SR,(out*32767).astype(np.int16))
