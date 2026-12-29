import cv2,numpy as np
# 1: قناع الصواري والحبال قدام العنوان
a=cv2.imread('img/1.jpg').astype(np.float32); g=a.max(2); H,W=g.shape
sky=cv2.GaussianBlur(cv2.morphologyEx(cv2.GaussianBlur(g,(0,0),1),cv2.MORPH_CLOSE,np.ones((71,71),np.uint8)),(0,0),25)
m=np.clip(((sky-g)/sky-.10)/.16,0,1); m[:int(H*.45)]=0; m[int(H*.67):]=0
n,l,s,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); 
keep=np.isin(l,[i for i in range(1,n) if s[i][4]>500]); m*=cv2.dilate(keep.astype(np.uint8),np.ones((5,5)))
cv2.imwrite('fg1.png',np.dstack([a,(m*255)]).astype(np.uint8))
# 5: نرفع المشهد ونمد الرمل
b=cv2.imread('img/5.jpg'); d=225
r=b[d:]; r=np.vstack([r,b[-d:][::-1]]); cv2.imwrite('img/5.jpg',r,[1,95])
