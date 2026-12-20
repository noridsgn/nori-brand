# keyword guides for the 3 carousels (1080x1350 pages, dark + gold, IBM Plex Sans Arabic)
import base64,os
from playwright.sync_api import sync_playwright
B='/home/claude/nori-brand/posts/'
def img(p):return 'data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
NUN='data:image/png;base64,'+base64.b64encode(open('/home/claude/nori-brand/characters/nun/nun-glass-still.png','rb').read()).decode()
CSS='''@font-face{font-family:Plex;font-weight:700;src:url(file:///root/.fonts/IBMPlexSansArabic-Bold.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(file:///root/.fonts/IBMPlexSansArabic-SemiBold.ttf)}@font-face{font-family:Plex;font-weight:400;src:url(file:///root/.fonts/IBMPlexSansArabic-Regular.ttf)}@font-face{font-family:Inter;font-weight:600;src:url(file:///root/.fonts/Inter-SemiBold.otf)}
@page{size:1080px 1350px;margin:0}*{margin:0;padding:0;box-sizing:border-box}body{font-family:Plex;direction:rtl;color:#F4F1EA;background:#0C0C0E}
.pg{width:1080px;height:1350px;position:relative;overflow:hidden;background:#0C0C0E;page-break-after:always;padding:110px 96px}
.lb{font:700 30px Plex;color:#E6B84C}.rl{width:70px;height:4px;background:#E6B84C;margin:14px 0 40px}
h1{font:700 84px/1.25 Plex}h2{font:700 62px/1.3 Plex;margin-bottom:34px}h1 b,h2 b{color:#E6B84C}
p,li{font:400 36px/1.7 Plex;color:#DAD5CB}.sm{font-size:30px;color:#A5A29B}
ol{list-style:none;counter-reset:n}ol li{counter-increment:n;position:relative;padding-right:84px;margin-bottom:30px}
ol li::before{content:counter(n);position:absolute;right:0;top:4px;width:58px;height:58px;border-radius:50%;border:2px solid #E6B84C;color:#E6B84C;font:700 30px Inter;display:flex;align-items:center;justify-content:center}
.card{background:#16161A;border:1px solid #2A2A2F;border-radius:26px;padding:34px 40px;margin-bottom:26px}.card h3{font:700 44px Plex;margin-bottom:8px}.card .k{font:600 28px Inter;color:#8D8D93;direction:ltr;text-align:right}
.en{font-family:Inter;direction:ltr;unicode-bidi:isolate;font-weight:600}
.ft{position:absolute;left:96px;right:96px;bottom:60px;display:flex;justify-content:space-between;font:600 26px Plex;color:#77746E}.ft span:first-child{direction:ltr}
.hero{position:absolute;left:0;right:0;bottom:0;height:760px;background-size:cover;background-position:center bottom}.hero::before{content:'';position:absolute;inset:0;background:linear-gradient(#0C0C0E,#0C0C0E00 45%)}
.nun{position:absolute;left:440px;bottom:150px;width:200px;height:200px;mix-blend-mode:screen;-webkit-mask-image:radial-gradient(closest-side,#000 70%,transparent)}
'''
def ft(n,t):return f'<div class=ft><span>@nori.dsgn</span><span>{t} · {n}</span></div>'
def cover(t,sub,hero,name):return f'<div class=pg><div class=lb>نوري | NORI</div><div class=rl></div><h1>{t}</h1><p style="margin-top:24px">{sub}</p><div class=hero style="background-image:url({hero})"></div></div>'
def last(t,name):return f'<div class=pg><div class=lb>نوري | NORI</div><div class=rl></div><h2>{t}</h2><p>إذا استفدت، احفظ البوست وارسله لصاحبك المصمم.</p><p style="margin-top:20px">وتابعنا: كل أسبوع درس تصميم يديد.</p><p class=sm style="margin-top:40px">info@noridsgn.com أو nori.dsgn@gmail.com</p><p class=sm style="margin-top:20px">«{name}» براند وهمي سويناه للتوضيح.</p><img class=nun src="{NUN}">{ft("الأخيرة",t)}</div>'
G={
'waraq':('2026-12-22','دليل أنواع الورق','طين',[
 cover('دليل <b>أنواع الورق</b>','نفس الملف يطلع بـ 3 نتايج حسب الورق. هذا الدليل يقول لك شنو تختار، ولأي شي.',img(B+'2026-12-22/waraq/1.jpg'),'طين'),
 '<div class=pg><h2>اللامع <b>والمطفي المطلي</b></h2><div class=card><h3>مطلي لامع</h3><div class=k>Coated Gloss</div><p>الحبر يقعد فوق الورق، فالألوان حادة واللمعة واضحة.</p><p class=sm>ينفع: صور المنتجات، البروشورات، البوسترات.</p></div><div class=card><h3>مطلي مطفي</h3><div class=k>Coated Matte / Silk</div><p>نفس حدة الألوان تقريباً، بس بدون لمعة تعكس الضو. أسهل بالقراية.</p><p class=sm>ينفع: الكتالوجات، المنيوهات، الكروت الفخمة.</p></div>'+ft(2,'دليل أنواع الورق')+'</div>',
 '<div class=pg><h2>غير المطلي <b>يشرب الحبر</b></h2><div class=card><h3>غير مطلي</h3><div class=k>Uncoated</div><p>الحبر ينشرب وينتشر شوي، فاللون يغمق ويهدى، والخطوط الرفيعة تتوسع.</p><p class=sm>ينفع: الأوراق الرسمية، الدفاتر، الهوية الهادية.</p></div><ol><li>سمّك الخطوط الرفيعة شوي.</li><li>فتّح اللون الغامق درجة، لأنه بيغمق بالطباعة.</li><li>اطلب من المطبعة ملف الألوان الخاص بالورق غير المطلي إذا عندهم.</li></ol>'+ft(3,'دليل أنواع الورق')+'</div>',
 '<div class=pg><h2>الكرافت <b>ياكل الفاتح</b></h2><div class=card><h3>ورق بني</h3><div class=k>Kraft</div><p>لون الورق يبين من تحت الحبر. الأبيض والكريمي والألوان الفاتحة تختفي.</p></div><ol><li>صمّم بألوان غامقة: أسود، بني غامق، كحلي.</li><li>تبي ألوان فاتحة؟ اطلب طبقة أبيض تحت التصميم.</li><li>جرّب على ورقة كرافت قبل لا تعتمد اللون.</li></ol>'+ft(4,'دليل أنواع الورق')+'</div>',
 '<div class=pg><h2>اسأل المطبعة <b>قبل لا تدفع</b></h2><ol><li>شنو أنواع الورق اللي عندكم، وأقدر أشوف عينة؟</li><li>كم السماكة المناسبة لهالشغل؟ <span class=sm>(الكروت عادة أثقل من الفلايرات)</span></li><li>تطبعون لي نسخة تجربة قبل الكمية؟</li><li>الطبقة البيضا متوفرة على الكرافت؟</li><li>أي صيغة ملف تبون؟ <span class="en sm">PDF · CMYK</span></li></ol>'+ft(5,'دليل أنواع الورق')+'</div>',
 last('دليل أنواع الورق','طين')]),
'batrn':('2026-12-24','خطوات الباترن بالفوتوشوب','قند',[
 cover('<b>باترن</b> من لوقوك','الخطوات بالفوتوشوب، وشلون تحفظه وتعبّي فيه أي مساحة.',img(B+'2026-12-24/batrn/1.jpg'),'قند'),
 '<div class=pg><h2>قبل لا تبدي</h2><ol><li>خذ <b>قطعة وحدة</b> من اللوقو، مو اللوقو كامل.</li><li>القطعة لازم تبين لحالها وتنعرف.</li><li>اختار <b>لونين بس</b> من ألوان البراند: واحد للخلفية وواحد للقطعة.</li></ol>'+ft(2,'خطوات الباترن')+'</div>',
 '<div class=pg><h2>الخطوات <b>بالفوتوشوب</b></h2><ol><li>سوّ ملف مربع، مثلاً <span class=en>1000 × 1000 px</span>.</li><li>حط القطعة بالنص.</li><li>دمج الطبقات، وبعدين <span class=en>Filter › Other › Offset</span>: نص العرض ونص الطول، و<span class=en>Wrap Around</span>.</li><li>القطعة تنقسم على الزوايا الأربع. حط نسخة أصغر بالفراغ اللي بالنص.</li></ol>'+ft(3,'خطوات الباترن')+'</div>',
 '<div class=pg><h2>احفظه <b>وعبّي فيه</b></h2><ol><li><span class=en>Select › All</span> وبعدين <span class=en>Edit › Define Pattern</span>، وسمّه.</li><li>بأي تصميم: سوّ طبقة لون، ومن <span class=en>Layer Style</span> اختار <span class=en>Pattern Overlay</span> واختار الباترن.</li><li>غيّر الحجم من <span class=en>Scale</span>: كبير للعلب، صغير للأكياس والورق الخفيف.</li></ol>'+ft(4,'خطوات الباترن')+'</div>',
 '<div class=pg><h2>قبل لا <b>تعتمده</b></h2><ol><li>شوفه من بعيد ومن قريب: يبين حلو بالحالتين؟</li><li>عبّي فيه مساحة كبيرة: يتعب العين؟</li><li>قصّه من أي طرف: يظل حلو وما يخرب؟</li><li>ما في خط واضح يبين وين يتكرر المربع؟</li></ol>'+ft(5,'خطوات الباترن')+'</div>',
 last('خطوات الباترن','قند')]),
'mulsaq':('2026-12-26','ملف تجهيز ملصق العلبة','نبع',[
 cover('تجهيز <b>ملصق العلبة</b>','المقاسات، والمناطق الآمنة، وشلون تجربه قبل الطباعة.',img(B+'2026-12-26/mulsaq-v2/1.jpg'),'نبع'),
 '<div class=pg><h2>احسب <b>عرض الملصق</b></h2><div class=card><p style="direction:ltr;text-align:center;font:600 44px Inter;color:#F4F1EA">π × D + overlap</p><p class=sm style="text-align:center">قطر العلبة × 3.14، وزد عليه مسافة اللزق</p></div><ol><li>قيس قطر العلبة نفسها بالمسطرة أو اطلبه من المصنع.</li><li>مثال: قطر <span class=en>66 mm</span> × 3.14 = تقريباً <span class=en>207 mm</span>.</li><li>زد مسافة لزق (اسأل المطبعة عنها) وطول الملصق حسب مساحة العلبة.</li></ol>'+ft(2,'تجهيز ملصق العلبة')+'</div>',
 '<div class=pg><h2>المناطق <b>الآمنة</b></h2><ol><li><b>الثلث الأمامي:</b> الاسم وسطر واحد بس، بالنص.</li><li><b>الأطراف:</b> لا تحط كلام قريب من الحافة، يلتوي ويختفي مع الدوران.</li><li><b>الخلف:</b> الباركود والمكونات والمعلومات.</li><li><b>خط اللزق:</b> خله فاضي من الكلام والباركود.</li><li><b>القص:</b> الخلفية تطلع برا الحد شوي <span class=en>(bleed)</span>، والكلام داخل بمسافة.</li></ol>'+ft(3,'تجهيز ملصق العلبة')+'</div>',
 '<div class=pg><h2>جرّبه <b>قبل الطباعة</b></h2><ol><li>لفّه على موك أب ثلاثي الأبعاد للعلبة.</li><li>دوّر العلبة وشوف وين يختفي الكلام.</li><li>اطبعه على ورق عادي بالمقاس الحقيقي ولفّه على علبة صج.</li><li>شيك إن الملصق مطفي إذا فيه كلام وايد: اللمعة تقطع القراية.</li></ol>'+ft(4,'تجهيز ملصق العلبة')+'</div>',
 '<div class=pg><h2>قبل لا <b>ترسله</b></h2><ol><li>الملف <span class=en>PDF</span> بألوان <span class=en>CMYK</span>.</li><li>الصور بدقة عالية <span class="en sm">(300 dpi)</span>.</li><li>الخطوط محوّلة أو مرفقة.</li><li>علامات القص والزيادة موجودة.</li><li>نسخة تجربة من المطبعة قبل الكمية.</li></ol>'+ft(5,'تجهيز ملصق العلبة')+'</div>',
 last('تجهيز ملصق العلبة','نبع')])}
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1350})
    for k,(d,title,nm,pages) in G.items():
        h=f'<!DOCTYPE html><html lang=ar><meta charset=utf-8><style>{CSS}</style><body>'+''.join(pages)+'</body></html>';open(f'out/{k}.html','w').write(h)
        g.goto('file://'+os.path.abspath(f'out/{k}.html'));g.evaluate('document.fonts.ready');assert g.evaluate("document.fonts.check('700 40px Plex')")
        g.pdf(path=f'out/{title}.pdf',width='1080px',height='1350px',print_background=True)
        for i in range(len(pages)):
            g.evaluate(f'window.scrollTo(0,{i*1350})');g.screenshot(path=f'out/{k}-{i+1}.png',clip={'x':0,'y':i*1350,'width':1080,'height':1350},full_page=True)
print('ok')
