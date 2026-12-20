# keyword «فراغ»: 8 logos with negative space (described, not reproduced: they belong to their companies) + an exercise on your own brand name
import os,re
from playwright.sync_api import sync_playwright as S
N=0;P=[]
def pg(b,c=""):
    global N;N+=1
    P.append(f'<section class="pg {c}"><div class="top"><b>نوري | NORI</b><span>الفراغ السلبي</span></div>{b}<div class="foot"><span dir="ltr">@nori.dsgn</span><span>{N}</span></div></section>')
EW,ST,XW,XS,XH=.58,.2,.66,.24,.62;YB=XH*(XW-2*XS)/(2*(XW-XS))
eP=[(-EW,0),(0,0),(0,.2),(-EW+ST,.2),(-EW+ST,.42),(0,.42),(0,XH),(-EW+ST,XH),(-EW+ST,.8),(0,.8),(0,1),(-EW,1)]
xP=[(0,0),(XS,0),(XW/2,YB),(XW-XS,0),(XW,0),((XW+XS)/2,XH/2),(XW,XH),(XW-XS,XH),(XW/2,XH-YB),(XS,XH),(0,XH),((XW-XS)/2,XH/2)]
aP=[(-EW+ST,.2),(0,.2),(0,0),((XW-XS)/2,XH/2),(0,XH),(0,.42),(-EW+ST,.42)]
def poly(p,dx,fill,s=300):return '<polygon points="'+' '.join(f'{(x+dx+EW+.12)*s:.1f},{(1.1-y)*s:.1f}' for x,y in p)+f'" fill="{fill}"/>'
def mark(gap=0,arrow=None,w=440):
    W=(EW+XW+.24+gap)*300;H=1.2*300
    return f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{w}" style="background:#F2EEE6;border-radius:18px">'+poly(eP,0,'#0C0C0E')+poly(xP,gap,'#0C0C0E')+(poly(aP,0,arrow) if arrow else '')+'</svg>'
pg(f'<h1>8 لوقوات<br><em>بالفراغ السلبي</em></h1><p class="lead">شنو المخفي بكل واحد، وليش يشتغل. وبالآخر تمرين تسويه على اسم براندك.</p><div class="hero">{mark(0,"#E6B84C",620)}</div><p class="note c">الحرفين رسمناهم احنا للتوضيح. السهم ما انرسم: هو الفراغ اللي بينهم.</p>',"cover")
pg(f'<h2>شنو <em>الفراغ السلبي؟</em></h2><p class="lead">المسافة بين الأشكال تصير شكل ثاني.</p><div class="duo"><div class="cap">{mark(.34,None,420)}<p>الحرفين بعاد: فراغ عادي</p></div><div class="cap">{mark(0,"#E6B84C",420)}<p>الحرفين متلاصقين: طلع <em>سهم</em></p></div></div><h3 class="mt">الشكل المخفي ينفع إذا:</h3><ol><li><h3>له معنى للبراند</h3><p>سهم لشركة توصيل. مو أي شكل يطلع بالصدفة.</p></li><li><h3>يزيد اللوقو، ما يعقّده</h3><p>اللي ما ينتبه يشوف لوقو نظيف، واللي ينتبه ما ينساه.</p></li><li><h3>يبين وهو صغير</h3><p>إذا اختفى بحجم أيقونة التلفون، ما يستاهل.</p></li></ol>')
def r(n,name,hid,why):return f'<div class="lg"><span class="n">{n}</span><div><h3><bdi dir="ltr">{name}</bdi></h3><p><b>المخفي:</b> {hid}</p><p><b>ليش يشتغل:</b> {why}</p></div></div>'
pg('<h2>اللوقوات <em>1 إلى 4</em></h2><p class="lead">دوّر على كل لوقو وشوفه بعينك وانت تقرا.</p><div class="lgs">'
 +r(1,'FedEx','سهم أبيض بين حرف <bdi dir="ltr">E</bdi> وحرف <bdi dir="ltr">x</bdi>.','السهم يعني توصيل وحركة لقدام، وهذا شغل الشركة.')
 +r(2,'Carrefour','حرف <bdi dir="ltr">C</bdi> أبيض بين السهم الأحمر والسهم الأزرق.','أول حرف من الاسم، والاسم معناه «تقاطع طرق»، والسهمين كل واحد صوب.')
 +r(3,'Toblerone','دب واقف داخل رسمة الجبل، باللوقو الكلاسيكي.','الدب رمز مدينة بيرن بسويسرا، اللي بدت منها الشوكولاتة.')
 +r(4,'Formula 1','رقم <bdi dir="ltr">1</bdi> بالفراغ بين حرف <bdi dir="ltr">F</bdi> الأسود وخطوط السرعة الحمرا (اللوقو القديم، لين 2017).','الرقم هو اسم السباق نفسه، والخطوط تعطي إحساس السرعة.')+'</div>')
