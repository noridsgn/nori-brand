import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;N=int(40.6*sr);fx=np.zeros((N,2));mu=np.zeros((N,2));rng=np.random.default_rng(1)
import json
_m=np.array(json.load(open('../vo/map.json')));MP=lambda t:float(np.interp(t,_m[:,1]+np.arange(len(_m))*1e-9,_m[:,0]))
T=lambda d:np.arange(int(d*sr))/sr
def flt(x,f,k):return sosfilt(butter(2,f,k,fs=sr,output='sos'),x)
def add(b,t,x,g=1,p=0):
    if b is mu:t+=.55
    else:t=MP(t+1.9 if t>=6.44 else t)
    if t<0:return
    i=int(t*sr);x=x[:N-i]
    if len(x)<=0:return
    n=min(64,len(x));x=x.copy();x[:n]*=np.linspace(0,1,n);b[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4);b[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)
def pop(f=520,d=.11):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/sr)*np.exp(-t*34)
def tick(f=2600):t=T(.04);return (np.sin(2*np.pi*f*t)*.6+rng.standard_normal(len(t))*.3)*np.exp(-t*160)
def whoosh(d=.5,a=400,b=3500):
    t=T(d);n=rng.standard_normal(len(t));o=np.zeros(len(t));
    for k in range(8):
        s=slice(k*len(t)//8,(k+1)*len(t)//8);pass
    lo=flt(n,[a,a*2.2],'band');hi=flt(n,[b*.6,b],'band');k=t/d;return (lo*(1-k)+hi*k)*np.sin(np.pi*k)**1.6
def thud(f=70,d=.45):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+2.2*np.exp(-t*30)))/sr)*np.exp(-t*9)+flt(rng.standard_normal(len(t)),500,'low')*np.exp(-t*30)*.6
def bell(f,d=1.1):t=T(d);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for a,r,k in((1,1,4),(.45,2.01,6),(.2,3.9,10)))
def boing():t=T(.5);return np.sin(2*np.pi*np.cumsum(230+150*np.sin(2*np.pi*11*t)*np.exp(-t*6)+120*t)/sr)*np.exp(-t*7)
def clink():t=T(.5);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((2790,11),(4210,15),(6130,22)))*.4
add(fx,0.02,pop(480),.5,.3)
for t in(1.1,4.75,27.1,28.35):add(fx,t,pop(560),.55,.3)
for t in(4.25,5.85,30.3):add(fx,t,pop(760),.5,-.3)
for s,e in((29.3,30.25),):
    for t in np.arange(s,e,.16):add(fx,t,tick(1700),.12,-.3)
add(fx,1.95,whoosh(.6),.55);add(fx,2.55,thud(90,.3),.5);add(fx,3.72,whoosh(.5,500,2500),.4)
add(fx,6.45,whoosh(.65),.5);add(fx,7.12,thud(120,.25),.45);add(fx,7.3,tick(3000),.3);add(fx,7.55,whoosh(.5),.35)
# site address (real time = t+1.9)
add2=lambda t,x,g,p=0:add(fx,t,x,g,p) if t<6.44 else add(fx,t-1.9+0,x,g,p) if t-1.9>=6.44 else raw(t,x,g,p)
def raw(t,x,g,p):
    i=int(MP(t)*sr);fx[i:i+len(x),0]+=x*g;fx[i:i+len(x),1]+=x*g
raw(6.45,whoosh(.6),.4,0);raw(6.7,pop(700),.4,0)
for k in range(18):raw(6.9+k*.044,tick(1900+(k%3)*150),.25,0)
raw(7.42,pop(880),.45,0);raw(7.5,bell(1174.7,.7),.12,0)
# trace
for s,e in((8,9.2),(9.3,10.5),(10.6,11.9)):add(fx,s,whoosh(e-s,900,5200),.22)
for i in range(90):
    k=i/90;t=8.6+3.3*(1-(1-k)**.5)*.97;add(fx,t,tick(2200+k*1800),.10,rng.uniform(-.6,.6))
