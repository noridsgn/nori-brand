import subprocess,glob,sys,base64
F=glob.glob('/home/claude/**/IBMPlexSansArabic-Bold.*',recursive=True)
print(F[:3])
from playwright.sync_api import sync_playwright
R='/mnt/user-data/uploads/Motions/PORTFOLIO/renders/film_frames_judge2/'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n in('0186','0190','0194'):
        pg.set_content(f'''<style>@font-face{{font-family:P;src:url(data:font/ttf;base64,{b(F[0])})}}*{{margin:0}}body{{width:1080px;height:1920px;background:#0C0C0E;position:relative;overflow:hidden}}img{{position:absolute;width:1080px;top:130px}}.s{{position:absolute;inset:0;background:linear-gradient(#0C0C0E 0 230px,rgba(12,12,14,.0) 640px)}}h1{{position:absolute;top:272px;width:1080px;text-align:center;font:700 136px/1.18 P;color:#fff;direction:rtl}}em{{font-style:normal;color:#E6B84C}}</style><img src="data:image/png;base64,{b(R+'f'+n+'.png')}"><div class=s></div><h1><em>أضعف</em> تصميم<br>يحكم عليك</h1>''')
        pg.wait_for_timeout(500);pg.screenshot(path=f'cov{n}.png')
