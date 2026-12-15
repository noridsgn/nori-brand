from slides import *
D='out/thu/';J={k:rd(f'f/jar_{k}.png') for k in('front','side','back','hero','top')}
def dia(x,y,w,h,ang):
    """top view: where the lamp sits around the product"""
    import math
    cx,cy=w/2,h/2-6;R=78;a=math.radians(ang);lx,ly=cx+R*math.cos(a),cy-R*math.sin(a)
    p=math.atan2(cy-ly,cx-lx);pts=' '.join(f'{lx+150*math.cos(p+d):.0f},{ly+150*math.sin(p+d):.0f}' for d in(-.30,.30))
    return f'<svg class=a style="left:{x}px;top:{y}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><radialGradient id="r" gradientUnits="userSpaceOnUse" cx="{lx}" cy="{ly}" r="150"><stop offset="0" stop-color="#FFD98A" stop-opacity=".95"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient><clipPath id="c"><rect width="{w}" height="{h}" rx="40"/></clipPath></defs><g clip-path="url(#c)"><polygon points="{lx:.0f},{ly:.0f} {pts}" fill="url(#r)"/></g><circle cx="{cx}" cy="{cy}" r="27" fill="#C9761A" stroke="#F6F2EA" stroke-width="4"/><circle cx="{lx}" cy="{ly}" r="15" fill="#FFE2A0"/><g transform="translate({cx-20},{h-46})"><rect width="40" height="27" rx="6" fill="#F6F2EA"/><circle cx="20" cy="13" r="8" fill="#0C0C0E"/><rect x="12" y="-6" width="16" height="8" fill="#F6F2EA"/></g></svg>'
def en(y,s):return T(72,y-30,936,36,'<span class=lb style="font-size:26px">الجملة الجاهزة للذكاء الاصطناعي</span>')+T(72,y+14,936,74,f'<span class="en" style="font-size:33px;color:#0C0C0E">{s}</span>','c','background:#E6B84C;border-radius:39px')
J['side']=U(np.clip(F(J['side'])*1.55,0,1)**.86);J['top']=U(np.clip(F(J['top'])*1.25,0,1)**.92)
S,DY=1.06,66
def P(k,dx=0,s=S,dy=DY):return place(J[k],s,dx,dy)[0]
# 1
a,b=P('front'),P('hero');o=b.copy();o[:,:540]=a[:,:540];o=grad(o,1.0,760,.8,260);k=np.clip((600-np.arange(H))/150,0,1)[:,None,None]*.62;o=(o*(1-k)+12*k).astype(np.uint8);cv2.line(o,(540,470),(540,H),(76,184,230),5,cv2.LINE_AA)
o=glass(o,60,1226,250,78,39,tint=.0,dark=.6);o=glass(o,770,1226,250,78,39)
shoot(D+'1',o,'<h1>ليش منتجك<br>يبين <b>رخيص؟</b></h1><p class=sub style="top:402px">نفس البرطمان ونفس الكاميرا. بس الإضاءة تغيّرت.</p>'+T(60,1226,250,78,'<span class=lb>نور من قدام</span>')+T(770,1226,250,78,'<span class="lb g">نور من ورا</span>')+FT())
def one(n,k,h,sub,use,eng,ang,top=.85):
    o=grad(P(k,-120,.90,-92),top,470,.93,470);o=glass(o,770,452,250,250,48)
    shoot(D+n,o,f'<h1>{h}</h1>'+dia(770,452,250,250,ang)+T(770,706,250,50,'<span class=lb>مكان اللمبة</span>')+f'<p class=sub style="top:1092px;color:#F6F2EA">{sub}<br><b>ينفع مع:</b> {use}</p>'+(en(1248,eng) if eng else '')+FT())
o=grad(P('front',-120,.90,-92),.93,500,1.0,560);o=glass(o,770,452,250,250,48,tint=.0,dark=.55)
shoot(D+'2',o,'<h1>من قدام <b style="color:#FF7A6B">يذبحه</b></h1>'+dia(770,452,250,250,-62)+T(770,712,250,50,'<span class=lb style="color:#0C0C0E">مكان اللمبة</span>')+'<p class=sub style="top:1140px;font-size:40px;color:#F6F2EA">النور الأمامي يمسح الظل، فيطلع المنتج مسطح.<br>وهذا اللي يسويه فلاش التلفون.</p>'+FT())
one('3','side','من الجنب <b>يبين شكله</b>','نص مضوي ونص داكن، فتحس إنه مجسم صج.','الساعات، العلب، والجلد.','side lighting, dark background, soft shadow',180)
one('4','back','من ورا <b>يشعل لونه</b>','النور يمر من داخل المنتج، فيضوي من قلبه.','العسل، العصير، والعطور.','backlit, warm glow, rim light on the edges',90)
# 5: 2x2 proof sheet
o=cv2.GaussianBlur(P('hero',0,1.5),(0,0),50);o=(o*.4).astype(np.uint8);bd='';w,h=459,330
for (k,t),(x,y) in zip((('side','من الجنب: الشكل'),('back','من ورا: اللون'),('top','من فوق: الفخامة'),('front','من قدام: لا')),((549,268),(72,268),(549,616),(72,616))):
    im=J[k];c=cv2.resize(im[545:545+int(1080*h/w),:],(w,h),interpolation=cv2.INTER_AREA);o=rrpaste(o,c,x,y,34);o=glass(o,x+18,y+h-76,w-36,60,30,tint=.04,dark=.5);bd+=T(x+18,y+h-76,w-36,60,f'<span class="lb {"g" if k!="front" else ""}" style="font-size:30px">{t}</span>')
shoot(D+'5',nun(o,540,1272,.40),'<h1 class=m>وين <b>تحط اللمبة؟</b></h1>'+bd+cta('إضاءة','علّق «إضاءة» ويوصلك بالخاص ملف فيه 5 إضاءات وجملها الجاهزة.',976)+FT('احفظ وشارك'))
