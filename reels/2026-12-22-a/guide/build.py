# keyword guides: «لوحة» (22 Dec) · «علامات» (24 Dec) · «مراية» (26 Dec) — same style as the «فراغ» guide
import os
from playwright.sync_api import sync_playwright as S
css='''
@font-face{font-family:Plex;font-weight:400;src:url(../../2026-12-20-a/src/fonts/IBMPlexSansArabic-Regular.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(../../2026-12-20-a/src/fonts/IBMPlexSansArabic-SemiBold.ttf)}@font-face{font-family:Plex;font-weight:700;src:url(../../2026-12-20-a/src/fonts/IBMPlexSansArabic-Bold.ttf)}
@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{background:#0C0C0E;color:#F2EEE6;font-family:Plex;-webkit-print-color-adjust:exact}
.pg{width:1080px;height:1350px;padding:80px 88px 0;position:relative;overflow:hidden;break-after:page;background:#0C0C0E}.pg:last-child{break-after:auto}
.top,.foot{display:flex;justify-content:space-between;font-size:24px;color:#9C9890}.top b{color:#E6B84C}.foot{position:absolute;bottom:52px;left:88px;right:88px}
em{font-style:normal;color:#E6B84C}h1{font-size:112px;line-height:1.24;margin-top:52px}h2{font-size:72px;line-height:1.3;margin-top:44px}h3{font-size:36px;line-height:1.4}
.lead{font-size:33px;line-height:1.6;color:#BDB8AE;margin-top:14px}.note{font-size:27px;line-height:1.7;color:#A8A49B;margin-top:28px}
.hero{display:flex;justify-content:center;margin-top:60px}
ol{list-style:none;counter-reset:a;margin-top:18px}li{counter-increment:a;padding:18px 0 20px;border-bottom:2px solid #303036}li:last-child{border:0}li p{font-size:29px;line-height:1.6;color:#BDB8AE;margin-right:44px}li h3:before{content:counter(a);color:#E6B84C;margin-left:22px}
.pr{direction:ltr;text-align:left;background:#17171B;border:2px solid #303036;border-radius:18px;padding:30px 34px;font-size:27px;line-height:1.55;margin-top:26px;color:#F2EEE6}.pr em{font-weight:600}
.t{width:100%;border-collapse:collapse;margin-top:28px}.t th{font-size:26px;font-weight:600;color:#E6B84C;text-align:right;padding:0 0 14px 16px}.t td{border-top:2px solid #303036;padding:19px 0 19px 16px;font-size:29px;line-height:1.45;vertical-align:middle}.t .g{font-size:60px;font-weight:700;color:#E6B84C;line-height:1;width:120px}
.t .l{color:#BDB8AE}
k{display:inline-block;direction:ltr;unicode-bidi:isolate;background:#F2EEE6;color:#0C0C0E;border-radius:9px;padding:2px 14px;font-weight:600;font-size:26px;white-space:nowrap}
.en{direction:ltr;unicode-bidi:isolate;display:inline-block;color:#F2EEE6}
.ck h3{font-size:40px;color:#E6B84C}.big{font-size:150px;font-weight:700;color:#E6B84C;line-height:1}.ck{margin-top:30px}.ck p{font-size:31px;line-height:1.65;color:#D5D0C6;margin-top:12px}
.box{border:2px solid #303036;border-radius:18px;padding:24px 34px;margin-top:20px}.box h3{color:#E6B84C}.box p{font-size:29px;line-height:1.65;color:#D5D0C6;margin-top:8px}
.end{margin-top:34px}.end h3{font-size:40px;color:#E6B84C}.end p{font-size:29px;line-height:1.7;color:#BDB8AE}
'''
def make(name,head,pages):
    H=''.join(f'<section class="pg"><div class="top"><b>نوري | NORI</b><span>{head}</span></div>{b}<div class="foot"><span dir="ltr">@nori.dsgn</span><span>{i+1}</span></div></section>' for i,b in enumerate(pages))
    f=name.replace(' ','-')+'.html'
    open(f,'w').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{name}</title><style>{css}</style></head><body>{H}</body></html>')
    return f,name
