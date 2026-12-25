import numpy as np,cv2
def flame(img,tx,ty,u,h=2.3,w=.46,seed=2):
    """paint a match flame around the tip (tx,ty); u = pixels per unit"""
    H,W=img.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);y0=ty+.62*u;t=(y0-yy)/(h*u);T=np.clip(t,0,1)
    rng=np.random.default_rng(seed);n=np.zeros((H,W),np.float32)
    for s,a in((90,1),(40,.5),(18,.22)):n+=a*cv2.resize(rng.normal(0,1,(int(H/s)+3,int(W/s)+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    cx=tx+u*(.20*np.sin(T*2.9)*T+.05*np.sin(T*7+.6)*T)-u*.02+n*u*.012*T
    r=w*u*(np.sin(np.pi*np.clip(T,1e-4,1)**.62)**.85)*np.clip(1-T,0,1)**.28;r=np.maximum(r,1e-3)
    d=np.abs(xx-cx)/r;ins=(t>0)&(t<1);k=np.where(ins,np.clip(1-d**2,0,1),0)
    k=cv2.GaussianBlur(k.astype(np.float32),(0,0),u*.018)
    base=np.clip((T-.03)/.24,0,1)**1.2;top=1-.35*np.clip((T-.75)/.25,0,1)
    den=k**.75*base*top;core=np.clip(k**1.9*np.clip((T-.16)/.25,0,1)*(1-np.clip((T-.62)/.38,0,1)**1.4),0,1)
    out=np.zeros((H,W,3),np.float32)          # BGR
    for c,(a0,a1,a2) in enumerate(((8,62,190),(92,186,244),(255,255,255))):
        out[...,c]=a0*np.clip(den*1.35,0,1)*(1-core)+(a1*(1-core)+a2*core)*core**.8*1.0+a1*.35*den*(1-core)
    al=np.clip(den*1.25,0,1)[...,None]
    bl=k*np.clip(1-T/.22,0,1)*np.clip(T/.05,0,1);blue=np.dstack([bl*150,bl*62,bl*20])
    f=img.astype(np.float32);f=f*(1-al*.80)+np.clip(out,0,255)*al+blue*.55
    em=np.clip(out,0,255)*al
    for sg,a in((.10,.35),(.38,.42),(1.15,.75)):f=255-(255-np.clip(f,0,255))*(1-np.clip(cv2.GaussianBlur(em,(0,0),u*sg)*a/255,0,1)*(1-al*.7))
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    import sys;cv2.imwrite(sys.argv[2],flame(cv2.imread(sys.argv[1]),*map(float,sys.argv[3:6])))
