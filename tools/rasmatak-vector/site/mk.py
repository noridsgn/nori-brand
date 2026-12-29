import re,os,shutil,subprocess
S='/home/claude/nori-site';src=subprocess.check_output(['git','-C',S,'show','b3ba41f:index.html']).decode()
T=S+'/tools';os.makedirs(T+'/vector',exist_ok=True)
for f in('before.jpg','after.svg'):shutil.copy(f,T+'/vector/'+f)
subprocess.run(['convert','og.png','-quality','88',T+'/vector/og.jpg'])
# ---- هيدر وفوتر الموقع (نفسهم بكل الصفحات) ----
logo=re.search(r'<a class="nav-logo".*?</a>',src,re.S).group(0).replace('href="#top"','href="/"')
fs=re.search(r'<footer class="rv">.*?</footer>',src,re.S).group(0).replace(' class="rv"','')
NAV=lambda cur:f'''<header class="nav gutter" id="nav"><div class="wrap nav-in">
  {logo}
  <nav class="nav-links">
    <a class="hide-sm" href="/#work" data-k="nWork">الأعمال</a>
    <a class="hide-sm" href="/#services" data-k="nSvc">الخدمات</a>
    <a href="/tools/" data-k="nTools" aria-current="{cur}">أدواتنا</a>
    <a class="hide-xs" href="/#files" data-k="nFiles">الملفات</a>
    <button class="lang" type="button" id="lang">English</button>
    <a class="btn btn-line" href="mailto:info@noridsgn.com" data-k="nContact">تواصل</a>
  </nav>
</div></header>'''
FOOT=f'<div class="gutter"><div class="wrap">{fs}</div></div>'
navcss=src[src.index('/* NAV */'):src.index('.arr{display')]+src[src.index('.arr{display'):src.index('/* HERO */')]
ft=src[src.index('footer{display:flex'):src.index('/* SHELVES + PANEL')]
base='\n'.join(re.search(p,src).group(0) for p in(r'\.gutter\{[^}]*\}',r'\.wrap\{[^}]*\}',r'\.label\{[^}]*\}',r'\.sub\{[^}]*\}'))
SM='@media (max-width:520px){.nav-links a.hide-sm,.nav-links a.hide-xs{display:none}.nav-links{gap:14px}}\n.nav-links a[aria-current]{color:var(--ivory)!important}\n'
# انتقال ناعم بين الصفحات: الهيدر ثابت، وصورة الأداة تكبر لين تصير الأداة
VT='''@media (prefers-reduced-motion:no-preference){@view-transition{navigation:auto}}
header.nav{view-transition-name:site-nav}.tool .ba{view-transition-name:tool-stage}.tool h2,.tool h3{view-transition-name:tool-title}
::view-transition-group(*){animation-duration:.42s;animation-timing-function:cubic-bezier(.2,.7,.2,1)}
'''
SPEC='<script type="speculationrules">{"prefetch":[{"where":{"href_matches":"/tools/*"},"eagerness":"moderate"}]}</script>'
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:opsz,wght@14..32,400;14..32,600;14..32,700&display=swap">'
# ---- الأداة نفسها ----
V_='/home/claude/work/vec/'
v=open(V_+'ui.html').read()
def V(o,n,c=1):
    global v
    assert v.count(o)==c,(v.count(o),o[:70]);v=v.replace(o,n)