end=lambda t:f'<div class="end"><h3>{t}</h3><p>وإذا طبقته، منشن <bdi dir="ltr">@nori.dsgn</bdi> بالستوري وأشوف شغلك.</p></div>'
en=lambda s:f'<span class="en">{s}</span>'
D=[]
# ---------- لوحة
cols=['#2A2622','#E6B84C','#7A6A4A','#C9AE84','#17171B','#4A4238','#8C7A62','#3A332A','#F2EEE6']
grid='<svg width="560" height="560" viewBox="0 0 560 560">'+''.join(f'<rect x="{(i%3)*192}" y="{(i//3)*192}" width="176" height="176" rx="18" fill="{c}" stroke="#303036" stroke-width="2"/>' for i,c in enumerate(cols))+'</svg>'
A='''Create one square mood board: a clean 3×3 grid of 9 photos with thin, equal gaps. Brand: <em>[BRAND NAME]</em>, <em>[WHAT IT SELLS]</em>. Feeling: <em>[FEELING]</em>. Main colors: <em>[COLOR 1]</em> and <em>[COLOR 2]</em>. All 9 photos share the same light, the same color grading and the same mood, as if shot on one day by one photographer.<br><br>Photos: 1) the product alone, 2) close-up of a material or texture, 3) a hand using the product, no face, 4) the place where it is sold, 5) packaging without any writing, 6) a detail of light and shadow, 7) ingredients or raw materials, 8) a wide calm scene, 9) a flat surface in the main color.<br><br>Realistic photography. No text, no letters, no logos, no watermarks.'''
B='''Look at this mood board. Give me: 1) the 3 main colors as HEX codes, one dark, one light and one accent, and where to use each one, 2) one type style that fits this mood, for Arabic and for English, with 2 free font suggestions, 3) the mood in 3 words.'''
C='''Keep the same grid, light and colors. Replace only photo number <em>[NUMBER]</em> with <em>[NEW IDEA]</em>. Do not change the other 8 photos. No text, no logos.'''
feel=[('فخم وهادي','quiet luxury, dark and minimal','deep black','warm gold'),('طبيعي ودافي','natural, warm and handmade','sand beige','olive green'),('شبابي ومليان طاقة','young, bold and playful','bright orange','electric blue'),('نظيف وعصري','clean, modern and airy','soft white','cool grey'),('تراثي بلمسة يديدة','heritage with a modern touch','burgundy','cream')]
D.append(('برومبتات لوحة الجو','لوحة الجو',[
 f'<h1>برومبتات<br><em>لوحة الجو</em></h1><p class="lead">انسخ، غيّر اللي بين القوسين، وورّ العميل الجو قبل لا تبدي.</p><div class="hero">{grid}</div>',
 '<h2>شلون <em>تستخدمها</em></h2><ol><li><h3>عبّ الفراغات</h3><p>كل شي بين القوسين [ ] تغيّره: اسم البراند، شنو يبيع، الإحساس، ولونين. إذا محتار بالإحساس، خذ وصف جاهز من صفحة 4.</p></li><li><h3>الصقه بأداة الصور اللي تستخدمها</h3><p>مثل Gemini أو ChatGPT. إذا عندك صورة المنتج، ارفعها معاه.</p></li><li><h3>سوّ لوحتين مختلفتين، مو وحدة</h3><p>العميل يقارن أسهل من إنه يوصف.</p></li><li><h3>طلّع الألوان والخط</h3><p>ببرومبت 2. تأكد من الألوان بالقطّارة <k>I</k> بالفوتوشوب، لأن الأداة ممكن تغلط بالكود.</p></li><li><h3>خذ الموافقة مكتوبة</h3><p>النص جاهز بآخر صفحة.</p></li></ol>',
 f'<h2>برومبت 1: <em>اللوحة كاملة</em></h2><p class="lead">يطلع لك 9 صور بنفس الإحساس.</p><div class="pr">{A}</div><p class="note">اكتب اسم البراند عشان يفهم الجو بس. البرومبت يمنع أي كتابة داخل الصور.</p>',
 '<h2>5 أحاسيس <em>جاهزة</em></h2><p class="lead">انسخها مكان الإحساس واللونين ببرومبت 1.</p><table class="t">'+''.join(f'<tr><td style="width:330px"><b>{a}</b></td><td class="l" dir="ltr" style="text-align:left">{b}<br><em>{c}</em> + <em>{d}</em></td></tr>' for a,b,c,d in feel)+'</table><p class="note">الألوان بداية بس. إذا البراند عنده ألوانه، حطها مكانها.</p>',
 f'<h2>بعد <em>ما تطلع اللوحة</em></h2><h3 style="margin-top:24px">برومبت 2: طلّع 3 ألوان وخط</h3><div class="pr" style="margin-top:14px">{B}</div><h3 style="margin-top:34px">برومبت 3: غيّر صورة وحدة بس</h3><div class="pr" style="margin-top:14px">{C}</div><p class="note">إذا غيّر باقي الصور، قص الصورة اليديدة وركّبها بمكانها بالفوتوشوب.</p>',
 '<h2>رسالة <em>العميل</em></h2><p class="lead">أرسلها مع اللوحة وانسخها مثل ما هي.</p><div class="box"><p>هلا، هذي لوحة الجو حق المشروع. مو التصميم النهائي، بس الإحساس والألوان اللي بنمشي عليهم.<br><br>1. أي لوحة أقرب لك؟<br>2. فيه صورة ما تشبه البراند؟ قول لي رقمها.<br>3. إذا كل شي تمام، رد بكلمة «موافق» وأبدي.</p></div><div class="box"><h3>وإذا طلب شي بعيد عن الجو</h3><p>«هذا يختلف عن اللوحة اللي وافقنا عليها. تبي نغيّر الجو كله، ولا نخليه ونعدل التفصيلة بس؟»</p></div>'+end('جرّبها بمشروعك الجاي')]))
