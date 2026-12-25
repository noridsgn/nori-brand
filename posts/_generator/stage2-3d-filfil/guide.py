import sys;sys.path.insert(0,'/home/claude/work/g')
import os;os.chdir('/home/claude/work/g')
from lib import *
os.chdir('/home/claude/work/chili')
from words import W
import cv2
from fire import flame
x,y,u=map(float,open('tip.txt').read().split()[1:]);cv2.imwrite('g_match.jpg',flame(cv2.imread('r_match.png'),x,y,u),[1,92])
for n,(a,b) in dict(ext=(230,1270),spoon=(230,1270),box=(230,1270)).items():cv2.imwrite(f'g_{n}.jpg',cv2.imread(f'r_{n}.png')[a:b],[1,92])
g=G('حوّل الكلمة لصورة')
g.pg('<img class="cv" src="g_match.jpg"><div class="cvt"><h1>حوّل الكلمة<br><em>لصورة</em></h1><p class="lead" style="width:430px">3 طرق، و10 كلمات محلولة، ونموذج فاضي لكلمتك.</p></div>','cover')
g.pg('<h2>قبل لا <em>تفتح الفوتوشوب</em></h2><ol class="steps"><li><b>اختار كلمة وحدة.</b> المنتج شنو أهم شي فيه؟ حار، سريع، خفيف. كلمة وحدة بس.</li><li><b>اكتب أول 10 أشياء تذكّرك فيها.</b> بدون تفكير وايد. حار: نار، شمس، طفاية، كبريت، فرن.</li><li><b>مرّرها على الـ 3 طرق.</b> ادمج، بالغ، بدّل. كل طريقة تطلّع لك فكرة وحدة على الأقل.</li><li><b>ارسم كل فكرة بـ 10 ثواني.</b> رسمة صغيرة بالقلم. إذا ما انفهمت صغيرة، ما راح تنفهم كبيرة.</li><li><b>خش الكلمة واسأل واحد.</b> ورّه الرسمة وقوله: «شنو المنتج؟ وشنو فيه؟». إذا جاوب صح، ابدا التصميم.</li></ol><div class="ex2"><h3>الغلطة الشائعة</h3><p>أول فكرة تطلع لك، تطلع لغيرك بعد. حار = نار، كلهم سووها. كمّل للفكرة الخامسة والسادسة، هني تبدي الأفكار القوية.</p></div>')
def way(n,t,img,p,qs,no):
    g.pg(f'<h2><em>{t}</em></h2><p class="lead">{p}</p><div class="ga"><div class="qq">'+''.join(f'<p>{q}</p>' for q in qs)+f'</div><img class="im" src="g_{img}.jpg"></div><div class="ex2"><h3>انتبه</h3><p>{no}</p></div>')
way(1,'ادمج','ext','خذ شيئين، وسوّهم شي واحد. المنتج + الشي اللي يعطي إحساسه.',('شنو الشي اللي يذكّرني بالكلمة؟','شنو الشكل المشترك بينه وبين منتجي؟ الاثنين طوال؟ مدورين؟','أي جزء من الاثنين لازم يبقى عشان ينعرفون؟'),'لازم الاثنين ينعرفون من أول نظرة. إذا واحد ضاع، الفكرة ضاعت.')
way(2,'بالغ','spoon','خل النتيجة أكبر من الواقع. لا تورّي المنتج، ورّي شنو سوّى.',('شنو يصير لو زاد عن حده؟','منو أو شنو يتأثر فيه؟ القفشة، الطاولة، الباب؟','شنو أغرب نتيجة، بس للحين تنفهم؟'),'بالغ بشي واحد بس، والباجي كله عادي. إذا كل شي غريب، محد يلاحظ الفكرة.')
way(3,'بدّل','box','خذ شي كلهم يعرفونه، وشيل منه قطعة، وحط منتجك مكانها.',('شنو شي كلهم يعرفونه وله علاقة بالكلمة؟','أي قطعة فيه تشبه منتجي بالشكل؟','إذا بدلتها، للحين ينعرف الشي الأصلي؟'),'بدّل قطعة وحدة بس، وخل حجمها ومكانها مثل الأصلي.')
def tab(a,b):
    return '<div class="wt">'+''.join(f'<div class="w"><h3>{w}</h3><p><b>ادمج</b>{x}</p><p><b>بالغ</b>{y}</p><p><b>بدّل</b>{z}</p></div>' for w,x,y,z in W[a:b])+'</div>'
