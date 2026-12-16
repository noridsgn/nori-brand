# put the rendered lens on the dimmed wall: contact shadow, gold light on the floor of the frame, clean edge
import sys,cv2,numpy as np
w=cv2.imread(sys.argv[1]).astype(np.float32)*.74;g=cv2.imread(sys.argv[2]);H,W=1920,1080;cx,cy,R=540,1020,300
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot(xx-cx,yy-cy)
fy=np.ones(H,np.float32);fy[:900]=np.clip((np.arange(900)-690)/190,0,1)**1.4*.93+.07;fy[1290:]=np.clip((H-np.arange(1290,H)-450)/180,0,1)**1.3*.95+.05
bg=np.array([14,12,12],np.float32);w=w*fy[:,None,None]+bg*(1-fy[:,None,None])
w*=1-.62*np.exp(-np.clip(r-R,0,None)/34)[...,None]                                   # contact shadow hugging the glass
w*=1-.5*np.exp(-(((xx-cx-26)/330)**2+((yy-cy-R*.98)/70)**2))[...,None]
w+=np.array([60,160,225],np.float32)*(.55*np.exp(-(((xx-cx)/120)**2+((yy-cy-R-16)/9)**2))+.22*np.exp(-(((xx-cx)/190)**2+((yy-cy-R-22)/26)**2)))[...,None]
s=cv2.resize(g,(700,700),interpolation=cv2.INTER_AREA).astype(np.float32);L=np.zeros_like(w);L[cy-350:cy+350,cx-350:cx+350]=s
a=np.clip(R-.5-r,0,1)[...,None];cv2.imwrite(sys.argv[3],np.clip(w*(1-a)+L*a,0,255).astype(np.uint8))
