import cv2,numpy as np,base64
from playwright.sync_api import sync_playwright
im=cv2.imread('f17.9.png').astype(np.float32)
y0,y1=60,630;h=y1-y0
w=im[1500:1915].copy();src=np.concatenate([w[::-1],w])[:h].copy()
low=cv2.GaussianBlur(src,(0,0),60);src=src-low+low.mean((0,1))
top=im[20:60].mean((0,1));src+=top-src.mean((0,1))   # same wall, taken from the empty lower part
m=np.ones((h,1080),np.float32);r=np.linspace(0,1,50);m[:50]*=r[:,None];m[-50:]*=r[::-1][:,None]
im[y0:y1]=im[y0:y1]*(1-m[...,None])+src*m[...,None]
cv2.imwrite('plate.png',im.clip(0,255).astype(np.uint8))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode();f='/home/claude/noridsgn/nori-brand/fonts/IBMPlexSansArabic-'
html=f'''<style>@font-face{{font-family:P;font-weight:400;src:url(data:font/ttf;base64,{b(f+"Regular.ttf")})}}@font-face{{font-family:P;font-weight:700;src:url(data:font/ttf;base64,{b(f+"Bold.ttf")})}}
*{{margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;font-family:P;color:#14110D}}img{{position:absolute;inset:0}}
.t{{position:absolute;right:88px;top:262px}}.a{{font-size:104px;line-height:1.25;font-weight:400}}
.b{{display:inline-block;margin-top:14px;font-size:150px;line-height:1.28;font-weight:700;padding:0 34px 12px;margin-right:-20px;background:#E6B84C;transform:rotate(-1deg);box-shadow:-6px 10px 16px rgba(40,30,15,.32)}}</style>
<img src="data:image/png;base64,{b("plate.png")}"><div class=t><div class=a>لا تشرح الجو</div><div class=b>ورّه بالصورة</div></div>'''
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920});g.set_content(html);g.wait_for_timeout(600);g.screenshot(path='cover.png')
