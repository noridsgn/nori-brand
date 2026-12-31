import cv2,numpy as np
a=cv2.imread('/mnt/user-data/uploads/be12292b-image.jpg'); a=cv2.resize(a,(1620,2160),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
k=1620/864
p=(np.array([(318,518),(350,520),(354,555),(366,575),(373,592),(367,606),(361,625),(361,752),(296,752),(296,650),(290,640),(292,570),(312,545)])*k).astype(np.int32)
m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[p],255); m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),3)
a0=a.copy()
s=cv2.GaussianBlur(a,(0,0),2.2); b,g,r=s[...,0],s[...,1],s[...,2]
ex=np.clip((r-g-6)/22,0,1)*np.clip((12-(g-b))/10,0,1)*m
ex=cv2.GaussianBlur(cv2.dilate(ex,np.ones((5,5))),(0,0),4)*m
# نور القماش من الأخضر، وتفاصيل الطيات من الصورة
G=cv2.GaussianBlur(a[...,1],(0,0),1.6); L=G*1.0+np.clip(r-g,0,140)*.14+5
n=np.dstack([L*1.12,L*.985,L*1.03])
o=a*(1-ex[...,None])+n*ex[...,None]
rng=np.random.default_rng(3); o+=(cv2.GaussianBlur(rng.normal(0,6,a.shape[:2]),(0,0),1)*ex)[...,None]
o=o*np.array([1.10,1.0,.97],np.float32)          # أزرق خفيف
sh=cv2.GaussianBlur(o,(0,0),1.3); o=o+(o-sh)*(.40*(1-ex))[...,None]  # حدة بعد التكبير
o=255*(np.clip(o/255,0,1)**.92)
cv2.imwrite('img/5.jpg',o.clip(0,255).astype(np.uint8),[1,95])
cv2.imwrite('c.png',np.hstack([a,o]).clip(0,255)[900:1480,460:760] if 0 else np.hstack([a[900:1480,460:860],o[900:1480,460:860]]).clip(0,255))