V('__ENGINE__',open(V_+'engine.js').read());V('__GLASS__',open(V_+'glass.js').read());V('__NAV__',NAV('true')+'\n<div class="gutter">');V('__FOOT__','</div>\n'+FOOT)
v=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',lambda m:FONT,v)
V('</style></head><body>','</style>\n<style>'+base+navcss.replace('\n.btn','\n.nav-in .btn')+ft+SM+VT+'''
.nav-in button.lang{min-height:0;padding:8px 4px;border-radius:8px;font-weight:400}.nav-in .btn{min-height:0;padding:10px 18px;border-radius:999px;font-size:15px;font-weight:600}
.nav-links a{text-decoration:none}footer a,.legal a{text-decoration:none}
html[lang=en] body{font-family:var(--f-en)}html[lang=en] .sub{font-family:var(--f-ar);font-size:15px;font-weight:400;letter-spacing:0;text-transform:none}html[lang=en] .lang{font-family:var(--f-ar)}
header.nav{background:rgba(12,12,14,.72)}
</style>
<link rel="stylesheet" href="/theme.css">
'''+SPEC+'</head><body>')
V('<meta name="viewport" content="width=device-width,initial-scale=1">','''<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta property="og:type" content="website"><meta property="og:title" content="رسمتك فيكتور | نوري"><meta property="og:description" content="صوّر رسمتك أو خطك أو أيقونتك، ونزّلها فيكتور. ببلاش وبدون تسجيل."><meta property="og:image" content="https://noridsgn.com/tools/vector/og.jpg"><meta property="og:url" content="https://noridsgn.com/tools/vector/"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://noridsgn.com/tools/vector/"><meta name="theme-color" content="#0C0C0E"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">''')
v=v.replace('src="after.svg"','src="/tools/vector/after.svg"').replace('src="before.jpg"','src="/tools/vector/before.jpg"')
v=v.replace('</body>',"<script>addEventListener('scroll',()=>document.getElementById('nav').classList.toggle('scrolled',scrollY>8),{passive:true})</script></body>")
open(T+'/vector/index.html','w').write(v)
# ---- كرت الأداة (نفسه بالرئيسية وبصفحة القسم) ----
CSS='''/* أدواتنا: كرت عريض لكل أداة. الستارة تمشي بين الصورة والفيكتور */
.tool{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);align-items:center;gap:clamp(24px,4vw,60px);padding:clamp(14px,1.6vw,20px);border-radius:36px;border:1px solid rgba(255,255,255,.13);color:var(--ivory);
  background:radial-gradient(90% 120% at 0 0,rgba(230,184,76,.20),transparent 60%),linear-gradient(155deg,rgba(255,255,255,.09),rgba(255,255,255,.03));box-shadow:inset 0 1px 0 rgba(255,255,255,.22);transition:border-color .3s}
.tool:hover{border-color:rgba(230,184,76,.5)}
.tool .ba{position:relative;display:block;aspect-ratio:75/56;border-radius:22px;overflow:hidden;background:#fff;direction:ltr}
.tool .ba img{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover}
.tool .ba .b4{clip-path:inset(0 50% 0 0);animation:ba 7s ease-in-out infinite alternate}
.tool .ba i{position:absolute;inset:0;transform:translateX(50%);animation:bal 7s ease-in-out infinite alternate}
.tool .ba i::before{content:"";position:absolute;left:-1px;top:0;bottom:0;width:2px;background:var(--gold)}
@keyframes ba{0%,12%{clip-path:inset(0 14% 0 0)}88%,100%{clip-path:inset(0 86% 0 0)}}
@keyframes bal{0%,12%{transform:translateX(86%)}88%,100%{transform:translateX(14%)}}
.tool .tx{display:block;padding-inline:4px clamp(8px,2vw,28px);padding-block:8px}
.tool h3{font-size:clamp(28px,3.4vw,42px);line-height:1.3}
.tool p{margin:12px 0 28px;color:#C2B69F;max-width:36ch}
.tool .btn{padding:12px 26px;font-size:16px}
@media (max-width:760px){.tool{grid-template-columns:1fr;border-radius:28px}.tool .tx{padding:4px 10px 14px}.tool .btn{width:100%;justify-content:center}}
'''
CARD='''<a class="tool rv" href="/tools/vector/">
        <span class="ba" aria-hidden="true"><img src="/tools/vector/after.svg" alt="" loading="lazy"><img class="b4" src="/tools/vector/before.jpg" alt="" loading="lazy"><i></i></span>
        <span class="tx"><h3 data-k="tVec">رسمتك فيكتور</h3><p data-k="tVecP">صوّر رسمة أو خط بإيدك، ونزّلها فيكتور نظيف. الصورة ما تطلع من جهازك.</p><span class="btn btn-fill"><span data-k="tTry">جرّبها</span> <span class="arr">←</span></span></span>
      </a>'''
