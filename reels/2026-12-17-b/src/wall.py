# cover picture: the clean cut, its hair edge under the lens, dark brand ground with a gold glow
import cv2,numpy as np
H,W=1920,1080;g=cv2.imread('img/grain.jpg').astype(np.float32)
s=cv2.imread('img/subject.png',-1);k=.6;s=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32)
s[...,:3]=255*(s[...,:3]/255)**.8*1.08
hx,hy=1000*k,910*k;ox,oy=int(215-hx),int(1060-hy)
yy,xx=np.mgrid[0:H,0:W];glow=np.exp(-(((xx-560)/520)**2+((yy-1000)/560)**2))[...,None]
g+=np.array([40,120,170])*glow*.6
L=np.zeros((H,W,4),np.float32);y0,x0=max(0,oy),max(0,ox);y1,x1=min(H,oy+s.shape[0]),min(W,ox+s.shape[1])
L[y0:y1,x0:x1]=s[y0-oy:y1-oy,x0-ox:x1-ox];a=L[...,3:]/255
out=np.clip(L[...,:3]*a+g*(1-a),0,255)
r=np.clip((np.arange(H)-1330)/260,0,1)**1.2;out=out*(1-.62*r)[:,None,None]+np.array([14,12,12])*(.62*r)[:,None,None]
cv2.imwrite('wall.png',out.astype(np.uint8)) if 1 else cv2.imwrite('wall.png',np.clip(L[...,:3]*a+g*(1-a),0,255).astype(np.uint8))
