# «العدسة» cover glass without Blender: a solid spheroid lens ray-traced per pixel (refraction in/out, 3 IORs for the
# colour split, Fresnel, one soft window reflection, dark rim from grazing/TIR), sitting in front of the picture.
# python3 lens.py wall.png out.png
import sys,cv2,numpy as np
wall=cv2.imread(sys.argv[1]).astype(np.float32);H,W=wall.shape[:2]
CX,CY,R=600,800,190;TH=.32;GAP=.75
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);X=(xx-CX)/R;Z=(CY-yy)/R;q=X*X+Z*Z;m=q<1
def nrm(v):return v/np.linalg.norm(v,axis=0,keepdims=True)
def refract(d,n,eta):
    c=-(d*n).sum(0);k=1-eta*eta*(1-c*c);ok=k>=0
    t=eta*d+(eta*c-np.sqrt(np.maximum(k,0)))*n;return nrm(t),ok
x=X[m];z=Z[m];y=-TH*np.sqrt(np.maximum(1-x*x-z*z,0));p=np.stack([x,y,z])
n1=nrm(np.stack([x,y/TH**2,z]));d0=np.zeros_like(p);d0[1]=1
out=np.zeros((3,)+x.shape,np.float32)
for ch,ior in((2,1.49),(1,1.505),(0,1.522)):   # BGR
    d1,_=refract(d0,n1,1/ior)
    a=d1[0]**2+(d1[1]/TH)**2+d1[2]**2;b=2*(p[0]*d1[0]+p[1]*d1[1]/TH**2+p[2]*d1[2]);cc=p[0]**2+(p[1]/TH)**2+p[2]**2-1
    t=(-b+np.sqrt(np.maximum(b*b-4*a*cc,0)))/(2*a);e=p+t*d1
    n2=nrm(np.stack([e[0],e[1]/TH**2,e[2]]));d2,ok=refract(d1,-n2,ior);d2=np.where(ok,d2,nrm(d1+np.array([[0],[.6],[0]])))
    tw=(GAP-e[1])/np.maximum(d2[1],1e-3);wx=e[0]+tw*d2[0];wz=e[2]+tw*d2[2]
    qq=x*x+z*z;f=(0.58+0.34*qq**1.6)*(1+(ior-1.505)*1.2)   # magnifier: upright, x1.7 in the middle, squeezed at the rim
    px=(CX+x*f*R).astype(np.float32);pz=(CY-z*f*R).astype(np.float32)
    MX=np.zeros((H,W),np.float32);MZ=np.zeros((H,W),np.float32);MX[m]=px;MZ[m]=pz
    s=cv2.remap(np.ascontiguousarray(wall[...,ch]),MX,MZ,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[m]
    out[ch]=s
# Fresnel + window reflection + rim
c=np.clip(-(d0*n1).sum(0),0,1);F=.04+.96*(1-c)**5
r=d0+2*c*n1;L=nrm(np.array([-.55,-1.0,.62])[:,None]);win=np.clip(((r*L).sum(0)-.986)/.008,0,1)**1.5
L2=nrm(np.array([.8,-1.0,-.25])[:,None]);strip=np.clip(((r*L2).sum(0)-.992)/.006,0,1)
gold=np.clip(((r*nrm(np.array([.1,-1,-.9])[:,None])).sum(0)-.9)/.1,0,1)
edge=np.sqrt(np.maximum(1-q[m],0));rim=np.clip(edge/.03,0,1)
col=out*(1-.75*F)*(.7+.3*rim)*1.05+F*np.array([[48],[62],[78]],np.float32)+np.array([[150],[205],[240]],np.float32)*np.clip(1-edge/.05,0,1)[None]*.5+np.array([[255],[248],[240]],np.float32)*(win*.85+strip*.5)+np.array([[60],[170],[235]],np.float32)*gold*.35
col*=(1-.55*np.exp(-((1-np.sqrt(q[m]))*R/2.2)**2))[None]
up=np.clip((-x+z)/1.414,0,1);col+=np.array([[200],[225],[245]],np.float32)*(np.exp(-((1-np.sqrt(q[m]))*R-5)**2/4)*up**2*.6)[None]
img=wall.copy()
# contact shadow + gold caustic below the glass, then the glass with an antialiased edge
r_=np.sqrt(q);img*=(1-.4*np.exp(-np.clip(r_-1,0,None)*R/12))[...,None]
img+=np.array([60,160,225],np.float32)*(.5*np.exp(-((X/.38)**2+((Z+1.05)/.035)**2))+.2*np.exp(-((X/.6)**2+((Z+1.08)/.09)**2)))[...,None]
G=img.copy();G[m]=col.T;a=np.clip((1-r_)*R+.5,0,1)[...,None]
cv2.imwrite(sys.argv[2],np.clip(G*a+img*(1-a),0,255).astype(np.uint8))
