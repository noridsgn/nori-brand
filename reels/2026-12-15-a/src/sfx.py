# SFX bed timed to NORI's words. CC0 files from nori-brand/sfx. python3 sfx.py sfx.wav
import sys,json,glob,os,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
SR=48000;END=37.3;SFX=os.environ.get('SFX','/home/claude/nori-brand/sfx')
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
for i in(18,44,53,58,61,67):put(wh,T(i)-.3,.3)
k=np.array([0,.06,.12,.18,.25,.33,.42,.53,.67,.86,1.1])
for a in k:put(clk,a*1.15,.13,.1)                 # the list racing, then stopping on 37
put(hit,T(3)+.08,.4,1.2);put(pop,T(8)-.1,.2);put(tick,T(9)+.08,.4,.35);put(hit,T(9)+.1,.25,.8)
for i in(19,20):put(clk,T(i),.5,.2);put(hit,T(i),.22,.4)
for j in range(5):put(pop,T(20)+.5+j*.09,.2);put(clk,T(25)+.1+j*.1,.15,.1);put(pop,T(35)+j*.05,.17)
put(wh,T(33)-.1,.15)
for a in(T(37),T(40),T(41)+.26,T(42)):put(clk,a,.42,.2)
for a in(T(40)+.12,T(42)+.12,T(43)+.25,T(43)+.35,T(43)+.45):put(pop,a,.22)
put(pop,T(47)-.1,.35);put(pop,T(51)-.1,.2);put(clk,T(52)-.06,.45,.2);put(hit,T(52)+.12,.3,.9)
# drum clicks follow the eased rotation
a,b=T(53)-.1,T(57)+.12;e=lambda x:8*x**4 if x<.5 else 1-(-2*x+2)**4/2;last=-1
for x in np.linspace(0,1,2000):
    n=int(36*e(x))
    if n!=last and n%2==0:put(clk,a+x*(b-a),.15,.07)
    last=n
put(hit,T(57)+.05,.28,.8);put(ding,T(60),.28)
for j in range(3):put(wh,T(62)+j*.07-.15,.1)
put(wh,T(65)-.3,.22)
for j in range(5):put(clk,T(68)+j*.1,.2,.1)
put(pop,T(69),.32);put(pop,T(72)-.02,.3);put(clk,T(72)+.85,.45,.2);put(ding,T(72)+.9,.2)
out=out[:int(SR*END)];out*=.42/np.abs(out).max();wavfile.write(sys.argv[1],SR,(out*32767).astype(np.int16))
