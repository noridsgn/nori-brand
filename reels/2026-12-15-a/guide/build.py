C={"r":"#E5534B","g":"#4FB477","b":"#4C8DF0","y":"#E8C547","x":"#8A8A90","n":"transparent"}
def row(nm,c="n",ind=0,grp=False,sel=False,ltr=False):
    ic='<svg viewBox="0 0 24 24"><path d="M3 6h7l2 3h9v10H3z"/></svg>' if grp else '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/></svg>'
    eye='<svg viewBox="0 0 24 24"><path d="M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>'
    return f'<div class="r{" sel" if sel else ""}{" gp" if grp else ""}"><span class="eye" style="background:{C[c]};{"color:#0C0C0E" if c!="n" else ""}">{eye}</span><span class="ic" style="margin-right:{ind*34}px">{ic}</span><span class="nm"{" dir=ltr" if ltr else ""}>{nm}</span></div>'
def panel(rows,t="الطبقات",cls=""): return f'<div class="panel {cls}"><div class="ph">{t}</div>{"".join(rows)}</div>'
def K(*k): return '<span class="keys" dir="ltr">'+'<i>+</i>'.join(f'<kbd>{x}</kbd>' for x in k)+'</span>'
N=0
def pg(body,cls=""):
    global N;N+=1
    return f'<section class="pg {cls}"><div class="top"><b>نوري | NORI</b><span>ترتيب الطبقات</span></div>{body}<div class="foot"><span dir="ltr">@nori.dsgn</span><span>{N}</span></div></section>'
