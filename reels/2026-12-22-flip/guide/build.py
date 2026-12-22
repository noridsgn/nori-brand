import math,os
from playwright.sync_api import sync_playwright as S
N=0;P=[];K=0
def pg(b,c=""):
    global N;N+=1
    P.append(f'<section class="pg {c}"><div class="top"><b>نوري | NORI</b><span>فحص التصميم</span></div>{b}<div class="foot"><span dir="ltr">@nori.dsgn</span><span>{N}</span></div></section>')
def palm(x,y,s,dim=1):
    fr=''
    for i,(a,l) in enumerate([(-172,150),(-150,165),(-126,160),(-103,150),(-78,150),(-54,160),(-30,165),(-8,150),(18,120),(162,120)]):
        c=['#3F8A5B','#2F7049'][i%2]
        d=1 if abs(a)<90 else -1
        # drooping leaf, spine curves towards the ground
        r=math.radians(a);ex,ey=l*math.cos(r),l*math.sin(r)+52
        mx,my=l*.55*math.cos(r),l*.62*math.sin(r)-14
        fr+=f'<path d="M0 0Q{mx:.0f} {my-15:.0f} {ex:.0f} {ey:.0f}Q{mx:.0f} {my+17:.0f} 0 0Z" fill="{c}"/>'
    rings=''.join(f'<path d="M{-13-i*.9:.1f} {26+i*25}q{13+i*.9:.1f} 9 {26+i*1.8:.1f} 0" stroke="#6E4A2A" stroke-width="4" fill="none"/>' for i in range(9))
    dates=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="7" ry="10" fill="{c}"/>' for cx,cy,c in [(-34,28,'#B5521E'),(-24,40,'#D06A28'),(-40,46,'#D06A28'),(-30,58,'#B5521E'),(32,28,'#D06A28'),(24,42,'#B5521E'),(40,46,'#B5521E'),(31,59,'#D06A28')])
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 0L-23 270H23L12 0Z" fill="#8C6239"/>{rings}{fr}{dates}</g>'
def poster(kind='good',guides=False):
    """kind: good, heavy, small, tone, flat, off. 400x500 fictional dates brand نخلة"""
    global K;K+=1
    bg='<rect width="400" height="500" fill="#F3E3C3"/>'
    sun=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2A93B"/>'
    dune='<path d="M0 418Q130 372 260 408T400 396V500H0Z" fill="#D98E3F"/><path d="M0 452Q150 418 400 446V500H0Z" fill="#B96A2B"/>'
    t=lambda x,y,s,txt,c='#1F3B2D',w=700,a='start':f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{a}" direction="rtl">{txt}</text>'
    if kind=='heavy': g=sun(286,252,88)+dune+palm(288,240,.72)+t(368,72,50,'تمر الموسم')+t(368,110,24,'وصل طازج من المزرعة',w=600)+t(368,482,24,'نخلة','#F3E3C3')
    else:
        big={'small':(24,15),'flat':(40,34)}.get(kind,(56,24))
        hc='#D58A35' if kind=='tone' else '#1F3B2D'
        sc=hc
        if kind=='tone': bg='<rect width="400" height="500" fill="#7FAE8C"/>'
        hx,sx,bx=368,368,368
        if kind=='off': hx,sx,bx=368,350,381
        ps=(136,232,.76);sn=sun(136,242,84)
        if kind=='flat': ps=(110,262,.6);sn=sun(300,300,66)+f'<g>{t(300,310,30,"طازج","#1F3B2D",700,"middle")}</g>'
        if kind=='small': ps=(136,212,.8);sn=sun(136,222,88)
        g=sn+dune+palm(*ps)
        g+=t(hx,84,big[0],'تمر الموسم',hc)+t(sx,84+big[1]*1.75,big[1],'وصل طازج من المزرعة',sc,600 if kind!='flat' else 700)
        g+=t(bx,482,24 if kind!='flat' else 38,'نخلة','#F3E3C3')
    if guides:
        col='#00B7D9'
        g+=f'<path d="M368 0V500M32 0V500M0 84H400M0 482H400" stroke="{col}" stroke-width="1.6"/>'
    return f'<svg viewBox="0 0 400 500" xmlns="http://www.w3.org/2000/svg">{bg}{g}</svg>'
def card(svg,cap,cls='',st=''):return f'<div class="cap"><div class="po {cls}"><div style="{st}">{svg}</div></div><p>{cap}</p></div>'
def key(*k):return '<span class="keys" dir="ltr">'+'<i>+</i>'.join(f'<kbd>{x}</kbd>' for x in k)+'</span>'
def menu(s):return f'<bdi class="menu" dir="ltr">{s}</bdi>'
def check(n,title,lead,a,b,steps,ask,fix):
    st=''.join(f'<li>{s}</li>' for s in steps)
    pg(f'<h2><span class="num">{n}</span>{title}</h2><p class="lead">{lead}</p><div class="duo">{a}{b}</div><ol>{st}</ol><div class="ask"><p><b>اسأل نفسك:</b> {ask}</p><p><b>إذا طلع غلط:</b> {fix}</p></div>')
