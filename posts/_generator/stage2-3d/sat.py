from slides import *
D='out/sat/';C={k:rd(f'f/card_{k}.png') for k in('cover','foil','emboss','uv','edge')}
for k,g in(('cover',1.3),('foil',1.18),('emboss',1.1),('edge',1.35)):C[k]=U(np.clip(F(C[k])*g,0,1))
o=grad(place(C['cover'],0.90,0,118)[0],.85,520,.75,220)
shoot(D+'1',o,'<h1>كرت بزنس<br><b>محد يقطّه</b></h1><p class=sub style="top:402px">3 لمسات طباعة تحسها بإيدك قبل عينك.</p>'+FT())
def one(n,k,h,eng,ar,sub,use,dy=-62,dx=0,s=1.0):
    o=grad(place(C[k],s,dx,dy)[0],.8,440,.93,480);o=glass(o,72,330,430,170,50)
    shoot(D+n,o,f'<h1>{h}</h1>'+T(72,338,430,84,f'<span class="en g" style="font-size:46px">{eng}</span>')+T(72,414,430,64,f'<span class=lb>{ar}</span>')+f'<p class=sub style="top:1120px;font-size:38px;color:#F6F2EA">{sub}</p><p class=sub style="top:1190px;font-size:38px"><b>حطها على:</b> {use}</p>'+FT())
one('2','foil','ذهبي <b>يلمع صج</b>','Foil','بصمة ذهبية','ورق معدني ينضغط بالحرارة، مو حبر أصفر.','اللوقو بس. كل ما قلّت، بانت أفخم.')
one('3','emboss','بارز <b>بدون حبر</b>','Emboss','طباعة بارزة','الورق نفسه يرتفع، والضو والظل يرسمونه.','الأشكال العريضة، مو الخطوط الرفيعة.')
one('4','uv','أسود <b>فوق أسود</b>','Spot UV','لمعة موضعية','طبقة لامعة على ورق مطفي. تبين لما تميّل الكرت.','النقشات الكبيرة والخلفية.')
o=grad(place(C['edge'],1.0,0,120)[0],.9,600,.9,620);o=(o*.85).astype(np.uint8);ys=(300,470,640)
for y in ys:o=glass(o,72,y,936,146,48,dark=.12)
bd=''.join(T(72,y,936,146,f'<span style="font-size:42px;font-weight:700">{a}</span>','c','justify-content:flex-start;padding:0 48px') for y,a in zip(ys,('كل لمسة بطبقة بروحها','لونها <b>أسود 100%</b>، وفكتور مو صورة','أي خط أعرض من <b>0.3 ملم</b>')))
shoot(D+'5',nun(o,540,1272,.40),'<h1 class=m>شلون <b>ترسلها للمطبعة؟</b></h1>'+bd+cta('طباعة','علّق «طباعة» ويوصلك بالخاص ملف التجهيز وأسئلة المطبعة.',900)+FT('احفظ وشارك'))
