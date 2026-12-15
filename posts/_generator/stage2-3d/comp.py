import numpy as np,cv2,os
def smoke(w,h,seed=3):
    """wispy incense smoke: advected filaments on pure black"""
    rng=np.random.default_rng(seed);S=np.zeros((h,w),np.float32);hh=h/900
    ph=rng.uniform(0,6.28,(4,6));fr=rng.uniform(.6,1.4,(4,6))
    def cx(t,k):  # t: 0 bottom .. 1 top
        a=0
        for i in range(6):a+=np.sin(t*(2.2+i*2.0)*fr[k,i]+ph[k,i])*(t**1.25)*[.16,.11,.07,.045,.03,.02][i]
        return a-a[0]
    t=np.linspace(0,1,2600)
    for k,(amp,n,br) in enumerate(((1.,260,.27),(1.15,220,.2),(.8,180,.16))):
        c=cx(t,k)
        for j in range(n):
            u=(j/(n-1)-.5)*2;sp=(.008+.15*t**1.5);tw=np.cos(t*(5+k*2)+ph[k,0]+u*1.1)*np.sin(t*3.1+k)*.8+.35
            x=(w/2+w*(amp*c+u*sp*tw)).astype(np.float32);y=(h-1-t*(h-1)).astype(np.float32)
            val=br*(1-abs(u)**2*.6)*(1-t)**.55*(.35+.65*np.clip(np.sin(t*9+ph[k,1]+u*2)*.5+.6,0,1))
            L=np.zeros_like(S)
            P=np.stack([x,y],1)
            for a in range(0,2590,10):
                cv2.line(S,tuple(int(q*16) for q in P[a]),tuple(int(q*16) for q in P[a+10]),float(S[min(h-1,max(0,int(P[a+5][1]))),min(w-1,max(0,int(P[a+5][0])))]*.0+val[a]*.16+.0),1,cv2.LINE_AA,4) if False else None
            xi=np.clip(x,1,w-3);yi=np.clip(y,1,h-3);x0=xi.astype(int);y0=yi.astype(int);fx=xi-x0;fy=yi-y0
            for dx,dy,ww in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):np.add.at(S,(y0+dy,x0+dx),ww*val*.22)
    out=cv2.GaussianBlur(S,(0,0),1.3*hh)*1.0+cv2.GaussianBlur(S,(0,0),5*hh)*1.5+cv2.GaussianBlur(S,(0,0),22*hh)*1.6
    out=1-np.exp(-out*1.25);e=np.minimum(1,np.minimum(np.arange(w),w-1-np.arange(w))/(w*.06));out*=e[None]
    f=np.minimum(1,np.arange(h)/(h*.12));out*=f[:,None]
    col=np.array([.93,.97,1.0]);return (np.clip(out[...,None]*col,0,1)*255).astype(np.uint8)
F=lambda a:a.astype(np.float32)/255
U=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
screen=lambda b,s:1-(1-b)*(1-s)
multiply=lambda b,s:b*s
overlay=lambda b,s:np.where(b<.5,2*b*s,1-2*(1-b)*(1-s))
def softlight(b,s):
    d=np.where(b<=.25,((16*b-12)*b+4)*b,np.sqrt(b));return np.where(s<=.5,b-(1-2*s)*b*(1-b),b+(2*s-1)*(d-b))
lum=lambda c:(.11*c[...,0]+.59*c[...,1]+.30*c[...,2])[...,None]
def setlum(c,l):
    c=c+(l-lum(c));L=lum(c);n=c.min(-1,keepdims=True);x=c.max(-1,keepdims=True)
    c=np.where(n<0,L+(c-L)*L/np.maximum(L-n,1e-6),c);return np.where(x>1,L+(c-L)*(1-L)/np.maximum(x-L,1e-6),c)
color=lambda b,s:setlum(np.broadcast_to(s,b.shape),lum(b))
def glass(img,x,y,w,h,r,depth=34,tint=.10,dark=0.0):
    """real liquid glass: rounded-rect lens that bends what is behind it, rim light, slight RGB split, shadow"""
    H,W=img.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);px,py=xx-(x+w/2),yy-(y+h/2)
    qx,qy=np.abs(px)-(w/2-r),np.abs(py)-(h/2-r);d=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
    ins=d<1;k=np.clip(1+d/depth,0,1);bend=(1-np.sqrt(np.clip(1-k**2.2,0,1)))
    gx=cv2.Sobel(d,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(d,cv2.CV_32F,0,1,ksize=3)/8
    sh=cv2.GaussianBlur((d<0).astype(np.float32),(0,0),26);sh=np.roll(sh,18,0);base=F(img)*(1-.5*sh[...,None]*(d>0)[...,None])
    soft=cv2.GaussianBlur(img,(0,0),2.2);ch=[]
    for i,m in enumerate((-1.06,-1.0,-.94)):
        ch.append(cv2.remap(soft[...,i],xx+gx*bend*depth*2.1*m*1.0,yy+gy*bend*depth*2.1*m,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
    g=F(np.dstack(ch));g=g*(1-dark)+tint*(1-g)
    nl=np.clip(-(gx*.55+gy*.83),0,1);nb=np.clip(gx*.55+gy*.83,0,1);e=np.exp(-((d+2.2)/1.7)**2);e2=np.exp(-((d+7)/7)**2)
    g=g+(e*(.30+.65*nl+.35*nb)+e2*(.10*nl+.05*nb))[...,None]*np.array([.86,.96,1.0])
    a=np.clip(.5-d,0,1)[...,None];return U(base*(1-a)+np.clip(g,0,1)*a)
def rd(p):return cv2.imread(p)[...,:3]
