# SFX bed timed to NORI's words. CC0 files from nori-brand/sfx. python3 sfx.py sfx.wav
import sys,json,glob,os,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
SR=48000;END=41.4;SFX=os.environ.get('SFX','/home/claude/nori-brand/sfx')
W=json.load(open('words.json'));T=lambda i:W[i][0];out=np.zeros((int(SR*END)+SR*3,2))
def load(p):
    sr,x=wavfile.read(sorted(glob.glob(os.path.join(SFX,'*',p)))[0]);x=x.astype(float)
    if x.ndim==1:x=np.stack([x,x],1)
    x=x[:,:2];x/=np.abs(x).max() or 1
    return resample_poly(x,SR,sr,axis=0) if sr!=SR else x
def put(x,t,g,m=None):
    if m:x=x[:int(m*SR)].copy();f=min(len(x),int(.05*SR));x[-f:]*=np.linspace(1,0,f)[:,None]
    i=int(max(0,t)*SR);n=min(len(x),len(out)-i)
    if n>0:out[i:i+n]+=x[:n]*g
wh=load('whoosh_soft.wav');pop=load('ihsan_pop_04_pop_sound.wav');hit=load('low_thud.wav');clk=load('ihsan_ui_click_05_click_tick.wav');tick=load('ihsan_tick_05_metal_tick_1.wav');ding=load('ding.wav')
for k in range(9):put(clk,.05+k*(T(2)+.3)/9,.13,.1)                    # candles growing
put(pop,T(1)-.12,.3);put(tick,T(3)-.02,.34,.3);put(tick,T(4),.3,.3);put(hit,T(5)-.02,.44,1.0);put(pop,T(5)-.04,.26);put(wh,T(6)+.1,.3)
put(wh,T(7)-.3,.3);put(hit,T(7)+.1,.3,.8);put(ding,T(8),.26);put(wh,T(9)+.1,.14)
put(pop,T(13)-.08,.3);put(clk,T(16)-.05,.4,.2);put(clk,T(18)-.05,.4,.2)
put(wh,T(20)-.15,.22);put(ding,T(21)-.05,.2)
for i in range(3):put(pop,T(24)+i*.14,.2)
put(wh,T(27)-.2,.22);put(pop,T(29)-.05,.26)
put(wh,T(31)-.05,.2);put(wh,T(34)-.12,.24);put(hit,T(34)+.13,.46,1.0);put(tick,T(34)+.13,.3,.3);put(ding,T(35),.24)
put(wh,T(38)-.3,.2);put(pop,T(42)-.08,.3)
put(wh,T(45)-.1,.26);put(hit,T(48)-.05,.24,.7);put(pop,T(50)-.1,.32)
put(wh,T(53)-.06,.44);put(wh,T(54)+.05,.3);put(hit,T(54)+.5,.3,.8)
put(wh,T(55)-.3,.3);put(pop,T(59)-.08,.28);put(tick,T(61),.34,.3);put(hit,T(61),.26,.7)
put(wh,T(64)-.15,.22);put(wh,T(66)+.05,.24);put(ding,T(67),.28);put(pop,T(67)-.02,.24)
put(wh,T(68)-.3,.26)
for j in range(4):put(clk,T(69)-.05+j*.12,.22,.1)
put(pop,T(70)-.05,.3);put(pop,T(79)+.05,.3);put(clk,T(81)+.22,.42,.2);put(ding,T(81)+.27,.18)
out=out[:int(SR*END)];out*=.42/np.abs(out).max();wavfile.write(sys.argv[1],SR,(out*32767).astype(np.int16))
