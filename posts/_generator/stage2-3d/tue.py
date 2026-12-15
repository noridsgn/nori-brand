from slides import *
import re
mub=rd('f/mub.png');mask=rd('f/mask.png');kr=rd('f/kraft.png')
co=np.float32(eval(re.search(r'\[\[.*\]\]',open('f/corn.txt').read())[0]))
D='out/tue/'
# 1
b,M=place(mub,.86,0,112);x,y,w,h=130,440,820,400
co0=M@np.array([545,700,1]);bx,by=int(co0[0]),int(co0[1])
sm=smoke(1000,430,8);s=np.zeros((h,w,3),np.uint8);sx=bx-x-500;top0=by-y-430+14
for yy in range(430):
    Y=top0+yy
    if 0<=Y<h:
        xs=np.arange(1000)+sx;k=(xs>=0)&(xs<w);s[Y,xs[k]]=(sm[yy,k]*min(1,(430-yy)/60)).astype(np.uint8)
ds=s.astype(np.float32)/255
b=grad(b,.75,480,.7,240);z=F(b[y:y+h,x:x+w]);bl=U(screen(z,ds));half=bx-x;raw=s.copy();bl[:,:half]=raw[:,:half];b[y:y+h,x:x+w]=bl
cv2.rectangle(b,(x,y),(x+w,y+h),(255,255,255),3,cv2.LINE_AA)
for a in(x,x+half,x+w):
    for c in(y,y+h//2,y+h):
        if a==x+half and c==y+h//2:continue
        cv2.rectangle(b,(a-9,c-9),(a+9,c+9),(255,255,255),-1);cv2.rectangle(b,(a-9,c-9),(a+9,c+9),(40,30,20),2)
cv2.line(b,(x+half,y),(x+half,y+h),(76,184,230),5,cv2.LINE_AA)
b=glass(b,150,868,200,74,37);b=glass(b,730,868,200,74,37)
shoot(D+'1',b,'<h1>شيل الخلفية<br><b>بدون ما تقصها</b></h1>'+T(150,868,200,74,'<span class=lb>قبل</span>')+T(730,868,200,74,'<span class="lb g">بعد</span>')+FT())
# 2 screen
b,M=place(mub,.78,30,-28);S=cv2.resize(cv2.imread('tex/smoke.png'),(760,845),interpolation=cv2.INTER_AREA);q=M@np.array([545,700,1]);cx,top=int(q[0]),int(q[1])+10;S=(S*np.clip((845-np.arange(845))/70,0,1)[:,None,None]).astype(np.uint8)
full=np.zeros_like(b);yy=top-845;full[max(0,yy):top,cx-380:cx+380]=S[max(0,-yy):];full=(full*np.clip((np.arange(H)-210)/230,0,1)[:,None,None]).astype(np.uint8);b=U(screen(F(b),F(full)));b=grad(b,.82,470,.86,330)
tile=cv2.resize(cv2.imread('tex/smoke.png')[60:,60:840],(236,284),interpolation=cv2.INTER_AREA)
b=glass(b,60,452,268,372,40);b=rrpaste(b,tile,76,468,26);b=glass(b,770,452,250,150,44)
shoot(D+'2',b,'<h1>الأسود <b>يختفي</b></h1>'+T(60,756,268,64,'<span class=lb>الصورة الأصلية</span>')+T(770,458,250,60,'<span class=lb>وضع الدمج</span>')+T(770,506,250,80,'<span class="en g" style="font-size:52px">Screen</span>')+'<p class=sub style="top:1212px">حط الصورة فوق المنتج، وغيّر الوضع. بس.<br><b>ينفع مع:</b> النار، الشرار، المطر، واللمعات.</p>'+FT())
# 3 multiply
b,M=place(kr,.84,-112,-62);c=cv2.perspectiveTransform(co[None],np.vstack([M,[0,0,1]]).astype(np.float32))[0];sk=cv2.imread('tex/sketch.png')
P=cv2.getPerspectiveTransform(np.float32([[90,-60],[1310,-60],[1310,1440],[90,1440]]),c);ink=cv2.warpPerspective(sk,P,(W,H),flags=cv2.INTER_AREA,borderValue=(255,255,255));ink=cv2.GaussianBlur(ink,(0,0),.7)
b=U(multiply(F(b),F(ink)*.96+.04));b=grad(b,.85,430,.86,330);b=glass(b,752,470,268,364,40);b=rrpaste(b,cv2.resize(sk,(236,276),interpolation=cv2.INTER_AREA) if 0 else cv2.resize(sk[:, :],(236,236),interpolation=cv2.INTER_AREA),768,486,26);b=glass(b,752,862,268,150,44)
shoot(D+'3',b,'<h1>الأبيض <b>يختفي</b></h1>'+T(752,740,268,84,'<span class=lb>رسمة على ورقة</span>')+T(752,868,268,60,'<span class=lb>وضع الدمج</span>')+T(752,916,268,80,'<span class="en g" style="font-size:52px">Multiply</span>')+'<p class=sub style="top:1212px">صوّر رسمتك بالتلفون، وحطها فوق المنتج.<br><b>ينفع مع:</b> التواقيع، الأختام، والرسم باليد.</p>'+FT())
# 4 color
b=cv2.GaussianBlur(place(mub,1.5)[0],(0,0),60);b=(b*.45).astype(np.uint8);b=grad(b,.5,400,.5,300);mk=cv2.GaussianBlur(mask,(0,0),.8)/255.
cols=[None,(98,120,18),(150,84,20)];hexs=['الأصل','أخضر','أزرق']
def recol(c):
    if c is None:return mub
    v=color(F(mub),np.float32(c)/255);k=1.45 if 1 else 1;return U(F(mub)*(1-mk)+np.clip(v*k,0,1)*mk)
pw,ph,gx=300,800,18;x0=72;bd=''
for i,c in enumerate(cols):
    im=recol(c);t=.515;tw=cv2.resize(im,None,fx=t,fy=t,interpolation=cv2.INTER_AREA);cxp=int(545*t);crop=tw[:, :]
    H0=crop.shape[0];canvas=cv2.resize(cv2.GaussianBlur(crop,(0,0),30),(pw,ph));xs=max(0,cxp-pw//2);sub=crop[:,xs:xs+pw];yo=ph-H0-10
    top=sub[0:1].repeat(yo,0) if yo>0 else sub[:0];botr=ph-yo-H0;bo=sub[-1:].repeat(botr,0);pan=np.vstack([top,sub,bo])
    X=x0+(2-i)*(pw+gx);b=rrpaste(b,pan,X,310,40);b=glass(b,X+50,346,200,70,35);bd+=T(X+50,346,200,70,f'<span class=lb>{hexs[i]}</span>')
b=glass(b,72,1140,250,86,43)
shoot(D+'4',b,'<h1>اللون <b>يتغير</b></h1>'+bd+T(72,1140,250,86,'<span class="en g" style="font-size:46px">Color</span>')+'<p class=sub style="top:1148px;right:76px;left:350px;font-weight:600;color:#F6F2EA;font-size:42px">والظل واللمعة يظلون</p>'+'<p class=sub style="top:1226px">لوّن فوق المنتج بطبقة يديدة، وغيّر الوضع.<br><b>ينفع مع:</b> نسخ الألوان لنفس المنتج.</p>'+FT())
# 5
b=cv2.GaussianBlur(U(screen(F(place(mub,1.35,0,160)[0]),F(cv2.resize(cv2.imread('tex/smoke.png'),(W,H))))),(0,0),34);b=(b*.5).astype(np.uint8);ys=(330,520,710)
b=nun(b,540,1268,.42)
for yy in ys:b=glass(b,72,yy,936,164,50)
bd=''
for yy,(a,e,k) in zip(ys,(('الأسود يختفي','Screen','Shift + Alt + S'),('الأبيض يختفي','Multiply','Shift + Alt + M'),('اللون يتغير','Color','Shift + Alt + C'))):
    bd+=T(540,yy,424,164,f'<span style="font-size:54px;font-weight:700">{a}</span>','c','justify-content:flex-start')+T(110,yy+24,400,70,f'<span class="en g" style="font-size:50px">{e}</span>','c','justify-content:flex-end')+T(110,yy+92,400,44,f'<span class=en style="font-size:27px;font-weight:600;color:#D8D2C6">{k}</span>','c','justify-content:flex-end')
shoot(D+'5',b,'<h1 class=m>احفظ <b>هالثلاثة</b></h1>'+bd+cta('دمج','علّق «دمج» ويوصلك بالخاص ملف فيه 6 أوضاع ومثال لكل واحد.',930)+FT('احفظ وشارك'))