W={'nTools':['أدواتنا','Tools'],'tlSub':['Our tools','أدواتنا'],'tlP':['أدوات نطوّرها للمصممين، تشتغل بالمتصفح على طول. ببلاش وبدون تسجيل.','Tools we build for designers. They run right in your browser, free, no sign-up.'],'tVec':['رسمتك فيكتور','Sketch to vector'],'tVecP':['صوّر رسمة أو خط بإيدك، ونزّلها فيكتور نظيف. الصورة ما تطلع من جهازك.','Snap a drawing or hand lettering and download a clean vector. Your image never leaves your device.'],'tTry':['جرّبها','Try it']}
import json
js=lambda d:','.join(k+':'+json.dumps(x,ensure_ascii=False) for k,x in d.items())
# ---- الرئيسية ----
h=src
def H(o,n):
    global h
    assert h.count(o)==1,(h.count(o),o[:70]);h=h.replace(o,n)
H('      <a href="#work" id="navFiles"','      <a href="/tools/" data-k="nTools">أدواتنا</a>\n      <a class="hide-xs" href="#work" id="navFiles"')
H('    <section id="files" class="files" hidden>','''    <section id="tools">
      <div class="head rv">
        <div><h2 data-k="nTools">أدواتنا</h2><span class="sub" data-k="tlSub">Our tools</span></div>
        <p class="fl-lead" data-k="tlP">'''+W['tlP'][0]+'''</p>
      </div>
      '''+CARD+'''
    </section>

    <section id="files" class="files" hidden>''')
H('</head>',SPEC+'\n</head>')
H("  if(saved==='en')setLang('en');","  if(saved==='en')setLang('en');\n  if(location.hash==='#services')setTimeout(function(){goPanel('services')},250);")
H('/* CASE SHEET */',VT+CSS+'#tools{padding-block:0 clamp(56px,8vw,96px);scroll-margin-top:84px}\n@media (max-width:520px){.nav-links a.hide-xs{display:none}}\n\n/* CASE SHEET */')
H("    nWork:['الأعمال','Work'],","    "+js(W)+",\n    nWork:['الأعمال','Work'],")
open(S+'/index.html','w').write(h)
# ---- صفحة القسم ----
hero=src[src.index('/* HERO */'):src.index('.canvas{position')]+src[src.index('/* HERO: جو'):src.index('.btn{border-radius:999px}')]+re.search(r'@media \(max-width:860px\)\{\.hero\{min-height:0\}[^\n]*',src).group(0)
css=src[src.index('/* NAV */'):src.index('.arr{display')]+src[src.index('.arr{display'):src.index('/* HERO */')]
base='\n'.join(re.search(p,src).group(0) for p in(r'\.gutter\{[^}]*\}',r'\.wrap\{[^}]*\}',r'\.label\{[^}]*\}',r'\.sub\{[^}]*\}'))
SM='@media (max-width:520px){.nav-links a.hide-sm,.nav-links a.hide-xs{display:none}.nav-links{gap:14px}}\n.nav-links a[aria-current]{color:var(--ivory)!important}\n'
# انتقال ناعم بين الصفحات: الهيدر ثابت، وصورة الأداة تكبر لين تصير الأداة
VT='''@media (prefers-reduced-motion:no-preference){@view-transition{navigation:auto}}
header.nav{view-transition-name:site-nav}.tool .ba{view-transition-name:tool-stage}.tool h2,.tool h3{view-transition-name:tool-title}
::view-transition-group(*){animation-duration:.42s;animation-timing-function:cubic-bezier(.2,.7,.2,1)}
'''
SPEC='<script type="speculationrules">{"prefetch":[{"where":{"href_matches":"/tools/*"},"eagerness":"moderate"}]}</script>'
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:opsz,wght@14..32,400;14..32,600;14..32,700&display=swap">'
# ---- الأداة نفسها ----
V_='/home/claude/work/vec/'
v=open(V_+'ui.html').read()
def V(o,n,c=1):
    global v
    assert v.count(o)==c,(v.count(o),o[:70]);v=v.replace(o,n)
