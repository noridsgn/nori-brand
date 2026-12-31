import cv2,numpy as np,sys
U='/mnt/user-data/uploads/'
def go(src,n,con=0,tint=None,vig=0):
    a=cv2.imread(U+src+'-image.jpg').astype(np.float32)/255
    h,w=a.shape[:2]; s=max(1620/w,2160/h); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    h,w=a.shape[:2]; a=a[(h-2160)//2:(h-2160)//2+2160,(w-1620)//2:(w-1620)//2+1620].clip(0,1)
    if con: a=a*(1-con)+(a*a*(3-2*a))*con
    if tint: a=a*np.array(tint[::-1],np.float32)
    if vig:
        y,x=np.mgrid[-1:1:2160j,-1:1:1620j]; a*=(1-vig*np.clip((x*x*.7+y*y*.8),0,1.4))[...,None]
    cv2.imwrite(f'img/{n}.jpg',(a.clip(0,1)*255).astype(np.uint8),[1,95])
if __name__=="__main__": go('8ad3e66a',1)
if __name__=="__main__": go('1fc1e5ad',2,.55,(1.0,.90,.76),.28)
if __name__=="__main__": go('5c33a64f',3,.6,(.80,.93,1.0),.34)
if __name__=="__main__":
    # مطر أكثف: خيوط ناعمة بطبقتين
    a=cv2.imread('img/3.jpg').astype(np.float32);r=np.random.default_rng(4);H,W=a.shape[:2]
    for n,L,s,o in((5200,46,.8,.17),(700,120,1.7,.13)):
        m=np.zeros((H,W),np.float32)
        for x,y,l,b in zip(r.integers(0,W,n),r.integers(-50,H,n),r.uniform(.5,1.3,n),r.uniform(.3,1,n)):
            d=int(L*l); cv2.line(m,(int(x),int(y)),(int(x-d*.16),int(y+d)),float(b),2 if s>1 else 1,cv2.LINE_AA)
        m=cv2.GaussianBlur(m,(0,0),s); m=np.clip(m*o*1.5,0,.5)[...,None]; a=a*(1-m)+np.array([232,222,212],np.float32)*m
    cv2.imwrite('img/3.jpg',a.clip(0,255).astype(np.uint8),[1,95])
    