# ---------- علامات
hero='<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:26px;width:100%">'+''.join(f'<div style="background:#F2EEE6;color:#0C0C0E;border-radius:22px;height:420px;display:flex;align-items:center;justify-content:center;font-size:200px;font-weight:700;line-height:1">{c}</div>' for c in ['،','؟','«»'])+'</div>'
def row(g,n,w,m,p):return f'<tr><td class="g">{g}</td><td style="width:180px">{n}</td><td>{w}</td><td>{m}</td><td class="l" style="font-size:25px">{p}</td></tr>'
D.append(('جدول علامات الترقيم العربي','علامات الترقيم',[
 f'<h1>علامات<br><em>الترقيم العربي</em></h1><p class="lead">كل علامة، وشلون تكتبها بالكيبورد والتلفون، ووين تنحط.</p><div class="hero">{hero}</div>',
 '<h2>اللي على <em>الكيبورد العربي</em></h2><p class="lead">حوّل اللغة عربي أول. الأزرار على كيبورد ويندوز العربي (101).</p><table class="t"><tr><th>العلامة</th><th>اسمها</th><th>الزر</th><th>متى</th></tr>'
 +''.join(f'<tr><td class="g">{g}</td><td>{n}</td><td><k>{k}</k></td><td class="l">{u}</td></tr>' for g,n,k,u in [('،','فاصلة','Shift + K','بين الجمل القصيرة والأشياء'),('؛','فاصلة منقوطة','Shift + P','قبل السبب أو الشرح'),('؟','استفهام','Shift + /','آخر السؤال'),(':','نقطتين','Shift + ;','قبل قائمة أو كلام منقول'),('.','نقطة','Shift + .','آخر الجملة'),('!','تعجب','Shift + 1','وحدة تكفي'),('ـــ','كشيدة','Shift + J','تمديد الحرف، مو شرطة')])
 +'</table><p class="note">الحروف بالإنجليزي هني هي مكان الزر بس. بالماك ترتيب الكيبورد العربي ممكن يختلف: افتح Keyboard Viewer وشوف مكانها.</p>',
 '<h2>اللي <em>مو على الكيبورد</em></h2><p class="lead">بويندوز: اضغط <k>Alt</k> واكتب الرقم من لوحة الأرقام اليمين.</p><table class="t"><tr><th>العلامة</th><th>اسمها</th><th>ويندوز</th><th>ماك (كيبورد إنجليزي)</th></tr>'
 +''.join(f'<tr><td class="g" style="font-size:52px">{g}</td><td>{n}</td><td><k>{w}</k></td><td><k>{m}</k></td></tr>' for g,n,w,m in [('<bdi dir="rtl">«</bdi>','فتح التنصيص','Alt + 0171','Option + \\'),('<bdi dir="rtl">»</bdi>','سكّر التنصيص','Alt + 0187','Option + Shift + \\'),('…','ثلاث نقاط','Alt + 0133','Option + ;'),('–','شرطة','Alt + 0150','Option + -')])
 +'</table><div class="box"><h3>ما عندك لوحة أرقام؟</h3><p>بويندوز اضغط <k>Win + .</k> وادخل على الرموز. أو انسخ العلامات من ملف «انسخ العلامات» اللي مع هالدليل.</p></div><div class="box"><h3>بالتلفون</h3><p>كيبورد عربي، وبعدين <k>123</k>. والقوسين « » تلقاهم إذا ضغطت مطوّل على علامة التنصيص.</p></div>',
 '<h2>وين <em>تنحط</em></h2><ol><li><h3>لاصقة باللي قبلها، ومسافة بعدها</h3><p>صح: قهوة، شاي، كيك. &nbsp; غلط: قهوة ،شاي ،كيك.</p></li><li><h3>القوسين لاصقين بالكلمة</h3><p>صح: «فنجان». &nbsp; غلط: « فنجان ».</p></li><li><h3>علامة وحدة تكفي</h3><p>سؤال واحد = ؟ وحدة. مو ؟؟؟ ولا !!!</p></li><li><h3>العنوان الكبير بدون نقطة</h3><p>النقطة للفقرات. بالعنوان تاخذ مكان وتبين غلطة.</p></li><li><h3>الكلام الإنجليزي بعلاماته</h3><p>جملة إنجليزية كاملة تاخذ , و ? الإنجليزية. الغلط هو الخلط بنفس الجملة.</p></li></ol>',
 f'<h2>صيدها <em>بالفوتوشوب</em></h2><p class="lead">قبل لا تسلّم، دقيقة وحدة.</p><ol><li><h3>افتح البحث</h3><p>{en("Edit → Find and Replace Text")}</p></li><li><h3>فعّل البحث بكل الليرات</h3><p>علّم على {en("Search All Layers")}، وتأكد إن لير النص مو مقفول.</p></li><li><h3>دوّر على الإنجليزي وبدّله</h3><p><k>,</k> بدّلها بـ ، &nbsp;&nbsp; <k>?</k> بدّلها بـ ؟ &nbsp;&nbsp; <k>"</k> بدّلها بـ « أو »</p></li><li><h3>وحدة وحدة، مو كلها مرة وحدة</h3><p>عشان ما تخرب الأرقام مثل 1,250 والجمل الإنجليزية.</p></li><li><h3>العلامة طلعت بالجهة الغلط؟</h3><p>من لوحة {en("Paragraph")} خل اتجاه الفقرة من اليمين لليسار.</p></li></ol>'+end('احفظه للمنيو الجاي')]))
