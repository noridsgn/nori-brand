import html
from poster import FF
from playwright.sync_api import sync_playwright
W='/home/claude/work/khizana'
S=[('علب وطباعة',[
('templatemaker.nl','https://www.templatemaker.nl/en/','قوالب علب وأكياس وأظرف بمقاسك','اكتب الطول والعرض والارتفاع، وينزل لك القالب PDF أو SVG أو DXF.','مسموح للشغل التجاري على منتجاتك. ممنوع تشارك ملف القالب نفسه.'),
('govisually.com/free-tools/dieline','https://govisually.com/free-tools/dieline','قوالب ملصقات وأكياس وكرتون','50 قالب بالملي، وتجرب تصميمك على مجسم 3D، وتنزّله SVG أو PDF.','اعرض القالب على المطبعة قبل لا تطبع.'),
('mockups-design.com','https://mockups-design.com/','موك أب PSD طبقات حقيقية','تفتحه بالفوتوشوب، تحط تصميمك بالـ Smart Object، وخلاص.','مسموح تجاري، وبدون ذكر المصدر. ممنوع تشارك ملف الـ PSD.'),
('creatsy.com/freebies','https://creatsy.com/freebies','موك أب تغليف وملابس ولوحات','قسم المجاني فيه 61 موك أب: أكياس وعلب وكروت وبوسترات.','يبيله حساب ببلاش. اقرأ الرخصة بصفحة كل ملف.'),
('eci.org','https://eci.org/doku.php_id=en:downloads.html','ملفات ألوان الطباعة ICC','نزّل PSO Coated v3 للورق اللامع، وPSO Uncoated v3 للورق العادي.','اسأل مطبعتك أي ملف يشتغلون عليه قبل لا تحوّل.')]),
('شعارات وخطوط',[
('logobook.com','https://logobook.com/','شعارات العالم مرتبة بالشكل','حرف، دائرة، طير، عين. شيك هني قبل لا تسلّم لوقوك.','للاطلاع بس. الشعارات ملك أصحابها.'),
('brandingstyleguides.com','https://brandingstyleguides.com/','أدلة هوية براندات','تقريباً 3,900 دليل. تعلّم شلون الكبار يكتبون دليل البراند.','للتعلم بس.'),
('fontsinuse.com','https://fontsinuse.com/','الخطوط بتصاميم حقيقية','ابحث عن خط، وشوف وين انستعمل ومع أي خط ثاني.','للاطلاع بس.'),
('fonts.google.com','https://fonts.google.com/?lang=ar_Arab','54 عايلة خط عربي','الرابط يفتح لك العربي على طول، وتكتب كلمتك وتشوفها بكل خط.','مفتوحة المصدر، ومسموح تجاري.'),
('photopea.com','https://www.photopea.com/','يفتح ملف PSD من المتصفح','إذا العميل أرسل لك PSD وانت بعيد عن جهازك. ملفك ما يطلع من جهازك.','ببلاش، وفيه إعلانات.')]),
('أرشيف وإلهام',[
('arabicdesignarchive.com','https://arabicdesignarchive.com/','أرشيف التصميم العربي','بوسترات وأغلفة كتب وشعارات عربية، أغلبها من القرن الماضي.','للاطلاع والدراسة. اسألهم قبل لا تستعمل صورة.'),
('patterninislamicart.com','https://patterninislamicart.com/','نقوش إسلامية من مكانها','تقريباً 5,000 صورة نقش من مساجد وقصور.','خذ الفكرة وارسمها انت. الصور لصاحب الموقع.'),
('oa.letterformarchive.org','https://oa.letterformarchive.org/','أرشيف حروف ومطبوعات','أكثر من 27,000 صورة عالية الجودة لتصاميم قديمة.','مفتوح للكل، وللاطلاع.'),
('packagingoftheworld.com','https://packagingoftheworld.com/category/beverages/coffee','تغليف القهوة من كل العالم','مشاريع تغليف حقيقية وأفكار طلبة. الرابط يفتح لك قسم القهوة.','للاطلاع بس. الموقع ببلاش وفيه إعلانات.'),
('adsoftheworld.com','https://www.adsoftheworld.com/','حملات إعلانية حقيقية','ابحث بالبراند أو الوكالة أو البلد، وشوف الفكرة كاملة.','للاطلاع بس.')])]
n=0;PG=[[],[],[]]
flat=[(c,*x) for c,l in S for x in l]
def card(i,c,u,l,t,d,w):return f'<a class=c href="{l}"><div class=n>{i}</div><div class=b><h3>{t}</h3><p>{d}</p><p class=w>{w}</p><div class=u dir=ltr>{u}</div></div></a>'
F=lambda k:f'<div class=f><span>نوري | NORI</span><span>{k}</span><span dir=ltr>@nori.dsgn</span></div>'
pages=''
for k in range(3):
    b='';last=None
    for i in range(k*5,k*5+5):
        x=flat[i]
        if x[0]!=last:b+=f'<h2>{x[0]}</h2>';last=x[0]
        b+=card(i+1,*x)
    pages+=f'<section>{b}{F(k+2)}</section>'
H=f'''<!DOCTYPE html><meta charset=utf8><style>{FF}@page{{size:1080px 1440px;margin:0}}*{{box-sizing:border-box;margin:0}}body{{direction:rtl;font-family:Plex;color:#F4EBDA;background:#071812}}section{{width:1080px;height:1440px;padding:56px 60px;position:relative;page-break-after:always;overflow:hidden;background:#071812}}section:last-child{{page-break-after:auto}}
h2{{font-family:Rub;font-weight:400;font-size:84px;color:#E9B65A;line-height:1;margin:0 0 26px;white-space:nowrap}}.c{{display:flex;gap:26px;align-items:flex-start;background:#0E2A21;border-radius:22px;padding:22px 28px 24px;margin-bottom:16px;text-decoration:none;color:#F4EBDA;position:relative}}.n{{flex:none;width:66px;height:66px;border-radius:14px;background:#F4EBDA;color:#0C0C0E;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center;padding-bottom:4px}}h3{{font-size:38px;line-height:1.3}}.b{{flex:1}}p{{font-size:28px;line-height:1.45}}.w{{color:#B9C9BE;font-size:26px}}.u{{font-size:29px;margin-top:6px;text-align:right;font-weight:600;color:#E9B65A;text-decoration:underline;text-underline-offset:5px}}
.f{{position:absolute;bottom:38px;right:64px;left:64px;display:flex;justify-content:space-between;font-size:22px;color:#9DB3A6}}</style>
<section style="background:url(file://{W}/out/1.png) center/1080px 1440px"></section>{pages}'''
open('g.html','w').write(H)
with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page();g.goto(f'file://{W}/g.html');g.wait_for_timeout(600);g.pdf(path=W+'/guide.pdf',width='1080px',height='1440px',print_background=True)
    print(g.evaluate("[...document.querySelectorAll('section')].slice(1).map(s=>{const c=[...s.querySelectorAll('.c')].pop().getBoundingClientRect(),q=s.getBoundingClientRect();return Math.round(c.bottom-q.top)})"))
t='15 موقع ما يعوّضها الذكاء الاصطناعي | نوري | NORI | @nori.dsgn\n'
k=0
for c,l in S:
    t+=f'\n=== {c} ===\n'
    for u,a,ti,d,w in l:k+=1;t+=f'\n{k}) {ti}\n{a}\n{d}\n{w}\n'
open('links.txt','w').write(t)
