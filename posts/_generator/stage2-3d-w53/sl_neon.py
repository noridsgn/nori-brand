# Carousel T «لوقوك نيون؟» slides → out/neon/1..5
import sys
from lay import *
def bloom(img,k=1.0,th=.55):
    f=F(img);b=np.clip(f-th,0,1)/(1-th);g=sum(cv2.GaussianBlur(b,(0,0),s)*w for s,w in ((5,.55),(16,.5),(46,.45),(110,.3)))
    return U(screen(f,np.clip(g*k,0,1)))
R=lambda n:rd(f'renders/neon_{n}.png')
def pill(o,x,y,w,h=84):return glass(o,x,y,w,h,h//2,depth=26,tint=.12)
def ptxt(x,y,w,t,h=84):return T(x,y,w,h,t,'c','font-size:36px;font-weight:600;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)')
def s1():
    o=grad(bloom(R('on'),1.1),.6,480,.6,260)
    shoot('out/neon/1',o,'<h1>لوقوك<br><b>نيون</b>؟</h1><p class=sub style="top:420px">3 فحوصات قبل لا ترسله للمحل</p>'+FT())
def s2():
    o=grad(bloom(R('fill'),1.0),.75,520,.6,260);o=pill(o,180,1010,240);o=pill(o,660,1010,240)
    shoot('out/neon/2',o,'<h1>خط، مو <b>تعبئة</b></h1><p class=sub style="top:260px">النيون أنبوب واحد يمشي.<br>ارسم اللوقو بخط، مو أشكال معبّاة.</p>'+ptxt(180,1010,240,'تعبئة')+ptxt(660,1010,240,'خط')+FT())
def s3():
    o=grad(bloom(R('blob'),1.35,.5),.75,520,.6,260);o=pill(o,180,1010,240);o=pill(o,660,1010,240)
    shoot('out/neon/3',o,'<h1>وسّع <b>الفراغات</b></h1><p class=sub style="top:260px">الخطوط القريبة تذوب بالضو وتصير بقعة.<br>شيل التفاصيل الصغيرة.</p>'+ptxt(180,1010,240,'بقعة')+ptxt(660,1010,240,'واضح')+FT())
def s4():
    o=grad(R('day'),.92,560,.7,280);o=glass(o,160,1010,280,84,42,depth=26,tint=.06,dark=.6);o=glass(o,640,1010,280,84,42,depth=26,tint=.06,dark=.6)
    shoot('out/neon/4',o,'<h1>بالنهار <b>طافي</b></h1><p class=sub style="top:260px">الأنابيب بالنهار رمادية.<br>حط لوح غامق وراها عشان ينقرا.</p>'+ptxt(160,1010,280,'بدون لوح')+ptxt(640,1010,280,'مع لوح')+FT())
def s5():
    b=cv2.GaussianBlur(bloom(R('on'),1.1),(0,0),22);o=grad((b*.6).astype(np.uint8),.5,400,.6,300)
    rows=(('خط واحد','ارسم اللوقو أنبوب يمشي','fill',(600,560,420,420)),('فراغات واسعة','الخطوط القريبة تصير بقعة','blob',(160,560,420,420)),('لوح وراه','عشان ينقرا بالنهار','day',(600,560,420,420)))
    ys=(300,516,732);body='<h1 class=m>نيون ينقرا</h1>'
    for (a,q,n,(cx,cy,cw,ch)),y in zip(rows,ys):
        src=bloom(R(n),1.0) if n!='day' else R(n)
        o=glass(o,72,y,936,192,50,depth=30,tint=.10);im=cv2.resize(src[cy:cy+ch,cx:cx+cw],(160,160),interpolation=cv2.INTER_AREA);o=rrpaste(o,im,88,y+16,36)
        body+=T(290,y,674,192,f'<div><div style="font-size:50px;font-weight:700;line-height:1.3">{a}</div><div style="font-size:36px;font-weight:400;line-height:1.4;color:#E4DFD6">{q}</div></div>','c','justify-content:flex-start;text-align:right')
    o=nun(o,540,1322,.34)
    shoot('out/neon/5',o,body+cta('نيون','علّق «نيون» ويوصلك بالخاص ملف فيه 6 فحوصات قبل ما ترسل لوقوك لمحل النيون، وطريقة تحويله لخط واحد.',962)+FT('احفظ وشارك'))
for n in (sys.argv[1:] or '12345'):globals()['s'+n]()
