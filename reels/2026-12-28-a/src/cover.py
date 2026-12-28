import cv2,numpy as np,base64,sys
from playwright.sync_api import sync_playwright
im=cv2.imread(sys.argv[1]).astype(np.float32)
y=np.linspace(0,1,1920)[:,None,None]
im=im*(1-.45*np.clip(1-y/.5,0,1)**1.2); im=im*1.06
cv2.imwrite('plate.png',im.clip(0,255).astype(np.uint8))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode();F='/home/claude/work/g/fonts/'
h=f'''<style>@font-face{{font-family:P;font-weight:400;src:url(data:font/ttf;base64,{b(F+"Regular.ttf")})}}@font-face{{font-family:P;font-weight:700;src:url(data:font/ttf;base64,{b(F+"Bold.ttf")})}}
*{{margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;font-family:P;color:#FFF9EC}}img{{position:absolute;inset:0}}
.t{{position:absolute;right:96px;top:380px;text-shadow:0 10px 26px rgba(0,0,0,.55)}}.a{{font-size:124px;line-height:1.3;font-weight:400}}.b{{font-size:214px;line-height:1.25;font-weight:700;margin-right:-6px}}</style>
<img src="data:image/png;base64,{b("plate.png")}"><div class=t><div class=a>محد رسم</div><div class=b>هالخطوط</div></div>'''
with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1080,'height':1920});g.set_content(h);g.wait_for_timeout(500);print(g.evaluate("JSON.stringify([...document.querySelectorAll('.t')].map(e=>e.getBoundingClientRect()))"));g.screenshot(path='cover.png')
cv2.imwrite('reel-tadarruj-cover.jpg',cv2.imread('cover.png'),[1,95])
