import cv2,numpy as np,base64
from playwright.sync_api import sync_playwright
im=cv2.imread('f2.85.png');x0,x1,y0,y1=640,960,1165,1375
m=np.zeros(im.shape[:2],np.uint8);m[y0:y1,x0:x1]=255
s=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);sm=cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST)
f=cv2.GaussianBlur(cv2.resize(cv2.inpaint(s,sm,6,cv2.INPAINT_TELEA),(1080,1920),interpolation=cv2.INTER_CUBIC),(0,0),14).astype(np.float32)
g=im[1450:1450+y1-y0,x0:x1].astype(np.float32);f[y0:y1,x0:x1]+=g-cv2.GaussianBlur(g,(0,0),8)
a=cv2.GaussianBlur(m,(0,0),12).astype(np.float32)[...,None]/255
a=np.maximum(a,0);inner=cv2.erode(m,np.ones((3,3)));a[inner>0]=np.maximum(a[inner>0],.0)
m2=cv2.GaussianBlur(cv2.dilate(m,np.ones((41,41))),(0,0),10).astype(np.float32)[...,None]/255
out=im*(1-m2)+f*m2;cv2.imwrite('plate.png',out.clip(0,255).astype(np.uint8))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode();F='/home/claude/noridsgn/nori-brand/fonts/IBMPlexSansArabic-'
html=f'''<style>@font-face{{font-family:P;font-weight:400;src:url(data:font/ttf;base64,{b(F+"Medium.ttf")})}}@font-face{{font-family:P;font-weight:700;src:url(data:font/ttf;base64,{b(F+"Bold.ttf")})}}
*{{margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;font-family:P;color:#F2EADB}}img{{position:absolute;inset:0}}
.t{{position:absolute;right:96px;top:1075px;text-shadow:0 8px 22px rgba(0,0,0,.6)}}.a{{font-size:112px;line-height:1.3;font-weight:400}}.b{{font-size:176px;line-height:1.3;font-weight:700}}em{{font-style:normal;color:#F0302A}}</style>
<img src="data:image/png;base64,{b("plate.png")}"><div class=t><div class=a>هالفاصلة</div><div class=b><em>غلط</em> بالعربي</div></div>'''
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920});g.set_content(html);g.wait_for_timeout(600);g.screenshot(path='cover.png')
