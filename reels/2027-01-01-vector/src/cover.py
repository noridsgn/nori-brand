import re
t=open('film.html').read();logo=re.search(r'<svg id="lg"[^>]*>(.*?)</svg>',t,re.S).group(1)
S=2250;X=540-.487*S;Y=1060-.565*S;R=330;k=1.16
LX=(X-540)*k+R;LY=(Y-1060)*k+R
h=f'''<meta charset=utf-8><style>@font-face{{font-family:P;font-weight:700;src:url(/root/.fonts/Bold.ttf)}}@font-face{{font-family:P;font-weight:400;src:url(/root/.fonts/Regular.ttf)}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:fixed;background:#0C0C0E;font-family:P;color:#F2F0EB}}.f{{position:absolute;inset:0}}</style>
<div style="position:absolute;left:{X}px;top:{Y}px;width:{S}px;height:{S}px;background:url(photo.jpg) 0 0/100%;filter:blur(3px) brightness(.8)"></div>
<div class=f style="background:linear-gradient(#0C0C0E 0,#0C0C0Ef2 22%,#0C0C0Ecc 34%,#0C0C0E22 46%,#0C0C0E00 70%,#0C0C0Ecc 90%,#0C0C0E 100%)"></div>
<div style="position:absolute;left:{540-R}px;top:{1060-R}px;width:{2*R}px;height:{2*R}px;border-radius:50%;overflow:hidden;background:#F2F0EB"><svg viewBox="0 0 1500 1500" style="position:absolute;left:{LX}px;top:{LY}px;width:{S*k}px;height:{S*k}px;fill:#111">{logo}</svg></div>
<div style="position:absolute;left:{540-R}px;top:{1060-R}px;width:{2*R}px;height:{2*R}px;border-radius:50%;box-shadow:inset 0 0 0 4px #fff,inset 16px 20px 46px rgba(255,255,255,.8),inset -22px -28px 60px rgba(20,18,12,.4),inset 0 0 30px 12px rgba(230,184,76,.3),0 70px 110px rgba(0,0,0,.6),0 0 90px rgba(230,184,76,.3)"></div>
<div dir=rtl style="position:absolute;right:96px;top:300px;text-align:right"><div style="font-size:40px;font-weight:700;color:#E6B84C">نوري | NORI</div><div style="width:90px;height:5px;background:#E6B84C;margin:16px 0 20px"></div><div style="font-size:112px;font-weight:700;line-height:1.16">صورة خايسة<br><span style="color:#E6B84C">تصير فيكتور</span></div></div>'''
open('cover.html','w').write(h)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file:///home/claude/work/toolreel/film/cover.html');g.wait_for_timeout(600);g.screenshot(path='cover.jpg',type='jpeg',quality=94)