P=[]
mess=[row(x,ltr=True) for x in("Layer 37 copy","Layer 36","Layer 12 copy 3","Rectangle 8","Layer 12 copy","Layer 9")]
neat=[row(a,c,0,True) for a,c in(("الكلام","r"),("اللوقو","b"),("إضافات","y"),("الصور","g"),("الخلفية","x"))]
P.append(pg(f'<h1>رتّب ملفك<br><em>وارتاح</em></h1><p class="lead">الأسماء، القروبات، الألوان، والاختصارات.<br>ملف يفتحه أي مصمم ويفهمه على طول.</p><div class="duo cov"><div>{panel(mess,"قبل","dim")}</div><div>{panel(neat,"بعد","hot")}</div></div>',"cover"))
P.append(pg('<h2>الملف المرتب<br>يجاوب <em>3 أسئلة</em></h2><p class="lead">افتح آخر ملف لك، واسأل نفسك:</p><div class="qs"><div><h3>شنو هالطبقة؟</h3><p>الجواب من <b>الاسم</b>، بدون ما تطفيها وتشغلها عشان تعرف.</p></div><div><h3>هي تبع أي جزء؟</h3><p>الجواب من <b>القروب</b>. كل جزء بالتصميم له مكان واحد.</p></div><div><h3>وينها بسرعة؟</h3><p>الجواب من <b>اللون</b>. عينك توصل قبل لا تقرا.</p></div></div><p class="note">إذا واحد من الثلاثة ما له جواب، كمّل الصفحات الجاية بالترتيب.</p>'))
def nm(a,b): return f'<tr><td class="bad" dir="ltr">{a}</td><td class="ok">{b}</td></tr>'
P.append(pg('<h2>سمّها <em>باللي تشوفه</em></h2><p class="lead">الاسم يقول شنو الطبقة ووين مكانها. كلمة أو كلمتين تكفي.</p><table><tr><th>بدال هذا</th><th>اكتب هذا</th></tr>'+nm("Layer 37 copy","عنوان رئيسي")+nm("Layer 12","صورة البرغر")+nm("Rectangle 8","خلفية الزر")+nm("Layer 9 copy 2","ظل الصورة")+nm("Curves 1","تفتيح الصورة")+'</table><div class="tips"><p><b>دبل كليك على الاسم</b> وتكتب على طول.</p><p>وانت تكتب، زر <kbd dir="ltr">Tab</kbd> ينقلك لاسم الطبقة اللي بعدها.</p></div>'))
P.append(pg(f'<h2>كل جزء<br><em>بقروب واحد</em></h2><p class="lead">اختار طبقات الجزء، واضغط:</p><div class="big">{K("Ctrl","G")}</div><div class="duo mid"><div>{panel([row("الكلام","n",0,True,True),row("عنوان رئيسي",ind=1),row("سطر شرح",ind=1),row("السعر",ind=1),row("الصور","n",0,True),row("صورة البرغر",ind=1),row("ظل الصورة",ind=1)])}</div><div class="side"><h3>5 قروبات تكفي</h3><p>الكلام، اللوقو، الإضافات، الصور، الخلفية.</p><h3>الخلفية دايماً تحت</h3><p>والكلام فوق، عشان ما يغطيه شي.</p><h3>لا تزيد عن مستويين</h3><p>قروب داخل قروب داخل قروب يضيّعك مرة ثانية.</p></div></div>'))
def col(c,n,w,e): return f'<div class="c"><span style="background:{C[c]}"></span><h3>{w}</h3><p>{n}</p><small dir="ltr">{e}</small></div>'
P.append(pg('<h2>لون واحد<br><em>لكل نوع</em></h2><p class="lead">كليك يمين على القروب، واختار اللون من آخر القائمة.</p><div class="cols">'+col("r","أحمر","الكلام","Red")+col("b","أزرق","اللوقو","Blue")+col("y","أصفر","الإضافات","Yellow")+col("g","أخضر","الصور","Green")+col("x","رمادي","الخلفية","Gray")+'</div><p class="note">الألوان هذي اختيارنا. غيّرها على كيفك، بس ثبّتها بكل ملفاتك. قوتها إنها ما تتغير.</p>'))
def sh(t,*k): return f'<div class="s"><p>{t}</p>{K(*k)}</div>'
P.append(pg('<h2>الاختصارات اللي<br><em>نستخدمها كل يوم</em></h2><div class="sh">'+sh("اجمع بقروب","Ctrl","G")+sh("فك القروب","Ctrl","Shift","G")+sh("طبقة جديدة","Ctrl","Shift","N")+sh("انسخ الطبقة","Ctrl","J")+sh("ارفع الطبقة","Ctrl","]")+sh("نزّل الطبقة","Ctrl","[")+sh("اختار كل الطبقات","Ctrl","Alt","A")+sh("اعرض هالطبقة بروحها","Alt","كليك على العين")+sh("روح لطبقة من التصميم","Ctrl","كليك عليها")+'</div><p class="note">آخر واحد يشتغل وانت على أداة التحريك. وعلى الماك: كوماند بدال كنترول، وأوبشن بدال ألت.</p>'))
full=[row("الكلام","r",0,True),row("عنوان رئيسي","r",1),row("سطر شرح","r",1),row("اللوقو","b",0,True),row("لوقو لُقمة","b",1),row("إضافات","y",0,True),row("نص الزر","y",1),row("خلفية الزر","y",1),row("الصور","g",0,True),row("صورة البرغر","g",1),row("ظل الصورة","g",1),row("الخلفية","x",0,True),row("لون الخلفية","x",1)]
P.append(pg(f'<h2>انسخ هالترتيب<br><em>لملفك الجاي</em></h2><div class="duo full"><div>{panel(full)}</div><div class="art"><div class="lq">لُقمة</div><div class="bt">البرغر<br>رجع</div><div class="sb">من اليوم بكل الفروع</div><div class="bg"><i></i><i></i><i></i><i></i></div><div class="btn">اطلب الحين</div></div></div><p class="note">«لُقمة» براند وهمي سويناه للتوضيح.</p>'))
P.append(pg('<h2>قبل لا <em>تسلّم الملف</em></h2><div class="ck">'+''.join(f'<p><i></i>{x}</p>' for x in("ما في ولا طبقة اسمها رقم بس.","كل طبقة داخل قروب.","كل قروب له لونه.","مسحت الطبقات الفاضية والمطفية اللي ما تحتاجها.","النص لين الحين نص، مو صورة.","كتبت أسماء الخطوط اللي استخدمتها.","سكّرت كل القروبات قبل الحفظ."))+'</div><div class="end"><h3>جرّبها على آخر ملف لك</h3><p>وتابعنا، كل يوم فكرة تصميم يديدة.</p></div>'))
css='''
@font-face{font-family:Plex;font-weight:400;src:url(IBMPlexSansArabic-Regular.ttf)}@font-face{font-family:Plex;font-weight:600;src:url(IBMPlexSansArabic-SemiBold.ttf)}@font-face{font-family:Plex;font-weight:700;src:url(IBMPlexSansArabic-Bold.ttf)}
@page{size:1080px 1350px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{background:#0C0C0E;color:#F2EEE6;font-family:Plex;-webkit-print-color-adjust:exact}
.pg{width:1080px;height:1350px;padding:88px 88px 0;position:relative;overflow:hidden;break-after:page;background:#0C0C0E}.pg:last-child{break-after:auto}
.top,.foot{display:flex;justify-content:space-between;font-size:24px;color:#9C9890}.top b{color:#E6B84C}
.foot{position:absolute;bottom:56px;left:88px;right:88px}
em{font-style:normal;color:#E6B84C}h1{font-size:128px;line-height:1.2;margin-top:64px}h2{font-size:78px;line-height:1.28;margin-top:60px}
h3{font-size:36px;line-height:1.4}.lead{font-size:34px;line-height:1.65;color:#BDB8AE;margin-top:22px}.note{font-size:27px;line-height:1.65;color:#9C9890;margin-top:38px}
b{font-weight:700}p b{color:#F2EEE6}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:56px;align-items:start}
.panel{background:#1B1B1F;border:2px solid #303036;border-radius:18px;overflow:hidden}.ph{padding:18px 24px;font-size:26px;font-weight:600;border-bottom:2px solid #303036;color:#BDB8AE}
.r{display:flex;align-items:center;height:72px;border-bottom:1px solid #2A2A2F;font-size:28px}.r:last-child{border:0}
.eye{width:64px;height:100%;display:flex;align-items:center;justify-content:center;flex:none}.ic{flex:none;padding:0 18px;display:flex}.r svg{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:1.8}.gp .nm{font-weight:700}.sel{background:#3A3323}
.dim{color:#8B8880}.hot{border-color:#E6B84C}.hot .ph{color:#E6B84C}.cov .r{height:70px}.cov .hot .r{height:84px}.cov{margin-top:48px}
.qs{margin-top:48px}.qs div{padding:36px 0;border-top:2px solid #303036}.qs h3{font-size:50px}.qs p{font-size:33px;line-height:1.6;color:#BDB8AE;margin-top:8px}
table{width:100%;margin-top:48px;border-collapse:collapse;font-size:36px}td,th{padding:24px 0;border-bottom:2px solid #303036;text-align:right;width:50%}th{font-size:26px;font-weight:600;color:#9C9890}td.bad{color:#8B8880;text-decoration:line-through;text-decoration-color:#E5534B;text-decoration-thickness:3px;text-align:right}td.ok{font-weight:700}
.tips{margin-top:44px;font-size:32px;line-height:1.9;color:#BDB8AE}
kbd{font-family:Plex;font-weight:600;background:#F2EEE6;color:#0C0C0E;border-radius:10px;padding:6px 18px;font-size:28px;box-shadow:0 5px 0 #A39E93;white-space:nowrap;display:inline-block;line-height:1.5}
.keys{display:inline-flex;align-items:center;gap:12px}.keys i{font-style:normal;color:#9C9890;font-size:28px}.big{margin-top:30px}.big kbd{font-size:56px;padding:12px 40px;border-radius:16px}
.mid{margin-top:48px}.mid .r{height:66px}.side h3{margin-top:26px}.side h3:first-child{margin-top:0}.side p{font-size:29px;line-height:1.6;color:#BDB8AE}
.cols{margin-top:50px}.c{display:grid;grid-template-columns:130px 1fr auto 130px;align-items:center;gap:32px;height:128px;border-bottom:2px solid #303036}.c span{height:84px;border-radius:14px}.c h3{font-size:44px}.c p{font-size:32px;color:#BDB8AE}.c small{font-size:26px;color:#9C9890;text-align:left}
.sh{margin-top:28px}.s kbd{font-size:25px;padding:3px 16px}.sh+.note{margin-top:24px}.s{display:flex;justify-content:space-between;align-items:center;height:78px;border-bottom:2px solid #303036;font-size:33px}
.full{margin-top:36px}.full .r{height:52px;font-size:25px}.full .panel{height:752px}.full+.note{margin-top:22px}
.art{height:752px;background:#F3E3C3;border-radius:18px;position:relative;color:#3A1D12;overflow:hidden;text-align:center}.lq{font-weight:700;font-size:38px;margin-top:32px;color:#C2402A}.bt{font-weight:700;font-size:78px;line-height:1.15;margin-top:12px}.sb{font-size:28px;margin-top:14px}
.bg{position:absolute;bottom:144px;left:50%;width:270px;margin-left:-135px;filter:drop-shadow(0 24px 14px #0004)}.bg i{display:block;margin:0 auto 5px}.bg i:nth-child(1){height:96px;border-radius:135px 135px 20px 20px;background:#D98B3A}.bg i:nth-child(2){height:22px;width:290px;margin-right:-10px;border-radius:11px;background:#5E9E4A}.bg i:nth-child(3){height:44px;border-radius:14px;background:#5B2E1C}.bg i:nth-child(4){height:48px;border-radius:12px 12px 36px 36px;background:#D98B3A}
.btn{position:absolute;bottom:40px;left:50%;transform:translateX(-50%);background:#C2402A;color:#fff;font-weight:700;font-size:32px;line-height:1;padding:24px 48px;border-radius:40px;white-space:nowrap}
.ck{margin-top:44px}.ck p{display:flex;gap:26px;align-items:center;height:94px;border-bottom:2px solid #303036;font-size:34px}.ck i{width:42px;height:42px;border:3px solid #E6B84C;border-radius:9px;flex:none}
.end{margin-top:44px}.end h3{font-size:42px;color:#E6B84C}.end p{font-size:31px;color:#BDB8AE}
'''
open('guide.html','w').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>دليل ترتيب الطبقات</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
from playwright.sync_api import sync_playwright as S
import os
from PIL import Image
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1350})
    g.goto('file://'+os.getcwd()+'/guide.html');g.evaluate('document.fonts.ready')
    print(g.evaluate('''[...document.querySelectorAll('.pg')].map(s=>{const f=s.querySelector('.foot').getBoundingClientRect().top;let m=0;[...s.children].forEach(c=>{if(c.className!='foot')m=Math.max(m,c.getBoundingClientRect().bottom)});return Math.round(f-m)})'''), g.evaluate("document.fonts.check('700 20px Plex')"))
    g.pdf(path='دليل-ترتيب-الطبقات.pdf',width='1080px',height='1350px',print_background=True)
import pypdfium2 as q
d=q.PdfDocument('دليل-ترتيب-الطبقات.pdf');print(len(d))
o=Image.new('RGB',(4*540,2*675))
for i in range(len(d)): o.paste(d[i].render(scale=540/d[i].get_width()).to_pil().resize((540,675)),((i%4)*540,(i//4)*675))
o.save('/home/claude/w/g.png')
