import sys
from slides import *
CSS_FIX='.lb{font-size:34px!important}.ft{font-size:30px!important}'
import slides;slides.CSS+=CSS_FIX
R=lambda k:rd(f'f/{k}.png')
GX,GY,GW,GH=575,590,184,312;SX,SY1,SY2=740,608,984;BX1,BX2,BY1,BY2=192,711,530,318;CX,CY,CW,CH=300,690,480,392;EX,EY,EW,EH=230,920,240,120
which=sys.argv[1:] or ['tue','thu','sat']
def rows(o,ys,texts,h=132):
    for y in ys:o=glass(o,72,y,936,h,46,dark=.12)
    return o,''.join(T(72,y,936,h,f'<span style="font-size:40px;font-weight:700">{a}</span>','c','justify-content:flex-start;padding:0 48px') for y,a in zip(ys,texts))
def chip(o,x,y,w,h,ar,en=None):
    o=glass(o,x,y,w,h,min(h//2,46))
    s=T(x,y+(10 if en else 0),w,(h-20)//2 if en else h,f'<span class="en" style="font-size:40px">{en}</span>') if en else ''
    s+=T(x,y+(h//2-6 if en else 0),w,(h//2) if en else h,f'<span class=lb>{ar}</span>')
    return o,s
if 'tue' in which:
    D='out/tue/'
    o=grad(place(R('bags'),.9,0,40)[0],.92,560,.85,300)
    o,a=chip(o,72,1100,260,84,'لامع');o,b=chip(o,410,1100,260,84,'مطفي');o,c=chip(o,748,1100,260,84,'كرافت')
    shoot(D+'1',o,'<h1>نفس الملف…<br><b>3 نتايج</b></h1><p class=sub style="top:402px">الورق اللي تطبع عليه يغيّر ألوانك قبل المطبعة.</p>'+a+b+c+FT())
    def one(n,k,h,en,ar,s1,s2):
        o=grad(place(R(k),1.0,0,10)[0],.9,470,.94,460);o,ch=chip(o,72,330,400,170,ar,en)
        shoot(D+n,o,f'<h1>{h}</h1>'+ch+f'<p class=sub style="top:1110px;color:#F6F2EA">{s1}</p><p class=sub style="top:1222px">{s2}</p>'+FT())
    one('2','coat','اللامع <b>يحيي</b> الألوان','Coated','ورق مطلي','الحبر يقعد فوق الورق، فالألوان تطلع حادة.','ينفع: صور المنتج والألوان القوية.')
    one('3','unc','المطفي <b>يشرب</b> الحبر','Uncoated','ورق غير مطلي','الحبر ينتشر، فاللون يغمق والخط الرفيع يتوسع.','صلّحها: سمّك الخطوط، وفتّح اللون درجة.')
    one('4','kraft','الكرافت <b>ياكل</b> الفاتح','Kraft','ورق بني','البني يبين من تحت الحبر، والكريمي اختفى.','صلّحها: أبيض تحت التصميم، أو ألوان غامقة.')
    o=(grad(place(R('kraft'),1.0,0,60)[0],.9,600,.9,620)*.55).astype(np.uint8)
    o,bd=rows(o,(300,460,620),('اطلب عينة من نفس الورق','اطبع تجربة بنفس المطبعة','عدّل اللون حسب الورق، مو الشاشة'))
    shoot(D+'5',nun(o,540,1272,.40),'<h1 class=m>قبل لا تطبع</h1>'+bd+cta('ورق','علّق «ورق» ويوصلك بالخاص دليل أنواع الورق.',880)+FT('احفظ وشارك'))
if 'thu' in which:
    D='out/thu/'
    o=grad(place(R('box'),1.0,0,90)[0],.92,560,.8,260)
    shoot(D+'1',o,'<h1>باترن<br><b>من لوقوك</b></h1><p class=sub style="top:402px">ورق تغليف كامل… من قطعة وحدة.</p>'+FT())
    o=grad(place(R('card'),1.0,0,40)[0],.92,500,.9,420);o=glass(o,GX,GY,GW,GH,60,depth=16)
    shoot(D+'2',o,'<h1>خذ <b>قطعة وحدة</b></h1><p class=sub style="top:1110px;color:#F6F2EA">لا تكرر اللوقو كامل. خذ جزء بسيط يبين لحاله.</p><p class=sub style="top:1222px">هني: المكعب والنقطتين.</p>'+FT())
    o=grad(place(R('sheets'),.58,0,100)[0],.95,420,.92,330)
    o,a=chip(o,SX,SY1,250,76,'صف مزاح');o,b=chip(o,SX,SY2,250,76,'صف عادي')
    shoot(D+'3',o,'<h1 class=m>زيح <b>كل صف ثاني</b></h1>'+a+b+'<p class=sub style="top:1236px;color:#F6F2EA">نص خطوة بين كل صف، والتكرار يصير ناعم.</p>'+FT())
    o=grad(place(R('boxbag'),1.0,0,60)[0],.92,500,.9,420)
    o,a=chip(o,BX1,BY1,220,76,'كبير');o,b=chip(o,BX2,BY2,220,76,'صغير')
    shoot(D+'4',o,'<h1>حجمين <b>ولونين</b></h1>'+a+b+'<p class=sub style="top:1110px;color:#F6F2EA">الكبير للعلب، والصغير للأكياس والورق الخفيف.</p><p class=sub style="top:1222px">ولونين بس، من ألوان البراند.</p>'+FT())
    o=(grad(place(R('box'),1.0,0,60)[0],.9,600,.9,620)*.5).astype(np.uint8)
    o,bd=rows(o,(300,460,620),('حلو من بعيد ومن قريب','ما يتعب العين على مساحة كبيرة','ينقص من أي طرف وما يخرب'))
    shoot(D+'5',nun(o,540,1272,.40),'<h1 class=m>قبل لا تعتمده</h1>'+bd+cta('باترن','علّق «باترن» ويوصلك بالخاص خطوات الباترن بالفوتوشوب، وشلون تحفظه وتعبّي فيه أي مساحة.',880)+FT('احفظ وشارك'))
if 'sat' in which:
    D='out/sat/'
    o=grad(place(R('can_bad'),.9,0,170)[0],.92,560,.85,260)
    shoot(D+'1',o,'<h1>ملصقك<br><b>ينقرا؟</b></h1><p class=sub style="top:402px">على العلبة المدورة، العين تشوف ثلث التصميم بس.</p>'+FT())
    o=grad(place(R('can_good'),1.0,0,20)[0],.9,470,.94,460);o=glass(o,CX,CY,CW,CH,50,depth=14)
    shoot(D+'2',o,'<h1>الثلث <b>الأمامي</b></h1><p class=sub style="top:1110px;color:#F6F2EA">الاسم وسطر واحد بس، بالنص.</p><p class=sub style="top:1222px">هذا اللي يبين من الرف.</p>'+FT())
    o=grad(place(R('can_side'),1.0,0,20)[0],.9,470,.94,460);o=glass(o,EX,EY,EW,EH,40,depth=14)
    shoot(D+'3',o,'<h1>الأطراف <b>تهرب</b></h1><p class=sub style="top:1110px;color:#F6F2EA">أي كلام قريب من الحافة يلتوي ويختفي.</p><p class=sub style="top:1222px">خله بعيد عن الطرف بمسافة واضحة.</p>'+FT())
    o=grad(place(R('can_back'),1.0,0,20)[0],.9,470,.94,460)
    shoot(D+'4',o,'<h1>الخلف <b>للمعلومات</b></h1><p class=sub style="top:1110px;color:#F6F2EA">الباركود والمكونات ورا، بعيد عن الوجه.</p><p class=sub style="top:1222px">والوجه يظل نظيف للاسم.</p>'+FT())
    o=(grad(place(R('can_good'),1.0,0,60)[0],.9,600,.9,620)*.5).astype(np.uint8)
    o,bd=rows(o,(300,460,620),('لفّه على موك أب ثلاثي الأبعاد','دوّر العلبة وشوف وين يختفي الكلام','اترك مسافة عند خط اللزق'))
    shoot(D+'5',nun(o,540,1272,.40),'<h1 class=m>جرّبه قبل الطباعة</h1>'+bd+cta('ملصق','علّق «ملصق» ويوصلك بالخاص ملف تجهيز ملصق العلبة: المقاسات والمناطق الآمنة.',880)+FT('احفظ وشارك'))