t=T(1.7);r=flt(rng.standard_normal(len(t)),[500,7000],'band')*(t/1.7)**3;add(fx,10.6,r,.22)
add(fx,12.32,thud(58,.7),.8);add(fx,12.36,bell(1174.7),.25);add(fx,12.36,bell(1760),.16)
for a in(12.75,16.7,19.55,21.05,22.9,24.1,25.1):add(fx,a,pop(880,.09),.45,.3);add(fx,a+.07,pop(1170,.1),.35,.3)
add(fx,13.0,whoosh(.75),.5);add(fx,13.5,bell(1567,.8),.13);add(fx,15.35,whoosh(.6,700,6000),.4);add(fx,16.15,whoosh(.55),.35)
for i,a in enumerate((17.35,17.95,18.5,19.05)):add(fx,a,tick(2400),.5);add(fx,a+.02,bell([587.3,698.5,880,1174.7][i],.6),.2)
t=T(.8);add(fx,20.05,np.sin(2*np.pi*np.cumsum(900-760*(t/.8))/sr)*(1-t/.8)*.5,.35);
for i,a in enumerate((20.88,21.0,21.09)):add(fx,a,clink(),.4-.1*i,.2)
add(fx,21.45,whoosh(.3,500,4000),.4);add(fx,21.74,clink(),.5);add(fx,21.74,boing(),.3)
add(fx,22.8,whoosh(.35),.3)
add(fx,23.35,boing(),.25);add(fx,24.45,boing(),.35);add(fx,24.5,thud(80,.35),.45);add(fx,25.4,thud(44,1.0),1.1);add(fx,25.42,flt(rng.standard_normal(sr//2),900,'low')*np.exp(-T(.5)*9),.5);add(fx,25.8,pop(430),.45)
add(fx,26.6,whoosh(.4),.3);add(fx,30.85,whoosh(.5),.4)
for i,f in enumerate((587.3,880,1174.7)):add(fx,31.3+i*.09,bell(f,2),.2,-.3+i*.3)
for i in range(6):add(fx,32.37+i*.108,tick(1900+i*40),.35)
add(fx,33.25,pop(900),.45);add(fx,33.3,bell(1567,.9),.16)
# music 117.07bpm, bar 2.05
bar=2.05;st=bar/16
def doum():t=T(.35);return np.sin(2*np.pi*np.cumsum(62*(1+1.3*np.exp(-t*38)))/sr)*np.exp(-t*11)
def tak():t=T(.12);return flt(rng.standard_normal(len(t)),[1400,5200],'band')*np.exp(-t*48)+np.sin(2*np.pi*430*t)*np.exp(-t*60)*.4
def hat():t=T(.05);return flt(rng.standard_normal(len(t)),8000,'high')*np.exp(-t*95)
def bass(f,d=.3):t=T(d);s=sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-t*(5+3*k)) for k in range(1,7));return s*np.exp(-t*3)
def pl(f):t=T(.6);return sum(np.sin(2*np.pi*f*k*t+.3*k)/k**1.3*np.exp(-t*(4+4*k)) for k in range(1,6))
D=73.42;roots=[D,D,D*2**(-2/12),D*2**(3/12)]
ar=[0,7,12,15,12,7,10,12]
for b in range(-1,20):
    for q in range(16):
        t=b*bar+q*st;T_=t+.55
        if T_<0 or T_>39.6 or 33.9<=T_<36.1:continue
        full=12.8<=T_<31.7;outro=T_>=36.1
        if full or outro:
            if q in(0,6,10):add(mu,t,doum(),.75)
            if q in(4,12,15):add(mu,t,tak(),.42,.15)
            if q==7:add(mu,t,tak(),.18,-.2)
            if q%2==0:add(mu,t,hat(),.13 if q%4 else .07,.3)
        elif T_<12.8:
            if q in(0,10):add(mu,t,doum(),.45)
            if T_>6.9 and q in(4,12):add(mu,t,tak(),.2)
            if T_>6.9 and q%2==0:add(mu,t,hat(),.06,.3)
        elif q==0:add(mu,t,doum(),.45)
        R=roots[b%4]
        if q in((0,3,6,10,13) if full or outro else (0,6,10)):add(mu,t,bass(R),.30 if full else .22)
        if q%2==0 and (full or outro or T_>9):add(mu,t,pl(R*4*2**(ar[q//2]/12)),.10 if full else .07,np.sin(q)*.5)
# end tail
add(mu,34.0,bell(293.7,1),.05)
raw2=int(13.35*sr);x=pop(430);fx[raw2:raw2+len(x)]+=x[:,None]*.45
env=np.ones(N);f=int(.5*sr);env[-f:]=np.linspace(1,0,f)
v=wavfile.read('../vo/vo.wav')[1].astype(float)/32768;v=np.pad(v,(0,max(0,N-len(v))))[:N]
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same'));g=np.clip(e/.05,0,1)
from scipy.ndimage import maximum_filter1d,uniform_filter1d
g=uniform_filter1d(maximum_filter1d(g,int(.25*sr)),int(.12*sr))
bed=mu*(.15*(1-.45*g))[:,None]+fx*(.5*(1-.45*g))[:,None]
def w(n,y):wavfile.write(n,sr,(np.clip(y,-1,1)*32767).astype(np.int16))
w('bed.wav',bed*env[:,None]);w('mix.wav',(bed+v[:,None]*1.0)*env[:,None]*.6)
L_=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9);k=g>.8
print('voice',L_(v[k]),'mu',L_(mu[k]*.0825),'fx',L_(fx[k]*.275))
