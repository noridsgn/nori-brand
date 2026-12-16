import os,subprocess
from playwright.sync_api import sync_playwright as S
N=0;P=[]
def pg(b,c=""):
    global N;N+=1
    P.append(f'<section class="pg {c}"><div class="top"><b>نوري | NORI</b><span>قص الشعر</span></div>{b}<div class="foot"><span dir="ltr">@nori.dsgn</span><span>{N}</span></div></section>')

duo='<div class="duo"><figure><img src="../src/img/g-pen.jpg"><figcaption class="bad">بالقلم · ربع ساعة</figcaption></figure><figure><img src="../src/img/g-subject.jpg"><figcaption>بالضغطات · ثواني</figcaption></figure></div>'
pg(f'<h1>الشعر<br><em>بـ 3 ضغطات</em></h1><p class="lead">الخطوات بالترتيب، مع الإعدادات، ومتى ترجع تصلح بإيدك.</p>{duo}',"cover")
def st(n,a,b,c):return f'<div class="st"><i>{n}</i><div><h3>{a}</h3><p>{b}</p><code dir="ltr">{c}</code></div></div>'
pg('<h2>الضغطات <em>بالترتيب</em></h2><p class="lead">على صورة مفتوحة، والطبقة مختارة.</p><div class="sts">'
 +st(1,'اختار الشخص','الفوتوشوب يلقى الشخص بروحه ويحدده كله.','Select › Subject')
 +st(2,'افتح نافذة التحديد','هني تصلّح الأطراف، والشعر أولها.','Select › Select and Mask…   Ctrl+Alt+R  /  ⌥⌘R')
 +st(3,'اضغط زر الشعر','زر فوق بالنافذة، يمر على الشعر كله ويرجّع الشعرات اللي طارت.','Refine Hair')
 +'</div><div class="box"><h3>وقبل لا تضغط OK</h3><p>تحت بـ Output Settings فعّل الخيار اللي يشيل لون الخلفية من أطراف الشعر، وطلّعها طبقة مع ماسك.</p><code dir="ltr">Decontaminate Colors ✓ · Output To: New Layer with Layer Mask</code></div>')
def r(a,b,c):return f'<div class="row"><h3>{a}</h3><p>{b}</p><span dir="ltr">{c}</span></div>'
pg('<h2>الإعدادات <em>اللي تفرق</em></h2><div class="rows">'
 +r('التحديد','إذا تشوف خيار Cloud جنب الزر، اختاره. أبطأ شوي، بس أدق بالشعر.','Select Subject › Cloud (Detailed Results)')
 +r('العرض','شوف الشعر على أسود وعلى أبيض. الهالة تبين على واحد منهم.','View: On Black  ·  On White')
 +r('تنظيف اللون','من 50 لين 100. زيده لين تختفي الهالة، ولا تبالغ.','Decontaminate Colors: 50–100%')
 +r('الطبقة','لا تقص الصورة نفسها. الماسك يخليك ترجع تصلح أي وقت.','New Layer with Layer Mask')
 +'</div>')
def z(img,a,b):return f'<div class="zz"><img src="../src/img/{img}"><div><h3>{a}</h3><p>{b}</p></div></div>'
pg('<h2>متى تصلح <em>بإيدك؟</em></h2><p class="lead">الضغطات تخلّص أغلب الشغل. هذي الحالات اللي تحتاج لمستك:</p><div class="rows">'
 +r('شعرات ناقصة','بنفس النافذة، امسح عليها بفرشة الأطراف.','Refine Edge Brush   R')
 +r('خلفية تشبه الشعر','الأداة تتلخبط. صلّح على الماسك بفرشة ناعمة، أبيض يرجّع وأسود يشيل.','Layer Mask · Soft Brush')
 +r('هالة باقية','حط الشخص على الخلفية اليديدة أول، وبعدين قرر. أحياناً تختفي بروحها.','Preview on the final background')
 +'</div><div class="duo z2"><figure><img src="../src/img/z-pen.jpg"><figcaption class="bad">قص بالقلم</figcaption></figure><figure><img src="../src/img/z-subject.jpg"><figcaption>بعد الضغطات</figcaption></figure></div>')
