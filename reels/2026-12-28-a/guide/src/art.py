import numpy as np,cv2
rng=np.random.default_rng(3)
# gradient: right half clean 8-bit steps exaggerated, left half same steps + 1.5% mono noise dithering
h,w=760,904
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); t=(xx*.35+yy)/(w*.35+h)
a=np.array([20,14,12],np.float32);b=np.array([76,184,230],np.float32)
T=t**1.35
f=a+(b-a)*T[...,None]*.85
N=13.
band=a+(b-a)*(np.floor(T*N)/N)[...,None]*.85
sm=f+rng.normal(0,4.2,(h,w,1))
o=np.where(xx[...,None]>w/2,band,sm); cv2.imwrite('grad.jpg',np.clip(o,0,255).astype(np.uint8),[1,95])