pg('<h2>اللوقوات <em>5 إلى 8</em></h2><div class="lgs">'
 +r(5,'NBC','طاووس أبيض بالنص: جسمه هو الفراغ بين الريش الملوّن.','الطاووس رمز القناة من أيام ما بدا البث الملوّن.')
 +r(6,'WWF','الباندا: الأجزاء البيضا ما لها حدود مرسومة، وعينك تكمّلها.','أقل رسم ممكن، والشكل يوصل كامل.')
 +r(7,'Adobe','حرف <bdi dir="ltr">A</bdi> أبيض بين شكلين أحمر.','الحرف نفسه هو الفراغ، فاللوقو بسيط وينحفظ.')
 +r(8,'Pittsburgh Zoo','ويه غوريلا وويه لبوة بالفراغ اللي حول الشجرة.','حديقة حيوان كاملة بشكل واحد.')
 +'</div><p class="note">ما حطينا اللوقوات نفسها لأنها ملك شركاتها. اكتب الاسم بقوقل وشوفه: أول ما تشوف المخفي، ما ترجع تشوف اللوقو مثل أول.</p>')
pg('<h2>التمرين: <em>اسم براندك</em></h2><p class="lead">10 دقايق بالفوتوشوب.</p><ol class="ex"><li><h3>اكتب الاسم بخط عريض</h3><p>مرة بحروف كبيرة ومرة صغيرة، وبالعربي إذا له اسم عربي.</p></li><li><h3>قرّب الحروف لين تتلامس</h3><p>وطالع الفراغات اللي بينها، مو الحروف.</p></li><li><h3>اقلب الألوان</h3><p>أبيض على أسود. الفراغ يبين أوضح.</p></li><li><h3>دوّر على شكل له علاقة بالشغل</h3><p>سهم، ورقة، قطرة، بيت… شي يخص البراند.</p></li><li><h3>لقيت؟ عدّل حرفين بس</h3><p>وإذا ما لقيت، لا تجبره. اللوقو النظيف أحسن من شكل مخفي بالغصب.</p></li></ol><div class="end"><h3>جرّبه اليوم</h3><p>وإذا طلع معاك شي، منشن <bdi dir="ltr">@nori.dsgn</bdi> بالستوري ونشوف شغلك.</p></div>')
css='''
@font-face{font-family:Plex;font-weight:400;src:url(../src/fonts/IBMPlexSansArabic-Regular.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(../src/fonts/IBMPlexSansArabic-SemiBold.ttf)}@font-face{font-family:Plex;font-weight:700;src:url(../src/fonts/IBMPlexSansArabic-Bold.ttf)}
@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{background:#0C0C0E;color:#F2EEE6;font-family:Plex;-webkit-print-color-adjust:exact}
.pg{width:1080px;height:1350px;padding:80px 88px 0;position:relative;overflow:hidden;break-after:page;background:#0C0C0E}.pg:last-child{break-after:auto}
.top,.foot{display:flex;justify-content:space-between;font-size:24px;color:#9C9890}.top b{color:#E6B84C}.foot{position:absolute;bottom:52px;left:88px;right:88px}
em{font-style:normal;color:#E6B84C}h1{font-size:118px;line-height:1.22;margin-top:52px}h2{font-size:78px;line-height:1.3;margin-top:48px}h3{font-size:36px;line-height:1.4}
.lead{font-size:33px;line-height:1.6;color:#BDB8AE;margin-top:14px}.note{font-size:27px;line-height:1.7;color:#A8A49B;margin-top:30px}.c{text-align:center}
.hero{display:flex;justify-content:center;margin-top:64px}svg{display:block}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:36px;align-items:end}.cap{display:flex;flex-direction:column;align-items:center}.cap svg{height:190px;width:auto}.cap p{font-size:27px;color:#BDB8AE;margin-top:14px}
.mt{margin-top:40px;color:#E6B84C}
ol{list-style:none;counter-reset:a;margin-top:8px}li{counter-increment:a;padding:16px 0 18px;border-bottom:2px solid #303036}li:last-child{border:0}li p{font-size:28px;line-height:1.55;color:#BDB8AE;margin-right:44px}li h3:before{content:counter(a);color:#E6B84C;margin-left:22px}
.ex{margin-top:20px}.ex li{padding:15px 0 17px}
.lgs{margin-top:26px}.lg{display:grid;grid-template-columns:70px 1fr;gap:10px;padding:22px 0 24px;border-top:2px solid #303036}.lg .n{font-size:54px;font-weight:700;color:#E6B84C;line-height:1.1}.lg h3{font-size:40px;text-align:right}.lg p{font-size:28px;line-height:1.6;color:#BDB8AE;margin-top:4px}.lg p b{color:#F2EEE6;font-weight:600}
.end{margin-top:26px}.end h3{font-size:40px;color:#E6B84C}.end p{font-size:29px;line-height:1.7;color:#BDB8AE}
'''
open('guide.html','w').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>8 لوقوات بالفراغ السلبي</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=b.new_page(viewport=dict(width=1080,height=1350));q.goto('file://'+os.path.abspath('guide.html'));q.evaluate('document.fonts.ready');q.wait_for_timeout(500)
    q.pdf(path='8-لوقوات-بالفراغ-السلبي.pdf',width='1080px',height='1350px',print_background=True)
    for i,e in enumerate(q.query_selector_all('.pg')):e.screenshot(path=f'p{i+1}.jpg',type='jpeg',quality=90)
    print(q.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const f=p.querySelector('.foot').getBoundingClientRect().top;return Math.round(f-Math.max(...[...p.children].filter(c=>!c.classList.contains('foot')).map(c=>c.getBoundingClientRect().bottom)))})"));b.close()