V('__ENGINE__',open(V_+'engine.js').read());V('__GLASS__',open(V_+'glass.js').read());V('__NAV__',NAV('true')+'\n<div class="gutter">');V('__FOOT__','</div>\n'+FOOT)
v=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',lambda m:FONT,v)
V('</style></head><body>','</style>\n<style>'+base+navcss.replace('\n.btn','\n.nav-in .btn')+ft+SM+VT+'''
.nav-in button.lang{min-height:0;padding:8px 4px;border-radius:8px;font-weight:400}.nav-in .btn{min-height:0;padding:10px 18px;border-radius:999px;font-size:15px;font-weight:600}
.nav-links a{text-decoration:none}footer a,.legal a{text-decoration:none}
html[lang=en] body{font-family:var(--f-en)}html[lang=en] .sub{font-family:var(--f-ar);font-size:15px;font-weight:400;letter-spacing:0;text-transform:none}html[lang=en] .lang{font-family:var(--f-ar)}
header.nav{background:rgba(12,12,14,.72)}
</style>
<link rel="stylesheet" href="/theme.css">
'''+SPEC+'</head><body>')
V('<meta name="viewport" content="width=device-width,initial-scale=1">','''<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta property="og:type" content="website"><meta property="og:title" content="رسمتك فيكتور | نوري"><meta property="og:description" content="صوّر رسمتك أو خطك أو أيقونتك، ونزّلها فيكتور. ببلاش وبدون تسجيل."><meta property="og:image" content="https://noridsgn.com/tools/vector/og.jpg"><meta property="og:url" content="https://noridsgn.com/tools/vector/"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://noridsgn.com/tools/vector/"><meta name="theme-color" content="#0C0C0E"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">''')
v=v.replace('src="after.svg"','src="/tools/vector/after.svg"').replace('src="before.jpg"','src="/tools/vector/before.jpg"')
v=v.replace('</body>',"<script>addEventListener('scroll',()=>document.getElementById('nav').classList.toggle('scrolled',scrollY>8),{passive:true})</script></body>")
open(T+'/vector/index.html','w').write(v)
# ---- كرت الأداة (نفسه بالرئيسية وبصفحة القسم) ----
CSS='''/* أدواتنا: كرت عريض لكل أداة. الستارة تمشي بين الصورة والفيكتور */
.tool{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);align-items:center;gap:clamp(24px,4vw,60px);padding:clamp(14px,1.6vw,20px);border-radius:36px;border:1px solid rgba(255,255,255,.13);color:var(--ivory);
  background:radial-gradient(90% 120% at 0 0,rgba(230,184,76,.20),transparent 60%),linear-gradient(155deg,rgba(255,255,255,.09),rgba(255,255,255,.03));box-shadow:inset 0 1px 0 rgba(255,255,255,.22);transition:border-color .3s}
.tool:hover{border-color:rgba(230,184,76,.5)}
.tool .ba{position:relative;display:block;aspect-ratio:75/56;border-radius:22px;overflow:hidden;background:#fff;direction:ltr}
.tool .ba img{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover}
.tool .ba .b4{clip-path:inset(0 50% 0 0);animation:ba 7s ease-in-out infinite alternate}
.tool .ba i{position:absolute;inset:0;transform:translateX(50%);animation:bal 7s ease-in-out infinite alternate}
.tool .ba i::before{content:"";position:absolute;left:-1px;top:0;bottom:0;width:2px;background:var(--gold)}
@keyframes ba{0%,12%{clip-path:inset(0 14% 0 0)}88%,100%{clip-path:inset(0 86% 0 0)}}
@keyframes bal{0%,12%{transform:translateX(86%)}88%,100%{transform:translateX(14%)}}
.tool .tx{display:block;padding-inline:4px clamp(8px,2vw,28px);padding-block:8px}
.tool h3{font-size:clamp(28px,3.4vw,42px);line-height:1.3}
.tool p{margin:12px 0 28px;color:#C2B69F;max-width:36ch}
.tool .btn{padding:12px 26px;font-size:16px}
@media (max-width:760px){.tool{grid-template-columns:1fr;border-radius:28px}.tool .tx{padding:4px 10px 14px}.tool .btn{width:100%;justify-content:center}}
'''
CARD='''<a class="tool rv" href="/tools/vector/">
        <span class="ba" aria-hidden="true"><img src="/tools/vector/after.svg" alt="" loading="lazy"><img class="b4" src="/tools/vector/before.jpg" alt="" loading="lazy"><i></i></span>
        <span class="tx"><h3 data-k="tVec">رسمتك فيكتور</h3><p data-k="tVecP">صوّر رسمة أو خط بإيدك، ونزّلها فيكتور نظيف. الصورة ما تطلع من جهازك.</p><span class="btn btn-fill"><span data-k="tTry">جرّبها</span> <span class="arr">←</span></span></span>
      </a>'''
