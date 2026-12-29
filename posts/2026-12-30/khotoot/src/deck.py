import os,glob,json,base64,html
from playwright.sync_api import sync_playwright
W=os.getcwd();P='/home/claude/work/g/fonts/'
ff=''.join(f"@font-face{{font-family:Plex;font-weight:{w};src:url('file://{P}{n}.ttf')}}" for w,n in((400,'Regular'),(600,'SemiBold'),(700,'Bold')))
FN={'Rakkas':('rakkas',400),'Aref Ruqaa':('aref-ruqaa',700),'Lalezar':('lalezar',400),'Reem Kufi':('reem-kufi',700),'Marhey':('marhey',700)}
for k,(f,w) in FN.items():
    for s in('latin','arabic'):
        ff+=f"@font-face{{font-family:'{k}';src:url('file://{W}/node_modules/@fontsource/{f}/files/{f}-{s}-{w}-normal.woff2');unicode-range:{'U+0600-06FF,U+FB50-FEFF' if s=='arabic' else 'U+0020-024F'}}}"
S=[dict(n=1,f='Rakkas',bg='linear-gradient(180deg,#5a1410 0%,#8f2a17 34%,#d0622a 60%,#3a0f0c 78%,#140606 100%)',dark='#140505'),
 dict(n=2,f='Aref Ruqaa',w='قهوة',sz=560,y=120,use='منيو، كافيه، دعوة عائلية',feel='كأنه مكتوب بقلم قصب',bg='radial-gradient(900px 800px at 50% 66%,#9a5a2a,#4a2513 55%,#1d0e08)',dark='#160a05'),
 dict(n=3,f='Lalezar',w='الفريج',sz=430,y=170,use='إعلان، بوستر، عرض محل',feel='عريض وينقرا من بعيد',bg='linear-gradient(180deg,#1f6f78 0%,#2c8a8c 40%,#c79a5c 72%,#2b1c10 100%)',dark='#0e1a1b'),
 dict(n=4,f='Reem Kufi',w='بيت',sz=620,y=60,use='هوية، عقار، متحف، كتاب',feel='كوفي نظيف، وشكله حديث',bg='radial-gradient(900px 900px at 60% 60%,#3f5a3c,#1d3226 55%,#0b1610)',dark='#08110c'),
 dict(n=5,f='Marhey',w='كشتة',sz=374,y=170,use='أطفال، ألعاب، حلويات',feel='تخين وخفيف دم',bg='radial-gradient(620px 460px at 50% 82%,#e0752a,#5b2b2a 45%,#12203f 78%,#0a1228)',dark='#070c1a')]
CSS=ff+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1440px;position:relative;overflow:hidden;direction:rtl;font-family:Plex;color:#F6F1E7;background:#000}
.bg,.sh,.gr{position:absolute;inset:0}.bg img{width:100%;height:100%;object-fit:cover;display:block}
.top{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:26px;font-weight:600;opacity:.92}
.w{position:absolute;left:0;right:0;text-align:center;line-height:1.35;white-space:nowrap;text-shadow:0 6px 50px rgba(0,0,0,.28)}
.info{position:absolute;right:72px;left:72px;bottom:72px;display:flex;justify-content:space-between;align-items:flex-end;gap:40px}
.nm{font-size:84px;line-height:1.1;direction:ltr;text-align:right}.fe{font-size:36px;line-height:1.5;margin-top:14px}.us{font-size:32px;line-height:1.6;text-align:left}.us b{display:block;font-size:26px;font-weight:600;opacity:.75}
.cta{position:absolute;left:72px;right:72px;bottom:72px;background:#F6F1E7;color:#0C0C0E;border-radius:30px;padding:26px 38px;font-size:38px;line-height:1.5;font-weight:600;display:flex;justify-content:space-between;align-items:center}
.t1{position:absolute;top:134px;left:0;right:0;text-align:center;font-family:Plex;font-weight:400;font-size:84px;line-height:1.3}.t2{position:absolute;top:268px;left:0;right:0;text-align:center;font-family:Rakkas;font-size:226px;line-height:1.02;text-shadow:0 6px 50px rgba(0,0,0,.28)}
.foot{position:absolute;left:0;right:0;bottom:84px;text-align:center;font-size:38px;line-height:1.5}'''
GR='data:image/svg+xml;base64,'+base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .5 0"/></filter><rect width="300" height="300" filter="url(#n)"/></svg>').decode()
def page(s):
    im=next(iter(glob.glob(f'{W}/img/{s["n"]}.*')),None)
    bg=f'<div class="bg"><img src="file://{im}"></div>' if im else f'<div class="bg" style="background:{s["bg"]}"></div>'
    sh=f'<div class="sh" style="background:linear-gradient(180deg,{s["dark"]}88 0,{s["dark"]}00 30%,{s["dark"]}00 62%,{s["dark"]}ee 96%)"></div><div class="gr" style="background:url({GR});opacity:.10;mix-blend-mode:overlay"></div>'
    top='<div class="top"><span>نوري | NORI</span><span dir="ltr">@nori.dsgn</span></div>'
    if s['n']==1: b='<div class="t1">5 خطوط عربية</div><div class="t2">تشيل البوستر<br>بروحها</div><div class="info"><div><div class="nm" style="font-family:Rakkas">Rakkas</div><div class="fe">هالعنوان أول واحد فيهم</div></div><div class="us"><b>الرخصة</b>مجانية، حتى لشغل العميل</div></div>'
    else:
        up=' style="bottom:226px"' if s['n']==5 else ''
        b=f'<div class="w" style="font-family:\'{s["f"]}\';font-size:{s["sz"]}px;top:{s["y"]}px">{s["w"]}</div><div class="info"{up}><div><div class="nm" style="font-family:\'{s["f"]}\'">{s["f"]}</div><div class="fe">{s["feel"]}</div></div><div class="us"><b>وين تستعمله؟</b>{s["use"]}</div></div>'
        if s['n']==5: b+='<div class="cta"><span>علّق «خطوط» وتوصلك روابطهم بالخاص</span></div>'
    return f'<meta charset=utf8><style>{CSS}</style>{bg}{sh}{top}{b}'
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1440})
        for s in S:
            open('t.html','w').write(page(s));g.goto(f'file://{W}/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=f'out/{s["n"]}.png')
            print(s['n'],g.evaluate("[...document.querySelectorAll('.w,.t2,.us,.nm')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [e.className,Math.round(q.left),Math.round(q.right),Math.round(q.top),Math.round(q.bottom)]})"))
