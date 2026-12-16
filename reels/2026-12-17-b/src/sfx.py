# SFX bed (CC0 files from nori-brand/sfx), timed to the tight voice. python3 sfx.py sfx.wav
import sys,glob,os,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
SR=48000;END=15.7;SFX='/home/claude/nori-brand/sfx';out=np.zeros((int(SR*END)+SR*3,2))
def load(p):
    sr,x=wavfile.read(sorted(glob.glob(os.path.join(SFX,'*',p)))[0]);x=x.astype(float)
    if x.ndim==1:x=np.stack([x,x],1)
    x=x[:,:2];x/=np.abs(x).max() or 1
    return resample_poly(x,SR,sr,axis=0) if sr!=SR else x
def put(x,t,g,m=None):
    if m:x=x[:int(m*SR)].copy();f=min(len(x),int(.03*SR));x[-f:]*=np.linspace(1,0,f)[:,None]
    i=int(t*SR);n=min(len(x),len(out)-i)
    if n>0 and i>=0:out[i:i+n]+=x[:n]*g
wh=load('whoosh_soft.wav');pop=load('ihsan_pop_04_pop_sound.wav');hit=load('low_thud.wav');clk=load('ihsan_ui_click_05_click_tick.wav');tick=load('ihsan_tick_05_metal_tick_1.wav');ding=load('ding.wav');sw=load('swipe_03.wav')
# pen anchors (11 points along 0.2–2.35 s)
for k in range(11):put(clk,.2+2.15*(k+.5)/11,.22,.09)
# the timer racing to 15:00
for k in range(26):put(tick,.25+k*.105,.07+.004*k,.05)
put(hit,2.55,.38,.9);put(wh,3.2,.24)
for k in range(7):put(tick,3.75+k*.15,.16,.06)
put(sw,4.27,.28);put(ding,4.95,.24);put(pop,4.75,.28)
put(wh,5.55,.2)
for a in(5.86,6.4,6.7):put(clk,a,.5,.15);put(pop,a+.02,.14)
put(wh,7.25,.22);put(sw,8.52,.3);put(pop,8.95,.18)
put(wh,9.95,.22)
for k in range(6):put(clk,10.6+k*.075,.26,.07)
put(pop,11.05,.3);put(pop,11.45,.24);put(pop,13.0,.28);put(clk,13.88,.5,.15);put(ding,13.95,.22)
out=out[:int(SR*END)];out*=.42/np.abs(out).max();wavfile.write(sys.argv[1],SR,(out*32767).astype(np.int16))