pg(f'<h1>5 فحوصات<br><em>قبل لا تسلّم</em></h1><p class="lead">كل فحص ياخذ أقل من دقيقة، ويطلّع لك غلط عينك تعودت عليه.</p><div class="hero">{card(poster("heavy"),"","")}{card(poster("heavy"),"","","transform:scaleX(-1)")}<span class="axis"></span></div>','cover')
check(1,'اقلبه مثل المراية','التصميم المقلوب يديد على عينك، فتشوف ثقله على طول.',
 card(poster('heavy'),'مقلوب: كل شي مكوّم بجهة وحدة','','transform:scaleX(-1)'),card(poster('good'),'بعد التعديل: الجهتين متوازنين'),
 [f'افتح {menu("View › Flip Horizontal")}',f'خلصت؟ اضغطها مرة ثانية ويرجع مثل أول'],
 'أي جهة أثقل؟ وفي مكان فاضي ما له سبب؟','انقل عنصر واحد للجهة الفاضية، أو صغّر الثقيل.')
check(2,'صغّره','الناس تشوف تصميمك صغير بالتلفون، مو كبير على شاشتك.',
 card(poster('small'),'العنوان اختفى','mini'),card(poster('good'),'العنوان ينقرا','mini'),
 [f'صغّر العرض {key("Ctrl","−")} لين يصير بحجمه بالتلفون',f'ارجع للحجم الكامل {key("Ctrl","0")}'],
 'شنو أول كلمة أقراها؟ هي العنوان؟','كبّر العنوان وصغّر الباجي. لا تكبّر كل شي.')
check(3,'شيل ألوانه','إذا الكلام ضاع بالرمادي، يعني الفرق بينه وبين الخلفية ضعيف.',
 card(poster('tone'),'اللونين صاروا نفس الرمادي','split'),card(poster('good'),'الكلام واضح حتى بدون لون','split'),
 [f'حط فوق كل الطبقات لير {menu("Black & White")} من {menu("Adjustments")}','طفي عينه وشغلها، وقارن. وامسحه قبل التسليم'],
 'الكلام للحين واضح بدون ألوان؟','غمّق واحد وفتّح الثاني. تغيير اللون بروحه ما يكفي.')
check(4,'ضبّبه','لما تختفي التفاصيل، يبين لك منو البطل.',
 card(poster('flat'),'كل شي بنفس القوة','','filter:blur(7px)'),card(poster('good'),'في بطل واحد واضح','','filter:blur(7px)'),
 [f'وقف على أول لير فوق، وادمج نسخة {key("Ctrl","Alt","Shift","E")}',f'ضبّب النسخة {menu("Filter › Blur › Gaussian Blur")}، وامسحها بعد ما تخلص'],
 'وين راحت عيني أول؟ هذا اللي أبيه؟','خل عنصر واحد كبير وقوي، وهدّي الباجي.')
check(5,'شيّك الخطوط','فرق بسيط بين سطرين يخلي الشغل يبين مستعجل.',
 card(poster('off',True),'3 بدايات مختلفة'),card(poster('good',True),'كلهم على خط واحد'),
 [f'طلّع المسطرة {key("Ctrl","R")} واسحب منها خط لكل هامش',f'أخفِ الخطوط وأظهرها {key("Ctrl",";")}'],
 'كل الكلام يبدي من نفس الخط؟ والهوامش متساوية؟','صف العناصر على خط واحد، وخل الهامش نفسه من كل صوب.')
pg('<h2>الورقة <em>السريعة</em></h2><p class="lead">خذ سكرين شوت، وارجع لها قبل كل تسليم.</p><div class="sheet">'+''.join(f'<div class="rw"><span class="box"></span><div><h3>{a}</h3><p>{b}</p></div>{c}</div>' for a,b,c in [
 ('اقلبه','الجهتين متوازنين',menu('View › Flip Horizontal')),('صغّره','العنوان ينقرا أول شي',key('Ctrl','−')),('شيل ألوانه','الكلام واضح بالرمادي',menu('Black &amp; White')),('ضبّبه','بطل واحد بس',key('Ctrl','Alt','Shift','E')),('شيّك الخطوط','كل شي على خط واحد',key('Ctrl',';'))])
 +'</div><p class="note">على الماك: <bdi dir="ltr">Cmd</bdi> بدال <bdi dir="ltr">Ctrl</bdi>، و <bdi dir="ltr">Option</bdi> بدال <bdi dir="ltr">Alt</bdi>.</p><div class="end"><h3>جرّبها على آخر تصميم لك</h3><p>وإذا طلّعت لك غلط، منشن <bdi dir="ltr">@nori.dsgn</bdi> بالستوري ونشوفه مع بعض.</p><p class="tiny">«نخلة» براند وهمي سويناه للتوضيح.</p></div>')
