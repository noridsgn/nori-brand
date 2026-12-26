# Carousel U «ستيكرك ينقص غلط؟» slides → out/st/1..5
import sys
from lay import *
R=lambda n:rd(f'renders/st_{n}.png')
def pill(o,x,y,w,h=84):return glass(o,x,y,w,h,h//2,depth=26,tint=.12)
def ptxt(x,y,w,t,h=84,en=False):return T(x,y,w,h,f'<span class=en>{t}</span>' if en else t,'c','font-size:36px;font-weight:600;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)')
P=dict(join=((150,1070,260),(670,1070,260)),spike=((150,700,260),(690,1000,260)))
def s1():
    o=grad(R('hook'),.85,560,.6,260)
    shoot('out/st/1',o,'<h1>ستيكرك ينقص<br><b>غلط</b>؟</h1><p class=sub style="top:420px">3 أشياء قبل لا ترسله للمطبعة</p>'+FT())
def s2():
    o=grad(R('join'),.85,520,.6,260);(a,b,w),(c,d,w2)=P['join'];o=pill(o,a,b,w);o=pill(o,c,d,w2)
    shoot('out/st/2',o,'<h1>حد <b>واحد</b> يجمعه</h1><p class=sub style="top:260px">كل قطعة بروحها تصير ستيكرات صغار تضيع.<br>خل الحد الأبيض يجمع الرسمة بشكل واحد.</p>'+ptxt(a,b,w,'قطع')+ptxt(c,d,w2,'شكل واحد')+FT())
def s3():
    o=grad(R('spike'),.85,520,.6,260);(a,b,w),(c,d,w2)=P['spike'];o=pill(o,a,b,w);o=pill(o,c,d,w2)
    shoot('out/st/3',o,'<h1>لا زوايا <b>رفيعة</b></h1><p class=sub style="top:260px">الشق الضيق والطرف الرفيع ينقطعون أو يرفعون.<br>دوّر خط القص.</p>'+ptxt(a,b,w,'شقوق')+ptxt(c,d,w2,'ناعم')+FT())
def s4():
    o=R('sheet');sc,ss=map(float,open('renders/st_sheet.png.map').read().split());ppu=H/sc;PX=1680;SC=3.4/PX
    m=cv2.imread('cut_good.png',0);cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=len)[:,0,:].astype(np.float32)
    pts=np.stack([W/2+(c[:,0]-PX/2)*SC*ss*ppu,H/2-(PX/2-c[:,1])*SC*ss*ppu],1)
    # dashed magenta cut line, 2 px outside the white edge
    cen=pts.mean(0);v=pts-cen;pts=cen+v*(1+3/np.linalg.norm(v,axis=1,keepdims=True).clip(1))
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))];big=np.zeros((H*4,W*4),np.uint8)
    for i in range(len(pts)-1):
        if int(L[i]//22)%2==0:cv2.line(big,tuple((pts[i]*4).astype(int)),tuple((pts[i+1]*4).astype(int)),255,12,cv2.LINE_AA)
    a=cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA)[...,None]/255.;o=U(F(o)*(1-a)+np.array([.55,0,.93])*a)
    o=grad(o,.88,520,.6,260);o=glass(o,612,1196,320,84,42,depth=26,tint=.06,dark=.6)
    shoot('out/st/4',o,'<h1>خط القص <b>بروحه</b></h1><p class=sub style="top:260px">ارسمه بلير بروحه، بلون سبوت،<br>وسمّه مثل ما تطلب المطبعة.</p>'+ptxt(612,1196,320,'CutContour',en=True)+FT())
def s5():
    b=cv2.GaussianBlur(R('join'),(0,0),22);o=grad((b*.7).astype(np.uint8),.5,400,.6,300)
    rows=(('شكل واحد','حد أبيض يجمع كل القطع','join',(590,665,420,420)),('حواف ناعمة','بدون شقوق ولا أطراف رفيعة','spike',(573,515,420,420)),('خط القص بروحه','بلير وبلون سبوت','sheet',(240,420,600,600)))
    ys=(300,516,732);body='<h1 class=m>ستيكر يطلع صح</h1>'
    for (a,q,n,(cx,cy,cw,ch)),y in zip(rows,ys):
        o=glass(o,72,y,936,192,50,depth=30,tint=.10);im=cv2.resize(R(n)[cy:cy+ch,cx:cx+cw],(160,160),interpolation=cv2.INTER_AREA);o=rrpaste(o,im,88,y+16,36)
        body+=T(290,y,674,192,f'<div><div style="font-size:50px;font-weight:700;line-height:1.3">{a}</div><div style="font-size:36px;font-weight:400;line-height:1.4;color:#E4DFD6">{q}</div></div>','c','justify-content:flex-start;text-align:right')
    o=nun(o,540,1322,.34)
    shoot('out/st/5',o,body+cta('ستيكر','علّق «ستيكر» ويوصلك بالخاص ملف فيه قالب خط القص للفوتوشوب، و5 أخطاء ترجّع الستيكر من المطبعة.',962)+FT('احفظ وشارك'))
for n in (sys.argv[1:] or '12345'):globals()['s'+n]()
