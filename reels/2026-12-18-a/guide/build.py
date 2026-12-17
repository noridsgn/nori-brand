import os,subprocess
from playwright.sync_api import sync_playwright as S
N=0;P=[]
def pg(b,c=""):
    global N;N+=1
    P.append(f'<section class="pg {c}"><div class="top"><b>نوري | NORI</b><span>قفل التعديلات</span></div>{b}<div class="foot"><span dir="ltr">@nori.dsgn</span><span>{N}</span></div></section>')
I='../src/img/'
def li(*a):return ''.join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h,t in a)
pg(f'<h1>العميل<br><em>مو غلطان</em></h1><p class="lead">قالب تعرض فيه القديم واليديد ينب بعض، والأسئلة اللي تقفل التعديلات.</p><div class="pair"><div><img src="{I}v0.jpg"><span>القديم</span></div><div class="n"><img src="{I}v2.jpg"><span>اليديد</span></div></div>',"cover")
pg('<h2>قبل لا <em>تعدّل</em></h2><p class="lead">5 أسئلة تطلّع لك السبب، مو الحل الجاهز.</p><ol class="q">'+li(('شنو اللي مو مريحك بالتصميم؟','أهم سؤال. جوابه مشكلة تقدر تحلها، مو أمر تنفذه.'),('وين راحت عينك أول شي؟','إذا مو العنوان، المشكلة بالترتيب.'),('شنو لازم ينفهم من أول نظرة؟','تعرف منو البطل، وشنو يصغر عشانه.'),('وين بينعرض؟','تلفون، لوحة، أو مطبوع. المقاس يغيّر القرار.'),('شنو عاجبك وما تبيني ألمسه؟','عشان ما تصلح شي وتخرب شي ثاني.'))+'</ol>')
def tr(a,b,c):return f'<div class="tr"><b>«{a}»</b><p class="m">{b}</p><p>{c}</p></div>'
pg('<h2>قاله <em>ولا قصده؟</em></h2><div class="tb"><div class="tr th"><p>اللي قاله</p><p>يمكن يقصد</p><p>جرّب قبل لا تنفذ حرفياً</p></div>'+tr('كبّر اللوقو','البراند مو مبيّن','لون البراند على مساحة أكبر، فراغ حول اللوقو، أو نقشة من الشعار')+tr('أحسه فاضي','ما في بطل واضح','كبّر أهم عنصر، وخل الفراغ يخدمه بدال ما تعبيه')+tr('مو فخم','فيه زحمة','خط واحد، ألوان أقل، ومسافات أوسع')+tr('غيّر الخط','العنوان ما ينقرا بسرعة','جرّب وزن أثقل وحجم أكبر بنفس الخط أول')+tr('خله يشد أكثر','كل شي بنفس القوة','فرق أوضح بالحجم واللون بين العنوان والباقي')+'</div><p class="note">كلمة «يمكن» مهمة: اسأله وتأكد قبل لا تفتح الفوتوشوب.</p>')
pg('<h2>القالب <em>ينب بعض</em></h2><p class="lead">الملف: «قالب-القديم-واليديد» للفوتوشوب، <bdi dir="ltr">1920×1080</bdi>.</p><img class="tpl" src="template/template-example.png"><ol class="st">'+li(('الصق كل تصميم فوق مكانه','واضغط <bdi dir="ltr">Ctrl + Alt + G</bdi> عشان ياخذ شكل المربع. نفس الحجم للاثنين.'),('اكتب فوق النقطة اللي انحلّت','جملة وحدة. هذا اللي تبيه يشوفه.'),('امسح طبقتين التلميح وارسل صورة وحدة','مو صورتين ورا بعض، عشان يشوف الفرق بعينه.'))+'</ol>',"t")
pg('<h2>الأسئلة اللي <em>تقفلها</em></h2><p class="lead">انسخها مثل ما هي، وبدّل اللي بين القوسين.</p><p class="ml">مع صورة القديم واليديد</p><div class="msg">هلا (الاسم)، هذا القديم واليديد ينب بعض. كنت قايل إن (البراند مو مبيّن). الحين انحلّت هالنقطة؟</div><p class="ml">إذا قال: إي، بس…</p><div class="msg">تمام. شنو اللي باقي مو مريحك؟ اكتب لي كل الملاحظات برسالة وحدة، وأعدلهم مع بعض.</div><p class="ml">إذا قال: حلو</p><div class="msg">حلو. أعتمد اليديد وأجهز الملفات النهائية؟ بعد اعتمادك، أي تغيير نعتبره تعديل يديد.</div>')
pg('<h2>قبل لا <em>ترسله</em></h2><div class="ck">'+''.join(f'<p><i></i>{x}</p>' for x in('سألته شنو اللي مو مريحه، وكتبت جوابه بكلامه؟','تعديلك يحل السبب، مو الكلمة بس؟','القديم واليديد بنفس الحجم وبصورة وحدة؟','مكتوب فوق النقطة اللي انحلّت؟','ما غيّرت شي كان عاجبه؟','رسالتك تنتهي بسؤال واحد واضح؟'))+'</div><div class="end"><h3>جرّبها بالتعديل الياي</h3><p>وتابعنا، كل يوم فكرة تصميم يديدة.</p><p class="sm">«ورقتين» براند وهمي، والصور سويناها للتوضيح.</p></div>')
css='''
@font-face{font-family:Plex;font-weight:400;src:url(../src/fonts/IBMPlexSansArabic-Regular.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(../src/fonts/IBMPlexSansArabic-SemiBold.ttf)}@font-face{font-family:Plex;font-weight:700;src:url(../src/fonts/IBMPlexSansArabic-Bold.ttf)}
@font-face{font-family:Brand;font-weight:700;src:url(../src/fonts/reem-kufi-arabic-700-normal.woff2)}@font-face{font-family:Brand;font-weight:500;src:url(../src/fonts/reem-kufi-arabic-500-normal.woff2)}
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
.pair{display:grid;grid-template-columns:400px 400px;gap:36px;margin-top:48px}.pair img{width:100%;display:block;border-radius:14px}.pair span{display:block;text-align:center;font-size:32px;font-weight:600;color:#9C9890;margin-top:16px}.pair .n span{color:#E6B84C}
.tb{margin-top:26px}.tr{display:grid;grid-template-columns:250px 300px 1fr;gap:26px;padding:25px 0;border-top:2px solid #303036;align-items:start}.tr b{font-size:33px;line-height:1.45}.tr p{font-size:29px;line-height:1.55;color:#BDB8AE}.tr p.m{color:#F2EEE6}.th{padding:8px 0 12px;border:0}.th p{font-size:25px;color:#E6B84C!important}
.tpl{width:100%;display:block;border-radius:14px;margin-top:34px}.st{margin-top:22px}.st li{padding:13px 0 15px}
.q li{padding:20px 0 22px}.q li h3{font-size:39px}.q li p{font-size:29px}
.msg{margin-top:26px;background:#F2EEE6;color:#0C0C0E;border-radius:26px 26px 6px 26px;padding:28px 36px;font-size:31px;line-height:1.65}.ml{font-size:29px;font-weight:600;color:#E6B84C;margin-top:34px}
'''
open('guide.html','w').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>قفل التعديلات</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=b.new_page(viewport=dict(width=1080,height=1350));q.goto('file://'+os.path.abspath('guide.html'));q.evaluate('document.fonts.ready');q.wait_for_timeout(500)
    q.pdf(path='دليل-قفل-التعديلات.pdf',width='1080px',height='1350px',print_background=True)
    for i,e in enumerate(q.query_selector_all('.pg')):e.screenshot(path=f'../src/img/p{i+1}.jpg',type='jpeg',quality=92)
    print(q.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const f=p.querySelector('.foot').getBoundingClientRect().top;return Math.round(f-Math.max(...[...p.children].filter(c=>!c.classList.contains('foot')).map(c=>c.getBoundingClientRect().bottom)))})"));b.close()