g.pg('<h2>10 كلمات <em>محلولة</em></h2>'+tab(0,5),'t');g.pg('<h2>كمّل <em>الـ 10</em></h2>'+tab(5,10)+'<p class="no">خذها بداية لأفكارك، مو نهاية. غيّرها على منتجك.</p>','t')
ln='<i></i>'
g.pg('<h2>كلمتك <em>انت</em></h2><p class="lead">اطبع الصفحة، أو اكتب فوقها بالفوتوشوب.</p><div class="fm"><div class="two"><p><b>المنتج</b><i></i></p><p><b>الكلمة</b><i></i></p></div><p><b>أشياء تذكّرني فيها</b><i></i><i></i></p><div class="sk"><div><b>ادمج</b></div><div><b>بالغ</b></div><div><b>بدّل</b></div></div><p><b>أي وحدة انفهمت بدون كلام؟</b><i></i></p></div><div class="ex2"><h3>فحص 3 ثواني</h3><p>ورّها لواحد 3 ثواني وخشّها. إذا قال الكلمة بنفسه، الفكرة ضبطت.</p></div>')
P=open('prompts.txt').read().split('\n\n');pr=[p.split('\n',1) for p in P if p[:2] in('1)','2)','3)')]
g.pg('<h2>برومبتات <em>الصورة</em></h2><p class="lead">غيّر اللي بين القوسين بس. والنص جاهز للنسخ بملف ثاني بنفس الفولدر.</p>'+''.join(f'<div class="pr"><h3>{a[3:]}</h3><p>{b}</p></div>' for a,b in pr)+'<p class="no"><b>الكلام حطه بنفسك:</b> اطلب الصورة بدون نص، واكتب العنوان بالفوتوشوب.</p><div class="end"><h3>جرّبها على منتج عندك</h3><p>وإذا طبقتها، منشن <bdi dir="ltr">@nori.dsgn</bdi> بالستوري ونشوف شغلك.</p><p class="tiny">«لسعة» براند وهمي سويناه للتوضيح.</p></div>')
g.out('حوّل الكلمة لصورة','g','''.cover{background:#4a0603}.cv{position:absolute;left:-340px;bottom:-330px;width:1420px}.cover:after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(43,3,2,.75) 0,rgba(58,4,3,0) 40%,rgba(58,4,3,0) 75%,#2b0302 100%)}.cover .top,.cover .foot,.cvt{z-index:2}.cover .top{position:relative}.cover .top,.cover .foot{color:#EBCFB8}.cvt{position:relative;margin-top:40px}.cvt h1{margin:0}.cvt .lead{color:#FBF1E2}
.ga{display:grid;grid-template-columns:1fr 520px;gap:40px;margin-top:26px;align-items:center}.im{width:520px;height:640px;object-fit:cover;border-radius:18px;display:block}.qq p:last-child{border:0}.qq p{font-size:32px;line-height:1.5;padding:26px 40px 26px 0;border-bottom:2px solid #303036;position:relative}.qq p:before{content:"؟";color:#E6B84C;font-weight:700;position:absolute;right:0}
.wt{margin-top:8px}.w{display:grid;grid-template-columns:150px 1fr;padding:15px 0;border-bottom:2px solid #303036;align-items:center}.w h3{grid-row:1/4;font-size:50px;color:#E6B84C}.w p{font-size:28px;line-height:1.6;color:#D8D2C6}.w b{display:inline-block;width:90px;color:#8E8A82;font-weight:600}
.fm{margin-top:18px}.fm p{margin-top:20px;font-size:30px}.fm i{display:block;height:58px;border-bottom:3px dotted #6b675f}.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}.sk{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}.sk div{height:262px;border:3px solid #55555E;border-radius:16px;padding:14px 20px;font-size:30px;color:#E6B84C}''')