css='''
@font-face{font-family:Plex;font-weight:400;src:url(IBMPlexSansArabic-Regular.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(IBMPlexSansArabic-SemiBold.ttf)}@font-face{font-family:Plex;font-weight:700;src:url(IBMPlexSansArabic-Bold.ttf)}
@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{background:#0C0C0E;color:#F2EEE6;font-family:Plex;-webkit-print-color-adjust:exact}
.pg{width:1080px;height:1350px;padding:80px 88px 0;position:relative;overflow:hidden;break-after:page;background:#0C0C0E}.pg:last-child{break-after:auto}
.top,.foot{display:flex;justify-content:space-between;font-size:24px;color:#9C9890}.top b{color:#E6B84C}.foot{position:absolute;bottom:52px;left:88px;right:88px}
em{font-style:normal;color:#E6B84C}h1{font-size:124px;line-height:1.22;margin-top:44px}h2{font-size:78px;line-height:1.3;margin-top:36px}h3{font-size:38px;line-height:1.4}
.num{color:#E6B84C;margin-left:26px}
.lead{font-size:33px;line-height:1.6;color:#BDB8AE;margin-top:10px}
svg{display:block;width:100%;font-family:Plex}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:30px}
.po{border-radius:14px;overflow:hidden;position:relative;height:500px;width:400px;margin:0 auto;background:#17171B}
.cap p{font-size:27px;color:#F2EEE6;margin-top:14px;text-align:center}
.mini{width:250px;background:#F2EEE6;border:9px solid #3A3A42;border-radius:38px;padding-top:84px}.mini::before{content:'';position:absolute;top:30px;right:18px;width:34px;height:34px;border-radius:50%;background:#C9C4B8}.mini::after{content:'';position:absolute;right:18px;bottom:52px;width:150px;height:12px;border-radius:6px;background:#D6D1C6;box-shadow:0 26px 0 0 #D6D1C6}
.split::after{content:"";position:absolute;inset:0 0 0 50%;backdrop-filter:none}.split svg{width:100%}.split .g{position:absolute;inset:0;filter:grayscale(1);clip-path:inset(0 0 0 0)}
.duo+ol{list-style:none;counter-reset:a;margin-top:24px}.duo+ol li{counter-increment:a;font-size:30px;line-height:1.9;color:#F2EEE6}.duo+ol li:before{content:counter(a);color:#E6B84C;font-weight:700;margin-left:20px}
kbd{font:600 24px Plex;border:2px solid #55555E;border-radius:9px;padding:2px 13px;color:#F2EEE6;background:#1B1B20}.keys{display:inline-flex;align-items:center;gap:8px;vertical-align:middle;line-height:1.5}.keys i{font-style:normal;color:#9C9890;font-size:22px}
.menu{font-weight:600;color:#E6B84C;white-space:nowrap}
.ask{margin-top:18px;border-top:2px solid #303036;padding-top:16px}.ask p{font-size:29px;line-height:1.7;color:#BDB8AE}.ask b{color:#F2EEE6;font-weight:700}
.hero{position:absolute;left:0;right:0;bottom:130px;display:grid;grid-template-columns:1fr 1fr;gap:28px;padding:0 100px}.hero .po{width:426px;height:532px}.hero p{display:none}.hero .cap:nth-child(2) .po{box-shadow:0 0 0 5px #E6B84C}.axis{position:absolute;left:50%;top:-34px;bottom:-34px;border-left:3px dashed #E6B84C}
.sheet{margin-top:26px}.rw{display:grid;grid-template-columns:52px 1fr auto;gap:22px;align-items:center;padding:15px 0;border-bottom:2px solid #303036;font-size:28px}.box{width:44px;height:44px;border:3px solid #E6B84C;border-radius:9px}.rw p{font-size:28px;color:#BDB8AE;line-height:1.5}
.note{font-size:27px;color:#A8A49B;margin-top:22px}.end{margin-top:18px}.end h3{color:#E6B84C;font-size:40px}.end p{font-size:29px;line-height:1.7;color:#BDB8AE}.end .tiny{font-size:23px;color:#8E8A82;margin-top:8px}
'''
body=''.join(P)
open('guide.html','w').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>5 فحوصات قبل لا تسلّم</title><style>{css}</style></head><body>{body}</body></html>')
with S() as p:
    b=p.chromium.launch();q=b.new_page(viewport=dict(width=1080,height=1350));q.goto('file://'+os.path.abspath('guide.html'))
    # split cards: left half colour, right half grey
    q.evaluate("""()=>{document.querySelectorAll('.split').forEach(s=>{const d=s.firstElementChild,g=d.cloneNode(true);g.className='g';g.style.clipPath='inset(0 50% 0 0)';s.append(g)})}""")
    q.evaluate('document.fonts.ready');q.wait_for_timeout(500)
    q.pdf(path='5-فحوصات-قبل-لا-تسلّم.pdf'.replace('ّ',''),width='1080px',height='1350px',print_background=True)
    for i,e in enumerate(q.query_selector_all('.pg')):e.screenshot(path=f'mraya-{i+1:02d}.png')
    print(q.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const f=p.querySelector('.foot').getBoundingClientRect().top;return Math.round(f-Math.max(...[...p.children].filter(c=>!c.classList.contains('foot')).map(c=>c.getBoundingClientRect().bottom)))})"),q.evaluate("[...document.fonts].map(f=>f.status)"));b.close()
