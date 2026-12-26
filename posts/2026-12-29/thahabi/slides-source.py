# Carousel S «الذهبي طلع أصفر؟» slides → out/gold/1..5 (.png + .jpg)
import sys
from lay import *
R=lambda n:rd(f'renders/gold_{n}.png')
def pill(o,x,y,w,h=84):return glass(o,x,y,w,h,h//2,depth=26,tint=.12)
def ptxt(x,y,w,t,h=84):return T(x,y,w,h,t,'c','font-size:36px;font-weight:600;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)')
def tones():
    """three real tones sampled from the gold render (dark, mid, light)"""
    im=R('close');hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);m=(hsv[...,1]>90)&(hsv[...,0]>8)&(hsv[...,0]<30)
    px=im[m];l=px.astype(np.float32)@np.array([.11,.59,.30]);q=np.argsort(l)
    out=[]
    for p in (.30,.62,.985):
        i=q[int(p*(len(q)-1))];lo,hi=max(0,i-0),i;out.append(px[q[max(0,int(p*(len(q)-1))-200):int(p*(len(q)-1))+200]].mean(0).astype(int))
    return out
hx=lambda c:'#%02X%02X%02X'%(c[2],c[1],c[0])
def s1():
    o=grad(R('hook'),.85,560,.70,300);o=pill(o,250,1236,200);o=pill(o,630,1236,200)
    shoot('out/gold/1',o,'<h1>الذهبي طلع<br><b>أصفر</b>؟</h1><p class=sub style="top:420px">3 أشياء تخلي الذهبي ذهبي</p>'+ptxt(250,1236,200,'أصفر')+ptxt(630,1236,200,'ذهبي')+FT())
def s2():
    o=grad(R('close'),.97,780,.92,520);o=glass(o,400,418,608,150,40,depth=24,tint=.06,dark=.55);C=tones();xs=(696,438,180);body='<h1>3 درجات<br>مو <b>وحدة</b></h1>'
    for c,x,n in zip(C,xs,('غامق','وسط','فاتح')):
        o=glass(o,x,1010,204,204,102,depth=30,tint=.10);cv2.circle(o,(x+102,1112),70,tuple(int(v) for v in c),-1,cv2.LINE_AA)
        body+=T(x,1226,204,50,n,'c','font-size:34px;font-weight:600')+T(x,1272,204,40,f'<span class=en style="font-size:26px;font-weight:600;color:#BDB7AC">{hx(c)}</span>','c')
    shoot('out/gold/2',o,body+'<p class=sub style="top:430px;left:420px;right:96px">الأصفر لون واحد. الذهبي غامق<br>ووسط وفاتح، جنب بعض.</p>'+FT())
    return C
def s3():
    o=grad(R('white'),.80,520,.75,300);o=pill(o,152,1230,240);o=pill(o,688,1230,240)
    shoot('out/gold/3',o,'<h1>يبي <b>غامق</b> حوله</h1><p class=sub style="top:260px">نفس الذهب: على الأبيض يطفي،<br>وعلى الغامق يضوي.</p>'+ptxt(152,1230,240,'يطفي')+ptxt(688,1230,240,'يضوي')+FT())
def s4():
    o=grad(R('rough'),.85,520,.75,300);o=pill(o,152,1230,240);o=pill(o,688,1230,240)
    shoot('out/gold/4',o,'<h1>لمعة <b>حادة</b></h1><p class=sub style="top:260px">لمعة عريضة ناعمة = بلاستيك.<br>لمعة رفيعة حادة = معدن.</p>'+ptxt(152,1230,240,'بلاستيك')+ptxt(688,1230,240,'معدن')+FT())
def s5():
    b=cv2.GaussianBlur(R('close'),(0,0),24);o=grad((b*.55).astype(np.uint8),.6,400,.6,300)
    rows=(('3 درجات','غامق، وسط، فاتح، جنب بعض','close',(300,420,560,560)),('خلفية غامقة','الذهبي يضوي على الغامق','white',(598,590,420,420)),('لمعة حادة','خط رفيع فاتح على الحافة','rough',(630,580,420,420)))
    ys=(300,516,732);body='<h1 class=m>الذهبي بـ 3 أشياء</h1>'
    for (a,q,n,(cx,cy,cw,ch)),y in zip(rows,ys):
        o=glass(o,72,y,936,192,50,depth=30,tint=.10);im=cv2.resize(R(n)[cy:cy+ch,cx:cx+cw],(160,160),interpolation=cv2.INTER_AREA);o=rrpaste(o,im,88,y+16,36)
        body+=T(290,y,674,192,f'<div><div style="font-size:50px;font-weight:700;line-height:1.3">{a}</div><div style="font-size:36px;font-weight:400;line-height:1.4;color:#E4DFD6">{q}</div></div>','c','justify-content:flex-start;text-align:right')
    o=nun(o,540,1322,.34)
    shoot('out/gold/5',o,body+cta('لمعة','علّق «لمعة» ويوصلك بالخاص ملف فيه 6 تدرجات ذهبي جاهزة للفوتوشوب، وطريقة تركيبها على أي كلمة.',962)+FT('احفظ وشارك'))
for n in (sys.argv[1:] or '12345'):globals()['s'+n]()
