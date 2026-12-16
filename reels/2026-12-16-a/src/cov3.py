# «العدسة» cover: a wall of twin posters; the lens shows ours
import os,subprocess
from playwright.sync_api import sync_playwright as S
st='''<style>@font-face{font-family:Amiri;font-weight:700;src:url(fonts/amiri-arabic-700-normal.woff2)}@font-face{font-family:Amiri;font-weight:400;src:url(fonts/amiri-arabic-400-normal.woff2)}@font-face{font-family:Brand;font-weight:700;src:url(fonts/reem-kufi-arabic-700-normal.woff2)}@font-face{font-family:Brand;font-weight:500;src:url(fonts/reem-kufi-arabic-500-normal.woff2)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#0C0C0E;overflow:hidden;position:relative}.p{position:absolute;width:420px;height:560px;overflow:hidden;border-radius:6px;text-align:center;border:1.5px solid #5c4a24}.p img{position:absolute;inset:0;width:100%;height:100%}.p b,.p i,.q div{direction:rtl}.p b,.p i{position:absolute;left:0;right:0;font-family:Amiri;font-style:normal}.p b{top:48px;font-size:62px;line-height:1.2;background:linear-gradient(#FFF3D2,#E9C272 55%,#B98836);-webkit-background-clip:text;color:transparent}.p i{top:134px;font-size:25px;color:#EAD9B5}
.q{position:absolute;left:260px;top:643px;width:560px;height:747px;color:#F6E7CF}.q img{width:100%;height:100%;display:block}.q div{position:absolute;right:146px;text-align:right;font-family:Brand}.br{position:absolute;right:98px;top:166px;direction:rtl;text-align:right;font:700 54px/1.14 Brand;color:#F6E7CF}</style>'''
W=[('perf','عطور فاخرة','لمسة من الأناقة'),('cup','قهوة مختصة','مذاق لا يقاوم'),('box','هدايا مميزة','لكل مناسبة'),('cup','قهوة الصباح','بداية يوم جميل'),('candle','شموع معطرة','أجواء دافئة لمنزلك'),('perf','عطور شرقية','عبق لا ينسى'),('box','علب فاخرة','تغليف أنيق'),('candle','شموع طبيعية','دفء المكان'),('cup','قهوة عربية','أصالة وكرم')]
A=st+''.join(f'<div class="p" style="left:{330+(i%3-1)*-448}px;top:{740+(i//3-1)*588}px"><img src="img/{k}.jpg"><b>{a}</b><i>{b}</i></div>' for i,(k,a,b) in enumerate(W))
B=A.replace('<div class="p" style="left:330px;top:740px"><img src="img/candle.jpg"><b>شموع معطرة</b><i>أجواء دافئة لمنزلك</i></div>','<div class="p" style="left:330px;top:740px;border-color:#b5573a"><img src="img/brand.jpg"><div class="br">خلّ البيت<br>يهدا</div></div>');assert 'class="br"' in B;A=B
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=b.new_page(viewport=dict(width=1080,height=1920))
    for n,h in(('a',A),('b',B)):
        open(f'cv_{n}.html','w').write('<!DOCTYPE html><meta charset=utf-8>'+h);q.goto('file://'+os.path.abspath(f'cv_{n}.html'));q.evaluate('document.fonts.ready');q.wait_for_timeout(300);q.screenshot(path=f'cv_{n}.png')
    subprocess.run('python3 glass.py cv_b.png glass.png .36 .75 128 1400 && python3 comp.py cv_a.png glass.png lens.png',shell=True,check=True,stdout=-3,stderr=-3)


    srv=subprocess.Popen(['python3','-m','http.server','8803'],stderr=-3);q.wait_for_timeout(800)
    g=b.browser_type.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);r=g.new_page(viewport=dict(width=1080,height=1920));r.goto('http://localhost:8803/index.html');r.wait_for_function('window.ready');r.evaluate('window.ready')
    import base64;open('cover_nun.png','wb').write(base64.b64decode(r.evaluate("renderCover('nun')").split(',')[1]))
    r.goto('http://localhost:8803/cover.html');r.evaluate('document.fonts.ready');r.wait_for_timeout(500);r.screenshot(path='cover.png');g.close();b.close();srv.kill()
