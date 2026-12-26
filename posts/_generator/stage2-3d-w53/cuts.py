# die-cut masks + sticker textures from art.png
import cv2,numpy as np
a=cv2.imread('art.png',-1);A=(a[...,3]>127).astype(np.uint8)*255;P=240;A=cv2.copyMakeBorder(A,P,P,P,P,0);art=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_CONSTANT,value=(0,0,0,0))
D=lambda m,r:cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
def smooth(m,s):b=cv2.GaussianBlur(m.astype(np.float32),(0,0),s);return (b>127).astype(np.uint8)*255
good=smooth(cv2.morphologyEx(D(A,46),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(321,321))),34)
spiky=D(A,37)            # follows every detail: narrow notches, thin spikes, separate pieces
pieces=D(A,15)           # each piece alone
for n,m in (('good',good),('spiky',spiky),('pieces',pieces)):
    cv2.imwrite(f'cut_{n}.png',m)
    t=np.zeros((*m.shape,4),np.uint8);t[m>0]=(246,246,244,255);al=art[...,3:]/255.;t[...,:3]=(t[...,:3]*(1-al)+art[...,:3]*al).astype(np.uint8);cv2.imwrite(f'tex_{n}.png',t)
print(good.shape,[cv2.connectedComponents(m)[0]-1 for m in (good,spiky,pieces)])
