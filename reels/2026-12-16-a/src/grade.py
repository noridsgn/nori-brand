# warm the flame (inner gradient + bloom) and grade the brand photo a little deeper
import cv2,numpy as np
def go(src,dst,cx,top,bot,half,glow,grade=None,wh=None):
    a=cv2.imread(src).astype(np.float32);H,W=a.shape[:2]
    if grade:
        a=a/255;a=np.clip(a,0,1)**1.12;a[...,0]*=1.06;a[...,2]*=.95;y=np.linspace(0,1,H)[:,None,None];a*=.86+.2*y**.8;a=np.clip(a,0,1)*255
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    box=(abs(xx-cx)<half)&(yy>top-4)&(yy<bot);lum=a.min(2);m=((lum>(150))&box).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),1.2)
    t=np.clip((yy-top)/(bot-top),0,1)
    c0,c1,c2=[np.array(c,np.float32) for c in((90,185,255),(190,240,255),(60,130,250))]
    f=np.where((t<.62)[...,None],c0+(c1-c0)*(t/.62)[...,None],c1+(c2-c1)*((t-.62)/.38)[...,None])
    core=np.exp(-(((xx-cx)/(half*.36))**2+((yy-(top+(bot-top)*.62))/((bot-top)*.30))**2))[...,None];f=f+(np.array([235,250,255],np.float32)-f)*core*.85
    a=a*(1-m[...,None])+f*m[...,None]
    s=cv2.resize(m,(W//4,H//4));g=sum(cv2.resize(cv2.GaussianBlur(s,(0,0),r),(W,H))*k for r,k in((6,.55),(22,.9),(60,1.5)))
    a=a+g[...,None]*np.array([40,120,235],np.float32)*glow
    cv2.imwrite(dst,np.clip(a,0,255).astype(np.uint8),[1,94])
go('f_candle.png','img/candle.jpg',540,505,680,42,.75)
go('f_brand.png','img/brand.jpg',540,812,967,40,.42,grade=1)
for k in('cup','perf','box'):cv2.imwrite(f'img/{k}.jpg',cv2.imread(f'f_{k}.png'),[1,93])