# ---------- مراية
def tree(x,s=1):return f'<g transform="translate({x} 60) scale({s} 1)"><rect width="330" height="410" rx="20" fill="#F2EEE6"/><circle cx="236" cy="110" r="58" fill="#E6B84C"/><rect x="176" y="210" width="120" height="20" rx="6" fill="#0C0C0E"/><rect x="206" y="246" width="90" height="12" rx="6" fill="#8C7A62"/><rect x="226" y="270" width="70" height="12" rx="6" fill="#8C7A62"/><rect x="176" y="330" width="120" height="44" rx="12" fill="#0C0C0E"/></g>'
flip=f'<svg width="860" height="530" viewBox="0 0 860 530">{tree(500)}{tree(360,-1)}<line x1="430" y1="20" x2="430" y2="510" stroke="#E6B84C" stroke-width="4" stroke-dasharray="14 12"/></svg>'
ck=lambda n,t,b:f'<div class="ck"><div style="display:flex;gap:30px;align-items:flex-start"><span class="big" style="font-size:110px;width:80px">{n}</span><div style="flex:1"><h3>{t}</h3>{b}</div></div></div>'
D.append(('5 فحوصات قبل التسليم','قبل التسليم',[
 f'<h1>5 فحوصات<br><em>قبل التسليم</em></h1><p class="lead">سريعة، ومع اختصاراتها بالفوتوشوب.</p><div class="hero">{flip}</div>',
 '<h2>الفحص <em>1 و 2</em></h2>'
 +ck(1,'اقلبه مثل المراية',f'<p>{en("Image → Image Rotation → Flip Canvas Horizontal")}</p><p><b>دوّر على:</b> جهة أثقل من الثانية، ميلان، وفراغ ما انتبهت له.</p><p><b>انتبه:</b> رجّعه قبل الحفظ، العربي ينقرا من اليمين.</p><p>بالنسخ اليديدة فيه {en("View → Flip Horizontal")}: يقلب العرض بس وما يغيّر الملف، فهو أأمن.</p>')
 +ck(2,'صغّره لحجم التلفون','<p><k>Ctrl + -</k> لين يصير التصميم بحجم شاشة تلفونك.</p><p><b>دوّر على:</b> شنو أول شي تشوفه؟ لازم يكون أهم شي. وإذا العنوان ما ينقرا، كبّره.</p><p><k>Ctrl + 0</k> يرجّعه بحجم الشاشة.</p>')
 +'<div class="box"><h3>سوّ للقلب اختصار</h3><p>ما له اختصار جاهز. افتح <k>Ctrl + Alt + Shift + K</k>، وادخل Image، وحط لـ Flip Canvas Horizontal اختصار فاضي يعجبك.</p></div>',
 '<h2>الفحص <em>3 و 4 و 5</em></h2>'
 +ck(3,'شيل اللون',f'<p>حط لير {en("Black & White")} فوق الكل من {en("Layer → New Adjustment Layer")}.</p><p><b>دوّر على:</b> كلام ضاع بالخلفية. إذا ما ينقرا بالرمادي، التباين ضعيف. وبعدها امسح اللير.</p>')
 +ck(4,'شيك الهوامش',f'<p><k>Ctrl + ;</k> يبين الخطوط ويخفيها، و<k>Ctrl + R</k> للمسطرة. والهوامش من {en("View → Guides → New Guide Layout")}.</p><p><b>دوّر على:</b> عنصر طالع من الهامش، أو مسافتين المفروض متساوين.</p>')
 +ck(5,'اقرا كل كلمة','<p><k>Ctrl + 1</k> يفتحه 100%. اقرا الكلام بصوت، ومن الآخر للأول.</p><p><b>دوّر على:</b> رقم التلفون، التاريخ، السعر، واسم البراند. قارنهم مع رسالة العميل، مو من ذاكرتك.</p>'),
 '<h2>كل <em>الاختصارات</em></h2><table class="t"><tr><th>شنو يسوي</th><th>ويندوز</th><th>ماك</th></tr>'
 +''.join(f'<tr><td>{a}</td><td><k>{b}</k></td><td><k>{c}</k></td></tr>' for a,b,c in [('صغّر العرض','Ctrl + -','Cmd + -'),('بحجم الشاشة','Ctrl + 0','Cmd + 0'),('الحجم الحقيقي 100%','Ctrl + 1','Cmd + 1'),('المسطرة','Ctrl + R','Cmd + R'),('الخطوط','Ctrl + ;','Cmd + ;'),('تعديل الاختصارات','Ctrl + Alt + Shift + K','Cmd + Opt + Shift + K')])
 +'</table><div class="box"><h3>آخر نظرة قبل ترسل</h3><p>رجّعت التصميم من القلب؟ مسحت لير الرمادي؟ المقاس صح؟ حفظت نسخة PSD؟</p></div>'+end('جرّبها بالتصميم الجاي')]))
