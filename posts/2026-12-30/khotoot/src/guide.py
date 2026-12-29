import os
from playwright.sync_api import sync_playwright
W=os.getcwd();P='/home/claude/work/g/fonts/'
ff=''.join(f"@font-face{{font-family:Plex;font-weight:{w};src:url('file://{P}{n}.ttf')}}" for w,n in((400,'Regular'),(600,'SemiBold'),(700,'Bold')))
K='https://ko-type.com/products/'
F=[(1,'Rubbama','<bdi>Hey Porter!</bdi>','عريض وثقيل، للكلمة الوحدة الكبيرة',K+'rubbama-typeface'),(2,'Momken','<bdi>K.Mrghani</bdi> + <bdi>Boharat</bdi>','حروفه ممدودة، للجو الهادي والسينمائي',K+'momken-typeface'),(3,'Zafran','<bdi>Boharat</bdi>','مايل وسريع، للرياضة والحركة',K+'zafran-typeface'),(4,'Zaatar','<bdi>Boharat</bdi> + <bdi>Hey Porter!</bdi>','سطره مايل، خله كبير وبكلمة أو كلمتين',K+'zaatar-typeface'),(5,'Najma 212','<bdi>Salah Eddine Lachkar</bdi>','زوايا حادة، للفعاليات والأغلفة','https://github.com/artpumpkin/najma-212')]
rows=''.join(f'<div class="r"><img src="file://{W}/pub/{i}.jpg"><div class="b"><h2 dir="ltr">{n}</h2><p>{d}</p><p class="s">تصميم {c}</p></div><a href="{u}">افتح الصفحة</a></div>' for i,n,c,d,u in F)
def li(x): return ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in x)
H=f'''<meta charset=utf8><style>{ff}@page{{size:1080px 1440px;margin:0}}*{{box-sizing:border-box;margin:0}}body{{direction:rtl;font-family:Plex;color:#F6F1E7;background:#0C0C0E}}
section{{width:1080px;height:1440px;padding:72px;position:relative;page-break-after:always;overflow:hidden}}section:last-child{{page-break-after:auto}}h1{{font-size:76px;line-height:1.3;font-weight:700}}.sub{{font-size:32px;line-height:1.6;color:#C2B69F;margin:6px 0 34px}}
.r{{display:flex;gap:32px;align-items:center;padding:18px 0}}.r img{{width:132px;height:176px;border-radius:16px}}.b{{flex:1}}h2{{font-size:42px;line-height:1.3;text-align:right}}p{{font-size:28px;line-height:1.6}}.s{{color:#C2B69F;font-size:24px}}
a{{background:#F6F1E7;color:#0C0C0E;text-decoration:none;font-weight:600;font-size:28px;padding:16px 30px;border-radius:99px;white-space:nowrap}}
h3{{font-size:42px;color:#E6B84C;margin:20px 0 4px}}ul{{list-style:none;padding:0}}li{{padding:9px 0;font-size:30px;line-height:1.55}}li b{{display:block}}li span{{color:#D8D2C6}}.f{{position:absolute;bottom:56px;right:72px;left:72px;display:flex;justify-content:space-between;font-size:24px;color:#C2B69F}}</style>
<section><h1>5 خطوط تشيل البوستر</h1><p class="sub">طق «افتح الصفحة» ونزّل الخط من صاحبه.</p>{rows}<div class="f"><span>نوري | NORI</span><span dir="ltr">@nori.dsgn</span></div></section>
<section><h1>قبل ما تستعملهم</h1><h3>التنزيل</h3><ul>{li([('الأربعة اللي من KO-TYPE','اختار Free (-$1)، بعدها Add to Bag، وخلّص الطلب. المجموع لازم يكون 0.'),('Najma 212','طق الزر الأخضر Code، بعدها Download ZIP. الخط داخل فولدر fonts.'),('ما طلع بالفوتوشوب؟','فك الضغط، افتح ملف الخط، وطق Install. بعدها سكّر الفوتوشوب وبطله.')])}</ul>
<h3>الرخصة</h3><ul>{li([('خطوط KO-TYPE','مجانية لشغلك الشخصي. اكتب اسم المصمم، ولا تعيد نشر الملف ولا تعدّل عليه. لشغل عميل، تأكد من رخصة الخط من موقعهم أول.'),('Najma 212','رخصته مفتوحة (OFL)، وتقدر تستعمله بشغل العميل.')])}</ul>
<h3>شلون يطلع حلو</h3><ul>{li([('كلمة أو كلمتين بس','هذي خطوط عناوين. الكلام الصغير خله بخط هادي.'),('خط واحد منهم بالبوستر','لا تحط اثنين مع بعض، كل واحد يبي الانتباه له.')])}</ul><div class="f"><span>نوري | NORI</span><span dir="ltr">@nori.dsgn</span></div></section>'''
open('g.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();g.goto(f'file://{W}/g.html');g.wait_for_timeout(500);g.pdf(path='دليل-5-خطوط.pdf',width='1080px',height='1440px',print_background=True)
