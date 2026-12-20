# put the rendered lens on the dimmed wall: contact shadow, gold light on the floor of the frame, clean edge
import sys,cv2,numpy as np
w=cv2.imread(sys.argv[1]).astype(np.float32)*.78;g=cv2.imread(sys.argv[2]);H,W=1920,1080;cx,cy,R=540,1020,300
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot(xx-cx,yy-cy)
bg=np.array([14,12,12],np.float32);dy=np.abs(yy-cy);m=np.exp(-(dy/410)**2.4)*(1-.55*np.clip(np.abs(xx-cx)/540,0,1)**2.2);w=w*m[...,None]+bg*(1-m[...,None])
w*=1-.62*np.exp(-np.clip(r-R,0,None)/34)[...,None]                                   # contact shadow hugging the glass
w*=1-.5*np.exp(-(((xx-cx-26)/330)**2+((yy-cy-R*.98)/70)**2))[...,None]
w+=np.array([60,160,225],np.float32)*(.55*np.exp(-(((xx-cx)/120)**2+((yy-cy-R-16)/9)**2))+.22*np.exp(-(((xx-cx)/190)**2+((yy-cy-R-22)/26)**2)))[...,None]
s=cv2.resize(g,(700,700),interpolation=cv2.INTER_AREA).astype(np.float32);L=np.zeros_like(w);L[cy-350:cy+350,cx-350:cx+350]=s
a=np.clip(R-.5-r,0,1)[...,None];cv2.imwrite(sys.argv[3],np.clip(w*(1-a)+L*a,0,255).astype(np.uint8))