W={'nTools':['أدواتنا','Tools'],'tlSub':['Our tools','أدواتنا'],'tlP':['أدوات نطوّرها للمصممين، تشتغل بالمتصفح على طول. ببلاش وبدون تسجيل.','Tools we build for designers. They run right in your browser, free, no sign-up.'],'tVec':['رسمتك فيكتور','Sketch to vector'],'tVecP':['صوّر رسمة أو خط بإيدك، ونزّلها فيكتور نظيف. الصورة ما تطلع من جهازك.','Snap a drawing or hand lettering and download a clean vector. Your image never leaves your device.'],'tTry':['جرّبها','Try it']}
import json
js=lambda d:','.join(k+':'+json.dumps(x,ensure_ascii=False) for k,x in d.items())
# ---- الرئيسية ----
h=src
def H(o,n):
    global h
    assert h.count(o)==1,(h.count(o),o[:70]);h=h.replace(o,n)
H('      <a href="#work" id="navFiles"','      <a href="/tools/" data-k="nTools">أدواتنا</a>\n      <a class="hide-xs" href="#work" id="navFiles"')
H('    <section id="files" class="files" hidden>','''    <section id="tools">
      <div class="head rv">
        <div><h2 data-k="nTools">أدواتنا</h2><span class="sub" data-k="tlSub">Our tools</span></div>
        <p class="fl-lead" data-k="tlP">'''+W['tlP'][0]+'''</p>
      </div>
      '''+CARD+'''
    </section>

    <section id="files" class="files" hidden>''')
