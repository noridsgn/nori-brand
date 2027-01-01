import cv2,numpy as np,asyncio
from scipy.ndimage import gaussian_filter as G, map_coordinates
from playwright.sync_api import sync_playwright
svg=open('/home/claude/nori-site/tools/vector/after.svg').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1500,'height':1120}); g.set_content('<body style="margin:0;background:#fff">'+svg); g.screenshot(path='ink.png'); b.close()
rng=np.random.default_rng(4)
ink=1-cv2.imread('ink.png',0).astype(np.float32)/255
H,W=1500,1500
m=np.zeros((H,W),np.float32); m[190:1310]=ink
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
n=lambda s,a:(lambda z:z/np.abs(z).max()*a)(G(rng.standard_normal((H,W)),s))
m=map_coordinates(m,[yy+n(9,2.6)+n(40,6),xx+n(9,2.6)+n(40,6)],order=1)
# marker texture
streak=G(rng.standard_normal((H,W)),(1.2,14));streak/=streak.std()
m=m*np.clip(.9+.05*streak,.72,1)
paper=np.ones((H,W,3),np.float32)*np.array([206,222,232],np.float32)/255 # BGR warm
fib=G(rng.standard_normal((H,W)),1.1);fib/=fib.std()
shade=1+.012*fib+n(60,.05)
# folds
def fold(a,b,c,s,w):
    d=(a*xx+b*yy-c)/np.hypot(a,b); return s*(np.exp(-(d/w)**2)*-.10+np.tanh(d/70)*.035*np.exp(-np.abs(d)/260)+np.exp(-((d-w*1.6)/w)**2)*.07)
shade+=fold(1,.03,770,1,5)+fold(.02,1,760,-1,5)+fold(1,.9,2500,.6,4)
img=paper*shade[...,None]
# coffee ring, faint
r=np.hypot(xx-1260,yy-1290);ang=np.arctan2(yy-1290,xx-1260)
ring=np.exp(-((r-170-6*np.sin(3*ang))/9)**2)*(.55+.45*np.sin(ang*1.3+1))*.28
img*=1-ring[...,None]*np.array([.75,.5,.3])
ic=np.array([38,32,34],np.float32)/255
img=img*(1-m[...,None])+ic*m[...,None]
# specks
for _ in range(34):
    x,y=rng.integers(40,W-40,2);cv2.circle(img,(int(x),int(y)),int(rng.integers(2,6)),(.16,.15,.15),-1,cv2.LINE_AA)
# table
tab=np.ones((H,W,3),np.float32)*np.array([44,62,92],np.float32)/255
gr=G(rng.standard_normal((H,W)),(1.5,70));gr/=gr.std();gr2=G(rng.standard_normal((H,W)),(14,300));gr2/=gr2.std()
tab*=(1+.10*gr+.16*gr2)[...,None]
src=np.float32([[0,0],[W,0],[W,H],[0,H]]);dst=np.float32([[95,60],[1440,120],[1405,1452],[40,1400]])
M=cv2.getPerspectiveTransform(src,dst)
w=cv2.warpPerspective(img,M,(W,H),flags=cv2.INTER_CUBIC);a=cv2.warpPerspective(np.ones((H,W),np.float32),M,(W,H))
sh=G(np.roll(a,(26,-18),(0,1)),22)
out=tab*(1-.62*sh[...,None])
out=out*(1-a[...,None])+w*a[...,None]
# light + phone shadow
L=1.12-.5*(xx/W*.45+yy/H*.55)
ps=1/(1+np.exp(-((xx*.8+yy*1.0)-2150)/95)); L*=1-.36*ps
out*=L[...,None]*np.array([.93,1,1.05])
out=G(out,(1.9,1.9,0))+rng.standard_normal(out.shape)*.014
o=(np.clip(out,0,1)*255).astype(np.uint8)
o=cv2.resize(o,(760,760),interpolation=cv2.INTER_AREA)
cv2.imwrite('photo.jpg',o,[1,44])
