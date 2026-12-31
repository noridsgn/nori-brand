import cv2,numpy as np
from grade import go
go('39fc7efc',4,.25,(.86,.95,.95),0)
a=cv2.imread('img/4.jpg').astype(np.float32); H,W=a.shape[:2]; k=1620/1659
P=lambda l:(np.array(l)*k).astype(np.int32)
truck=P([(770,985),(960,978),(1140,985),(1165,1010),(1195,1090),(1210,1095),(1210,1115),(1350,1120),(1392,1200),(1395,1330),(1406,1340),(1404,1400),(1312,1405),(1310,1490),(1285,1515),(1215,1510),(1190,1410),(790,1410),(790,1505),(760,1518),(718,1512),(708,1400),(712,1330),(702,1210),(716,1125),(690,1110),(690,1085),(708,1085),(708,1110),(728,1095)])
man=P([(622,1010),(645,1000),(672,1012),(672,1060),(700,1090),(718,1130),(700,1165),(688,1170),(688,1440),(585,1442),(572,1420),(575,1240),(563,1220),(565,1090),(605,1050)])
gc=np.full((H,W),cv2.GC_BGD,np.uint8)
z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[truck],1); cv2.fillPoly(z,[man],1)
gc[cv2.dilate(z,np.ones((21,21)))>0]=cv2.GC_PR_BGD; gc[z>0]=cv2.GC_PR_FGD; gc[cv2.erode(z,np.ones((17,17)))>0]=cv2.GC_FGD
cv2.grabCut(a.astype(np.uint8),gc,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
s=cv2.GaussianBlur(((gc==1)|(gc==3)).astype(np.float32),(0,0),1.6)
y=np.mgrid[0:H,0:W][0].astype(np.float32); hz=1108*k; base=1500*k
dep=np.where(y>hz+2,(base-hz)/np.maximum(y-hz,2),200.)      # 1 = بُعد الوانيت
r=np.random.default_rng(9)
def cloud(sx,sy):
    n=cv2.resize(r.normal(0,1,(max(2,H//sy),max(2,W//sx))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return n
n=cloud(420,90)*.6+cloud(190,48)*.3+cloud(80,26)*.12; n/=n.std()
bg=1-np.exp(-.62*dep*np.clip(1+.22*n,.4,1.8))
low=np.exp(-((y-1400*k)/(150*k))**2)                          # ضباب نازل على الشارع
bg=np.clip(bg+low*.20*np.clip(1+.6*n,0,2),0,1)
fg=np.clip(.36+.20*np.clip((y-1180*k)/(330*k),0,1)**1.5*np.clip(1+.5*n,.3,1.8)+.05*n,.24,.72)
f=(bg*(1-s)+fg*s)[...,None]
t=np.clip(y/hz,0,1)[...,None]
col=np.array([146,156,148],np.float32)*(1-t)+np.array([198,208,204],np.float32)*t
sx,sy=560*k,960*k; x=np.mgrid[0:H,0:W][1]
g=np.exp(-(((x-sx)/420)**2+((y-sy)/330)**2))[...,None]; col=col+g*np.array([6,26,40],np.float32)
col=np.where((y>hz)[...,None],col*.0+(np.array([190,200,196],np.float32)+g*np.array([4,20,32],np.float32)),col)
col=cv2.GaussianBlur(col,(0,0),12)
o=a*(1-f)+col*f
# شمس ناعمة + هالة الليتات
d=np.sqrt((x-sx)**2+(y-sy)**2); o+=(np.clip((30-d)/10,0,1)*.55*(1-s))[...,None]*(np.array([225,243,252],np.float32)-o)
for lx in(732,1373):
    d=np.sqrt((x-lx*k)**2+(y-1240*k)**2); o+=(np.exp(-(d/75)**2)*.42)[...,None]*np.array([30,35,190],np.float32)
o+=r.normal(0,2.2,(H,W,1))
cv2.imwrite('img/4.jpg',o.clip(0,255).astype(np.uint8),[1,95])