H('</head>',SPEC+'\n</head>')
H("  if(saved==='en')setLang('en');","  if(saved==='en')setLang('en');\n  if(location.hash==='#services')setTimeout(function(){goPanel('services')},250);")
H('/* CASE SHEET */',VT+CSS+'#tools{padding-block:0 clamp(56px,8vw,96px);scroll-margin-top:84px}\n@media (max-width:520px){.nav-links a.hide-xs{display:none}}\n\n/* CASE SHEET */')
H("    nWork:['الأعمال','Work'],","    "+js(W)+",\n    nWork:['الأعمال','Work'],")
open(S+'/index.html','w').write(h)
# ---- صفحة القسم ----
logo=re.search(r'<a class="nav-logo".*?</a>',src,re.S).group(0).replace('href="#top"','href="/"')
fs=re.search(r'<footer class="rv">.*?</footer>',src,re.S).group(0).replace(' class="rv"','')
css=src[src.index('*{box-sizing:border-box}'):src.index('/* HERO */')]
ft=src[src.index('footer{display:flex'):src.index('/* SHELVES + PANEL')]
lead=re.search(r'\.fl-lead\{[^}]*\}',src).group(0);head=re.search(r'\.head\{display:flex.*?\n\.head h2[^\n]*',src,re.S).group(0)
W2=dict(W);W2.update({'nWork':['الأعمال','Work'],'nSvc':['الخدمات','Services'],'nFiles':['الملفات','Files'],'nContact':['تواصل','Contact'],'fPriv':['سياسة الخصوصية','Privacy Policy'],'fDel':['حذف البيانات','Data Deletion'],'fTerms':['شروط الاستخدام','Terms'],'foot':['© ٢٠٢٦ نوري | NORI','© 2026 NORI | نوري'],'ask':['عندك فكرة أداة تحتاجها بشغلك؟ راسلنا','Need a tool for your work? Message us'],'title':['أدواتنا | نوري','Tools | NORI']})
page=f'''<!doctype html>
<html lang="ar">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>أدواتنا | نوري</title>
<meta name="description" content="{W['tlP'][0]}">
<meta property="og:type" content="website"><meta property="og:title" content="أدواتنا | نوري"><meta property="og:description" content="{W['tlP'][0]}"><meta property="og:image" content="https://noridsgn.com/tools/vector/og.jpg"><meta property="og:url" content="https://noridsgn.com/tools/"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://noridsgn.com/tools/">
<meta name="theme-color" content="#0C0C0E">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&family=Inter:opsz,wght@14..32,400;14..32,600;14..32,700&display=swap">
<style>
/* صفحة «أدواتنا». كل أداة يديدة: كرت .tool يديد + فولدر /tools/<اسمها>/ */
body{{margin:0;min-height:100vh}}img{{max-width:100%}}
{css}{hero}
{VT}{CSS}
{ft}{SM}
main{{padding-bottom:clamp(48px,7vw,96px)}}
.hero{{min-height:0;padding-block:clamp(48px,8vw,104px) clamp(48px,7vw,88px)}}.hero p{{margin-bottom:0}}.hero .ghost{{bottom:-6%;font-size:clamp(140px,26vw,360px)}}
.ask{{display:inline-block;margin-top:36px;color:#C2B69F;text-decoration:underline;text-underline-offset:6px}}.ask:hover{{color:var(--ivory)}}
.btn{{border-radius:999px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style>
<link rel="stylesheet" href="/theme.css">
{SPEC}
</head>
<body>
<div id="site" dir="rtl" lang="ar">
{NAV('page')}
<main><div class="gutter"><div class="wrap">
      <div class="hero">
        <div class="sky" aria-hidden="true"><span class="ghost">NORI</span><i class="ln h" style="top:14%"></i><i class="ln h" style="bottom:9%"></i><i class="ln v" style="left:7%"></i><i class="ln v" style="left:46%"></i><i class="st" style="left:7%;top:14%"></i><i class="st" style="left:46%;top:14%"></i><i class="st" style="left:46%;bottom:9%;margin-top:0;margin-bottom:-6px"></i><i class="st" style="left:7%;bottom:9%;margin-top:0;margin-bottom:-6px"></i></div>
        <div class="hero-copy"><h1><span data-k="nTools">أدواتنا</span><span class="sub" data-k="tlSub">Our tools</span></h1><p data-k="tlP">{W['tlP'][0]}</p></div>
      </div>
      {CARD.replace(' rv"','"').replace(' loading="lazy"','').replace('h3','h2')}
      <a class="ask" href="https://www.instagram.com/nori.dsgn/" target="_blank" rel="noopener" data-k="ask">{W2['ask'][0]}</a>
</div></div></main>
{FOOT}
</div>
<script>
{{const T={{{js(W2)}}},site=document.getElementById('site'),b=document.getElementById('lang');let L='ar';
const set=l=>{{L=l;const i=l==='ar'?0:1;site.lang=document.documentElement.lang=l;site.dir=i?'ltr':'rtl';document.title=T.title[i];for(const e of document.querySelectorAll('[data-k]'))if(T[e.dataset.k])e.textContent=T[e.dataset.k][i];b.innerHTML=i?'<span class="ar-fixed">العربية</span>':'<span>English</span>';try{{localStorage.setItem('nori-lang',l)}}catch{{}}}};
addEventListener('scroll',()=>document.getElementById('nav').classList.toggle('scrolled',scrollY>8),{{passive:true}});
b.onclick=()=>set(L==='ar'?'en':'ar');try{{if(localStorage.getItem('nori-lang')==='en')set('en')}}catch{{}}}}
</script>
</body>
</html>
'''
page=page.replace('.tool h3{','.tool h2{')
open(T+'/index.html','w').write(page)
