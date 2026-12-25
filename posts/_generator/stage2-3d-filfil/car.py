import sys
from slides import *
from fire import flame
R=lambda n:rd(f'r_{n}.png')
def eq(o,x,y,w,h=112):return glass(o,x,y,w,h,h//2,depth=30,tint=.13)
def lab(x,y,w,h,parts):return T(x,y,w,h,parts,'c','font-size:40px;font-weight:700;gap:20px;color:#fff;text-shadow:0 2px 10px rgba(60,0,0,.55)')
OP=lambda t:f'<span style="color:#F3C24E;font-size:50px;line-height:1">{t}</span>'
def two(a,q,y=1232):return f'<p class=sub style="top:{y}px;font-size:35px;line-height:1.5;color:#FBF1E2">{a}<br><b>اسأل:</b> {q}</p>'
def s1():
    x,y,u=map(float,open('tip.txt').read().split()[1:]);o=flame(R('match'),x,y,u);o=grad(o,.55,520,.62,300)
    shoot('out/1',o,'<h1>قول «<b>حار</b>»<br>بدون ما تكتبها</h1><p class=sub style="top:404px;right:76px;left:560px;font-size:36px"></p>'+T(600,1236,408,110,'3 طرق تحوّل أي كلمة<br>لفكرة بوستر','c','justify-content:flex-start;text-align:right;font-size:38px;line-height:1.45;font-weight:600;color:#FBF1E2')+FT())
def s2():
    o=grad(R('ext'),.72,430,.93,430);x,y,w=560,1078,448;o=eq(o,x,y,w)
    shoot('out/2',o,'<h1><b>ادمجه</b> بشي ثاني</h1>'+lab(x,y,w,112,f'<span>شطة</span>{OP("+")}<span>طفاية</span>')+two('الحار يبي طفاية. فصارت الغرشة نفسها طفاية.','شنو الشي اللي يذكّرني بالكلمة؟')+FT())
def s3():
    o=grad(R('spoon'),.72,430,.93,430);x,y,w=600,1078,408;o=eq(o,x,y,w)
    shoot('out/3',o,'<h1><b>بالغ</b> بالنتيجة</h1>'+lab(x,y,w,112,f'<span>حار</span>{OP("×")}<span>100</span>')+two('حار لدرجة إنه ذوّب القفشة.','شنو يصير لو زاد عن حده؟')+FT())
def s4():
    o=grad(R('box'),.80,430,.93,430);x,y,w=72,1088,396;o=eq(o,x,y,w)
    shoot('out/4',o,'<h1><b>بدّل</b> قطعة وحدة</h1>'+lab(x,y,w,112,f'<span>الراس</span>{OP("←")}<span>فلفل</span>')+two('علبة كبريت عادية. بس تغيّر راس العود.','شنو أشيل، وأحط المنتج مكانه؟')+FT())
def s5():
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);k=np.exp(-(((xx-760)/760)**2+((yy-560)/620)**2))[...,None];o=(np.array([4,5,52])*(1-k)+np.array([10,22,150])*k).astype(np.uint8)
    C=(('ext',(250,250,640,640)),('spoon',(170,470,560,560)),('box',(330,560,520,520)));ys=(330,546,762);body='<h1 class=m>أي كلمة، <b>3 أسئلة</b></h1>'
    for (n,(cx,cy,cw,ch)),y,(a,q) in zip(C,ys,(('ادمج','شنو يذكّرني فيها؟'),('بالغ','شنو يصير لو زادت؟'),('بدّل','شنو أحط المنتج مكانه؟'))):
        o=glass(o,72,y,936,192,50,depth=30,tint=.10);im=cv2.resize(R(n)[cy:cy+ch,cx:cx+cw],(160,160),interpolation=cv2.INTER_AREA);o=rrpaste(o,im,88,y+16,36)
        body+=T(290,y,674,192,f'<div><div style="font-size:52px;font-weight:700;color:#F3C24E;line-height:1.3">{a}</div><div style="font-size:38px;font-weight:600;line-height:1.4">{q}</div></div>','c','justify-content:flex-start;text-align:right')
    o=nun(o,540,1322,.34)
    shoot('out/5',o,body+cta('فلفل','علّق «فلفل» ويوصلك بالخاص ملف فيه <b>10 كلمات محلولة</b>، ونموذج فاضي لكلمتك.',988)+FT('احفظ وشارك'))
for n in (sys.argv[1:] or '12345'):globals()['s'+n]()