import re,html
raw=lambda s:re.sub('<[^>]+>','',s.replace('<br>','\n'))
open('انسخ البرومبتات.txt','w',encoding='utf-8-sig').write(f'برومبتات لوحة الجو · @nori.dsgn\nغيّر كل شي بين [ ]\n\n===== 1) اللوحة كاملة =====\n{raw(A)}\n\n===== 2) 3 ألوان وخط =====\n{raw(B)}\n\n===== 3) غيّر صورة وحدة =====\n{raw(C)}\n\n===== أحاسيس جاهزة =====\n'+'\n'.join(f'{a}\n{b} | {c} + {d}\n' for a,b,c,d in feel))
open('انسخ العلامات.txt','w',encoding='utf-8-sig').write('علامات الترقيم العربي · @nori.dsgn\nانسخ العلامة اللي تبيها\n\nفاصلة\n،\n\nفاصلة منقوطة\n؛\n\nاستفهام\n؟\n\nتنصيص (اكتب كلامك بالنص)\n«»\n\nثلاث نقاط\n…\n\nشرطة\n–\n')
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for i,d in enumerate(D):
        f,n=make(*d);q=b.new_page(viewport=dict(width=1080,height=1350));q.goto('file://'+os.path.abspath(f));q.evaluate('document.fonts.ready');q.wait_for_timeout(400)
        q.pdf(path=n+'.pdf',width='1080px',height='1350px',print_background=True)
        for j,e in enumerate(q.query_selector_all('.pg')):e.screenshot(path=f'/tmp/p{i}{j}.png')
        print(n,q.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const f=p.querySelector('.foot').getBoundingClientRect().top;return Math.round(f-Math.max(...[...p.children].filter(c=>!c.classList.contains('foot')).map(c=>c.getBoundingClientRect().bottom)))})"))