pg('<h2>قبل لا <em>تسلّم</em></h2><div class="ck">'+''.join(f'<p><i></i>{x}</p>' for x in('قرّبت 200% على الشعر وشفت الأطراف؟','شيكت على أسود وعلى أبيض؟','ما في لون الخلفية القديمة على أطراف الشعر؟','الشخص بطبقة مع ماسك، مو مقصوص؟','الضو على الشخص يمشي مع الخلفية اليديدة؟'))+'</div><div class="end"><h3>جرّبها على صورة عندك اليوم</h3><p>وتابعنا، كل يوم فكرة تصميم يديدة.</p><p class="sm">الصور بالدليل رسمناها للتوضيح.</p></div>')
css='''
@font-face{font-family:Plex;font-weight:400;src:url(../src/fonts/IBMPlexSansArabic-Regular.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(../src/fonts/IBMPlexSansArabic-SemiBold.ttf)}@font-face{font-family:Plex;font-weight:700;src:url(../src/fonts/IBMPlexSansArabic-Bold.ttf)}

@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{background:#0C0C0E;color:#F2EEE6;font-family:Plex;-webkit-print-color-adjust:exact}
.pg{width:1080px;height:1350px;padding:80px 88px 0;position:relative;overflow:hidden;break-after:page;background:#0C0C0E}.pg:last-child{break-after:auto}
.top,.foot{display:flex;justify-content:space-between;font-size:24px;color:#9C9890}.top b{color:#E6B84C}.foot{position:absolute;bottom:52px;left:88px;right:88px}
em{font-style:normal;color:#E6B84C}h1{font-size:124px;line-height:1.22;margin-top:56px}h2{font-size:82px;line-height:1.3;margin-top:52px}h3{font-size:37px;line-height:1.4}
.lead{font-size:34px;line-height:1.6;color:#BDB8AE;margin-top:16px}.note{font-size:29px;line-height:1.7;color:#A8A49B;margin-top:36px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:52px;align-items:start}
.post{position:relative;aspect-ratio:3/4;border-radius:14px;overflow:hidden;color:#F6E7CF;container-type:inline-size}.post img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sp{position:absolute;left:9cqw;right:9cqw;top:12cqw;height:43cqw;border:4px dashed #FFE3A3;border-radius:12px;background:#ffe3a31a}
.lg,.ti,.su{position:absolute;right:9cqw;font-family:Brand}.lg{top:8cqw;font-weight:700;font-size:8cqw;line-height:1.2}.ti{top:18.5cqw;font-weight:700;font-size:18cqw;line-height:1.14}.su{top:61cqw;font-weight:500;font-size:6.6cqw;color:#F3D3B0}
.code{margin-top:36px;background:#F2EEE6;color:#0C0C0E;border-radius:22px;padding:44px 48px;font-size:29.5px;line-height:1.6;text-align:left}.code b{background:#E6B84C;border-radius:8px;padding:2px 10px;box-decoration-break:clone;-webkit-box-decoration-break:clone;font-weight:600}
.rows{margin-top:34px}.row{display:grid;grid-template-columns:210px 1fr;padding:22px 0;border-top:2px solid #303036;align-items:baseline}.row p{font-size:32px;color:#BDB8AE}.row span{grid-column:2;color:#E6B84C;font-size:29px;text-align:right;margin-top:4px}
.t h2{margin-top:26px}.t .lead{margin-top:4px}.zs{margin-top:20px}.z{display:grid;grid-template-columns:176px 1fr;gap:36px;align-items:center;height:176px;border-top:2px solid #303036}.z h3{font-size:34px}.z p{font-size:27px;color:#BDB8AE;line-height:1.5}.z code{font-family:Plex;font-size:24px;color:#E6B84C;display:block;text-align:right;margin-top:2px}
.fr{position:relative;background:#26262B;border-radius:8px;height:148px;width:111px;margin:0 auto}.fr i{position:absolute;border:3px dashed #E6B84C;background:#e6b84c26;border-radius:5px}.fr u{position:absolute;background:#8d897f;border-radius:6px}
.a i{inset:10px 10px 74px}.a u{left:36px;right:36px;bottom:12px;height:44px}.b i{top:10px;right:10px;width:58px;height:56px}.b u{left:10px;bottom:10px;width:66px;height:66px;border-radius:50%}.c i{inset:10px 10px 48px}.c u{left:0;right:0;bottom:0;height:36px;border-radius:0 0 8px 8px}.d{width:172px!important;height:97px!important}.d i{right:9px;top:9px;bottom:9px;width:76px}.d u{left:18px;top:26px;width:46px;height:46px}.e{width:83px!important}.e i{left:8px;right:8px;top:30px;height:26px}.e u{left:22px;right:22px;top:64px;height:44px}
.k{grid-template-columns:450px 1fr;margin-top:38px;gap:44px}ol{list-style:none;counter-reset:a}li{counter-increment:a;padding:16px 0 20px;border-bottom:2px solid #303036}li:last-child{border:0}li p{font-size:29px;line-height:1.55;color:#BDB8AE}li h3:before{content:counter(a);color:#E6B84C;margin-left:18px}
.g:after{content:"";position:absolute;top:0;bottom:0;right:calc(9cqw - 2px);width:3px;background:#FFD77A}
.ck{margin-top:30px}.ck p{display:flex;gap:26px;align-items:center;height:104px;border-bottom:2px solid #303036;font-size:33px}.ck i{width:42px;height:42px;border:3px solid #E6B84C;border-radius:9px;flex:none}
.end{margin-top:50px}.end h3{font-size:44px;color:#E6B84C}.end p{font-size:31px;line-height:1.7;color:#BDB8AE}.end .sm{font-size:25px;color:#8f8b83;margin-top:8px}

figure{position:relative;border-radius:16px;overflow:hidden;border:2px solid #303036}figure img{display:block;width:100%}figcaption{position:absolute;bottom:18px;right:18px;background:#E6B84C;color:#0C0C0E;font-weight:700;font-size:26px;padding:6px 20px;border-radius:30px}figcaption.bad{background:#1c1b1e;color:#FF6B5E}
.sts{margin-top:30px}.st{display:grid;grid-template-columns:86px 1fr;gap:28px;padding:24px 0;border-top:2px solid #303036}.st i{font-style:normal;width:76px;height:76px;border-radius:50%;background:#E6B84C;color:#0C0C0E;font-weight:700;font-size:40px;display:grid;place-items:center}.st p{font-size:30px;line-height:1.55;color:#BDB8AE}.st code,.box code{font-family:Plex;display:block;color:#E6B84C;font-size:26px;text-align:right;margin-top:6px}
.box{margin-top:26px;border:2px solid #E6B84C;border-radius:22px;padding:28px 34px}.box p{font-size:29px;line-height:1.6;color:#BDB8AE}
.z2{margin-top:30px}.z2 figure img{height:300px;object-fit:cover}
'''
open('guide.html','w').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>قص الشعر</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=b.new_page(viewport=dict(width=1080,height=1350));q.goto('file://'+os.path.abspath('guide.html'));q.evaluate('document.fonts.ready');q.wait_for_timeout(500)
    q.pdf(path='دليل-قص-الشعر.pdf',width='1080px',height='1350px',print_background=True)
    for i,e in enumerate(q.query_selector_all('.pg')):e.screenshot(path=f'p{i+1}.jpg',type='jpeg',quality=92)
    print(q.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const f=p.querySelector('.foot').getBoundingClientRect().top;return Math.round(f-Math.max(...[...p.children].filter(c=>!c.classList.contains('foot')).map(c=>c.getBoundingClientRect().bottom)))})"));b.close()
