import sys
from poster import FF
from playwright.sync_api import sync_playwright
W='/home/claude/work/khizana';CR,GO='#F4EBDA','#E9B65A'
HD=f'<div style="position:absolute;top:50px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:27px;font-weight:600;color:{CR};opacity:.92"><span>نوري | NORI</span><span dir="ltr">@nori.dsgn</span></div>'
def im(n,sh):return f'<img src="file://{W}/r/{n}.png" style="position:absolute;inset:0;width:1080px;height:1440px"><div style="position:absolute;inset:0;background:{sh}"></div>'
def page(b):return f'<!DOCTYPE html><meta charset=utf8><style>{FF}*{{margin:0;box-sizing:border-box}}body{{position:fixed;width:1080px;height:1440px;overflow:hidden;font-family:Plex;color:{CR};background:#06120e}}.r{{position:absolute;inset:0;direction:rtl}}.t{{font-family:Rub;line-height:1;white-space:nowrap}}bdi{{unicode-bidi:isolate}}</style>{b}'
def item(img,n,t,sz,sub,why,url):
    return page(im(img,'linear-gradient(180deg,rgba(3,12,9,.55) 0,rgba(3,12,9,0) 10%,rgba(3,12,9,0) 62%,rgba(3,12,9,.90) 78%,rgba(3,12,9,.97) 100%)')+f'''<div class=r>{HD}
<div style="position:absolute;right:72px;left:72px;bottom:60px"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:20px"><div class=t style="font-size:{sz}px;padding-bottom:12px">{t}</div><div style="font-size:34px;font-weight:700;color:{GO};direction:ltr;padding-bottom:26px">{n} / 15</div></div>
<div style="font-size:36px;line-height:1.5;margin-top:-12px">{sub}</div><div style="font-size:33px;line-height:1.5;color:{GO};font-weight:600;margin-top:4px">{why}</div>
<div style="display:inline-block;margin-top:20px;background:{CR};color:#0C0C0E;border-radius:18px;padding:10px 32px 15px;font-size:42px;font-weight:700;direction:ltr">{url}</div></div></div>''')
P={1:page(im('cover','linear-gradient(180deg,rgba(3,14,10,.62) 0,rgba(3,14,10,.30) 24%,rgba(3,14,10,0) 40%)')+f'''<div class=r>{HD}<div style="position:absolute;left:0;right:0;top:112px;text-align:center;font-size:62px;font-weight:600;line-height:1.3">الذكاء الاصطناعي ما يعوّضها</div><div class=t style="position:absolute;left:0;right:0;top:188px;display:flex;justify-content:center;align-items:flex-start;gap:34px;font-size:400px"><span style="color:{GO};font-family:Plex;font-weight:700;font-size:262px;line-height:1;margin-top:42px;letter-spacing:-8px">15</span><span>موقع</span></div></div>'''),
2:item('box',1,'علب بمقاسك',148,'اكتب المقاس، وينزل لك قالب القص والثني كامل.','المقاس لازم يكون بالملي، والـ <bdi>AI</bdi> يخمّن.','templatemaker.nl'),
3:item('arch',2,'أرشيف عربي',148,'بوسترات وأغلفة كتب عربية من القرن الماضي.','الـ <bdi>AI</bdi> يقلّد الستايل، وهني الأصل.','arabicdesignarchive.com'),
4:item('logo',3,'لوقوك مكرر؟',148,'شعارات العالم مرتبة: حرف، دائرة، طير، عين.','الـ <bdi>AI</bdi> ما يضمن لك إن محد سبقك.','logobook.com'),
5:page(im('end','linear-gradient(180deg,rgba(3,14,10,.66) 0,rgba(3,14,10,.34) 22%,rgba(3,14,10,0) 36%,rgba(3,14,10,0) 74%,rgba(3,14,10,.86) 100%)')+f'''<div class=r>{HD}<div class=t style="position:absolute;left:0;right:0;top:104px;text-align:center;font-size:190px"><span style="display:inline-flex;align-items:flex-start;gap:20px">باقي<span style="color:{GO};font-family:Plex;font-weight:700;font-size:150px;line-height:1;margin-top:22px;letter-spacing:-4px">12</span></span></div><div style="position:absolute;left:0;right:0;top:304px;text-align:center;font-size:36px;line-height:1.5">موك أب، خطوط، نقوش، ألوان طباعة، أدلة براندات</div>
<div style="position:absolute;left:72px;right:72px;bottom:66px;height:126px;border-radius:32px;background:{CR};color:#0C0C0E;display:flex;align-items:center;justify-content:center;font-size:43px;font-weight:700">علّق «مواقع» وتوصلك الـ 15 بروابطهم</div></div>''')}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1440})
        for n in (map(int,sys.argv[1:]) if sys.argv[1:] else P):
            open('_p.html','w').write(P[n]);g.goto(f'file://{W}/_p.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=f'out/{n}.png')
            print(n,g.evaluate("[...document.querySelectorAll('.t')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [Math.round(q.left),Math.round(q.right),Math.round(q.top),Math.round(q.bottom)]})"))
