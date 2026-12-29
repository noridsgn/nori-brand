import cv2,numpy as np,base64
from playwright.sync_api import sync_playwright
P='/mnt/user-data/uploads/Motions/BANNER-Image-Size/assets/gen/original/IMG1_graduate.jpg'
a=cv2.resize(cv2.imread(P),(1080,1352),interpolation=cv2.INTER_LANCZOS4)
H=1920;y0=H-1352;c=np.zeros((H,1080,3),np.float32);c[y0:]=a
r=cv2.GaussianBlur(a[:40].astype(np.float32),(0,0),20).mean(0)  # صف الخلفية
r=cv2.GaussianBlur(r[None],(0,0),40)
rng=np.random.default_rng(1);g=cv2.GaussianBlur(rng.normal(0,1,(H,1080)).astype(np.float32),(0,0),.8)*2.2
top=np.repeat(r,y0+70,0)+g[:y0+70,:,None]
al=np.ones(y0+70,np.float32);al[y0:]=np.linspace(1,0,70);al=al[:,None,None]
c[:y0+70]=c[:y0+70]*(1-al)+top*al
B=45;x=540
k=(1080,45*43);q0=np.vstack([c,c[-15:]]);m=cv2.resize(cv2.resize(q0,(24,43),interpolation=cv2.INTER_AREA),k,interpolation=cv2.INTER_NEAREST)
c[540:,:x]=m[540:H,:x]
cv2.imwrite('plate.png',c.clip(0,255).astype(np.uint8))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode();F='/home/claude/work/g/fonts/'
h=f'''<style>@font-face{{font-family:P;font-weight:400;src:url(data:font/ttf;base64,{b(F+"Regular.ttf")})}}@font-face{{font-family:P;font-weight:700;src:url(data:font/ttf;base64,{b(F+"Bold.ttf")})}}*{{margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;font-family:P;color:#1B1510;text-align:center}}img{{position:absolute;inset:0}}.t{{position:absolute;left:0;right:0;top:268px}}.a{{font-size:92px;line-height:1.3}}.b{{font-size:196px;line-height:1.2;font-weight:700}}</style><img src="data:image/png;base64,{b("plate.png")}"><div class=t><div class=a>ليش البنر طلع</div><div class=b>مكعبات؟</div></div>'''
with sync_playwright() as p:
    q=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1080,'height':1920});q.set_content(h);q.wait_for_timeout(500);q.screenshot(path='cover.png')
cv2.imwrite('reel-banner-cover.jpg',cv2.imread('cover.png'),[1,95])
