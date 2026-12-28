import cv2,numpy as np,base64
from playwright.sync_api import sync_playwright
im=cv2.imread('f3.0.png');g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
m=np.zeros_like(g);m[440:640]=(g[440:640]<178)*255
n,l,s,_=cv2.connectedComponentsWithStats(m);ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];print(ys.min(),ys.max(),xs.min(),xs.max())
f=im.astype(np.float32);x0,x1,y0,y1=520,840,470,655
L=cv2.GaussianBlur(f,(0,0),12)
w=np.linspace(0,1,x1-x0)[None,:,None];fill=L[y0:y1,x0-20:x0-19]*(1-w)+L[y0:y1,x1+20:x1+21]*w
fill+=(f-L)[y0-190:y1-190,x0:x1]
al=np.zeros(g.shape,np.float32);al[y0+16:y1-24,x0+20:x1-20]=1;al=cv2.GaussianBlur(al,(0,0),7)[y0:y1,x0:x1,None]
f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-al)+fill*al;im=f.clip(0,255).astype(np.uint8)
S=150;top=cv2.flip(im[4:S+4],0);im=np.vstack([top,im[4:1924-S]])
cv2.imwrite('plate.png',im)
b=lambda p:base64.b64encode(open(p,'rb').read()).decode();F='/home/claude/work/g/fonts/'
h=f'''<style>@font-face{{font-family:P;font-weight:400;src:url(data:font/ttf;base64,{b(F+"Regular.ttf")})}}@font-face{{font-family:P;font-weight:700;src:url(data:font/ttf;base64,{b(F+"Bold.ttf")})}}
*{{margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;font-family:P;color:#33290A}}img{{position:absolute;inset:0}}
.t{{position:absolute;right:96px;top:300px}}.a{{font-size:118px;line-height:1.25;font-weight:400}}.b{{font-size:206px;line-height:1.2;font-weight:700;margin-right:-6px}}</style>
<img src="data:image/png;base64,{b("plate.png")}"><div class=t><div class=a>منو وصّخ</div><div class=b>البوستر؟</div></div>'''
with sync_playwright() as p:
    q=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1080,'height':1920});q.set_content(h);q.wait_for_timeout(500);q.screenshot(path='cover.png')
cv2.imwrite('reel-daraja-cover.jpg',cv2.imread('cover.png'),[1,95])
