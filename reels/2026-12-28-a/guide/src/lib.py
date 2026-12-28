import os,re
from playwright.sync_api import sync_playwright as S
CSS='''
@font-face{font-family:Plex;font-weight:400;src:url(fonts/Regular.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(fonts/SemiBold.ttf)}@font-face{font-family:Plex;font-weight:700;src:url(fonts/Bold.ttf)}
@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{background:#0C0C0E;color:#F2EEE6;font-family:Plex;-webkit-print-color-adjust:exact}
.pg{width:1080px;height:1350px;padding:80px 88px 0;position:relative;overflow:hidden;break-after:page;background:#0C0C0E}.pg:last-child{break-after:auto}
.top,.foot{display:flex;justify-content:space-between;font-size:24px;color:#9C9890}.top b{color:#E6B84C}.foot{position:absolute;bottom:52px;left:88px;right:88px}
em{font-style:normal;color:#E6B84C}h1{font-size:118px;line-height:1.22;margin-top:48px}h2{font-size:72px;line-height:1.3;margin-top:42px}h3{font-size:35px;line-height:1.45;color:#E6B84C}
.lead{font-size:32px;line-height:1.6;color:#BDB8AE;margin-top:12px}
ol{list-style:none;counter-reset:a;margin-top:20px}li{counter-increment:a;padding:18px 74px 18px 0;border-bottom:2px solid #303036;position:relative;font-size:31px;line-height:1.6;color:#C9C4BA}li:last-child{border:0}li b{color:#F2EEE6}li:before{content:counter(a);position:absolute;right:0;top:12px;font-size:42px;font-weight:700;color:#E6B84C}
.bx{background:#17171B;border-radius:18px;padding:26px 34px 28px;margin-top:28px}.bx p{font-size:30px;line-height:1.65;color:#D8D2C6;margin-top:4px}
table{width:100%;border-collapse:collapse;margin-top:26px}th{font-size:27px;font-weight:600;color:#E6B84C;text-align:right;padding:0 0 12px 14px}td{border-top:2px solid #303036;padding:19px 0 19px 14px;font-size:31px;line-height:1.5;vertical-align:middle;color:#D8D2C6}td b{color:#F2EEE6}
.e{direction:ltr;unicode-bidi:isolate;display:inline-block;color:#E6B84C;font-weight:600;white-space:nowrap}
.end{margin-top:32px}.end h3{font-size:42px}.end p{font-size:29px;line-height:1.65;color:#BDB8AE}.tiny{font-size:24px!important;color:#8E8A82!important}
.im{display:block;border-radius:20px;width:100%}
'''
e=lambda s:f'<span class="e">{s}</span>'
bx=lambda h,p:f'<div class="bx"><h3>{h}</h3><p>{p}</p></div>'
def end(t,x=''):return f'<div class="end"><h3>{t}</h3><p>وإذا طبقته، منشن <bdi dir="ltr">@nori.dsgn</bdi> بالستوري ونشوف شغلك.</p>{x}</div>'
FAKE=lambda n:f'<p class="tiny">«{n}» براند وهمي سويناه للتوضيح.</p>'
def make(jobs):
    with S() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for slug,name,css,pages in jobs:
            H=''.join(f'<section class="pg"><div class="top"><b>نوري | NORI</b><span>{name}</span></div>{x}<div class="foot"><span dir="ltr">@nori.dsgn</span><span>{i+1}</span></div></section>' for i,x in enumerate(pages))
            open(slug+'.html','w').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}{css}</style></head><body>{H}</body></html>')
            q=b.new_page(viewport=dict(width=1080,height=1350));q.goto('file://'+os.path.abspath(slug+'.html'));q.evaluate('document.fonts.ready');q.wait_for_timeout(300)
            os.makedirs('out/'+slug,exist_ok=True)
            q.pdf(path=f'out/{slug}/{name}.pdf',width='1080px',height='1350px',print_background=True)
            for j,z in enumerate(q.query_selector_all('.pg')):z.screenshot(path=f'prev/{slug}{j+1}.jpg',type='jpeg',quality=85)
            print(slug,len(pages),q.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const f=p.querySelector('.foot').getBoundingClientRect().top;return Math.round(f-Math.max(...[...p.children].filter(c=>!c.matches('.foot,.abs')).map(c=>c.getBoundingClientRect().bottom)))})"),q.evaluate("[...document.querySelectorAll('.pg *')].filter(n=>n.scrollWidth>n.clientWidth+2&&getComputedStyle(n).display!='inline').length"))
