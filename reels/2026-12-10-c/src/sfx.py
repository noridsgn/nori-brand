import numpy as np, wave
import json
K=json.load(open('tmap.json'))
def F(t):
    for (n0,o0),(n1,o1) in zip(K[:-1],K[1:]):
        if o0<=t<=o1: return n0+(t-o0)*(n1-n0)/max(1e-9,o1-o0)
    return K[-1][0]
sr=48000; D=49.35; N=int(sr*D); out=np.zeros(N); rng=np.random.default_rng(5)
def add(sig,t,g=1.0):
    t=F(t); i=int(t*sr); j=min(N,i+len(sig)); 
    if i<N: out[i:j]+=sig[:j-i]*g
def lpf(x,c):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); return np.fft.irfft(X/(1+(f/c)**4),len(x))
def whoosh(d,peak=.55):
    n=int(d*sr); x=rng.standard_normal(n); t=np.linspace(0,1,n)
    y=np.zeros(n); 
    for k,(a,b) in enumerate([(0,.25),(.25,.5),(.5,.75),(.75,1)]):
        pass
    y=lpf(x,2500)-lpf(x,300); e=np.sin(np.pi*np.clip(t/peak*.5,0,1))**2*np.exp(-np.clip(t-peak,0,1)*5)
    return y*e/(np.max(np.abs(y))+1e-9)
def pop(f=900,d=.05):
    n=int(.25*sr); t=np.arange(n)/sr; return np.sin(2*np.pi*f*t*(1+.6*np.exp(-t*60)))*np.exp(-t/d)
def click(): n=int(.02*sr); return rng.standard_normal(n)*np.exp(-np.arange(n)/sr/.003)
def ping(f=1800,dec=2.5):
    n=int(1.8*sr); t=np.arange(n)/sr; return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(dec+m*1.5))/m for m in [1,2.76,5.4])
def boom(f=48):
    n=int(2*sr); t=np.arange(n)/sr; s=np.sin(2*np.pi*(f+70*np.exp(-t*18))*t)*np.exp(-t*2.4); s+=rng.standard_normal(n)*np.exp(-t*30)*.3; return s
def riser(d,f0,f1):
    n=int(d*sr); t=np.arange(n)/sr; f=np.geomspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/sr
    return (np.sin(ph)+.5*np.sin(2*ph))*(t/d)**2
def drone(d,f=55):
    n=int(d*sr); t=np.arange(n)/sr; return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*np.minimum(1,t/1.5)*np.minimum(1,(d-t)/.3)
# S1
for i in range(28): add(click(),.46+1.1*(1-(1-i/28)**.5),.35)
for i in range(14): add(pop(180,.04),.46+i*.075+.3,.25)
add(whoosh(.6),2.6,.25)
for c in [4.95,9.75,16.7,39.0,53.6,58.3]:
    w_=whoosh(.7); i=int((F(c)-.38)*sr); out[i:i+len(w_)]+=w_*.32
add(boom(70),8.45,.55); 
for k in range(6): add(click(),8.47+k*.025,.3)
add(riser(2.1,200,900),10.5,.06); add(ping(2400,3),12.6,.2)
add(drone(1.6,45),13.6,.25)
for i in range(3): add(pop(600+i*90,.05),16.85+i*.12,.2)
add(ping(1500),17.5,.18)
for i in range(4): add(pop(800+i*100,.03),18.51+i*.05,.12)
add(pop(1100,.06),19.24,.2); add(ping(2000,4),21.8,.22)
add(whoosh(.5,.3),23.3,.15); add(pop(500,.06),24.0,.2); add(boom(120)[:int(.4*sr)],24.15,.35)
for k in range(30): add(click(),27.3+k*.063,.18*np.sin(np.pi*k/30))
add(boom(50),29.26,.8); add(ping(1200,1.5),29.3,.25); add(whoosh(1.2,.4),29.6,.35)
for i in range(4): add(whoosh(.35,.5),32.08+i*.12,.12)
add(whoosh(.4,.6),34.6,.15)
add(pop(1400,.05)+0,36.08,.25); add(pop(1000,.05),37.3,.25)
add(drone(4.0,55),39.7,.3); add(riser(3.8,120,600),39.8,.05)
add(boom(40),43.62,.9); add(ping(900,1.2),43.65,.2)
n=int(1.6*sr); tt=np.arange(n)/sr; sh=sum(np.sin(2*np.pi*f*tt) for f in [1320,1760,2640])*np.exp(-tt*2.5)/3; add(sh,45.96,.25)
for tm in [46.4,48.7,49.04,49.32]: add(pop(700,.05),tm,.25)
add(sh*.8,50.28,.25)
for i in range(5): add(ping(880*2**(i/5),4),54.12+i*.55,.1)
add(boom(65),56.78,.6); add(ping(1760,1.8),56.8,.25)
for k in range(17): add(click(),59.3+k*.06+rng.random()*.02,.25)
add(pop(400,.04),62.45,.35); add(click(),62.45,.4)
add(boom(55),65.88,.6); add(sh,65.9,.3)
ir=rng.standard_normal(int(.7*sr))*np.exp(-np.arange(int(.7*sr))/sr/.2)*.02
out=out+np.convolve(out,ir)[:N]; out/=np.max(np.abs(out))+1e-9; out*=.7
w=wave.open('sfx.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
