# الأداة تعيش داخل الموقع: هيدر وفوتر وخلفية الموقع
t=open('ui_v6.html').read()
def R(o,n,c=1):
    global t
    assert t.count(o)==c,(t.count(o),o[:90]); t=t.replace(o,n)
a=t.index('<header>');b=t.index('</header>')+9
t=t[:a]+'''__NAV__
<div class="intro"><div><h1>رسمتك فيكتور</h1><span class="sub">Sketch to vector</span></div>
  <p>صوّر رسمتك أو خطك أو أيقونتك، ونزّلها فيكتور نظيف. الصورة ما تطلع من جهازك.</p></div>'''+t[b:]
R('</main>\n','</main>\n__FOOT__\n')
import re
i=t.index('header{max-width:1360px');j=t.index('main{max-width:1360px')
t=t[:i]+'''.intro{max-width:1160px;margin:0 auto;padding:clamp(20px,3.4vh,40px) 0 20px;display:flex;justify-content:space-between;align-items:end;flex-wrap:wrap;gap:10px 32px}
.intro h1{margin:0;font-size:clamp(34px,4vw,52px);line-height:1.25;font-weight:700;view-transition-name:tool-title}
.intro p{margin:0;color:var(--ash);max-width:44ch}
'''+t[j:]
R('main{max-width:1360px;margin:0 auto;padding:0 24px 30px','main{max-width:1160px;margin:0 auto;padding:0 0 56px')
R('minmax(0,1fr) 372px;gap:24px','minmax(0,1fr) 360px;gap:24px')
R('calc(100vh - 236px);min-height:430px;max-height:820px;border-radius:34px','clamp(430px,calc(100vh - 300px),700px);border-radius:26px;view-transition-name:tool-stage')
R('330px;gap:18px;padding-inline:16px}header{padding-inline:16px}}','330px;gap:18px}}')
R('min-height:330px}header{padding-top:16px}}','min-height:330px}}')
R('header h1{flex:1 1 auto;font-size:32px}header p{order:3;flex-basis:100%}','')
t=re.sub(r'header a\{order:4[^}]*\}|header a\{display:none\}#lang\{padding:0 18px\}','',t)
R('.gold,label.btn.gold{color:#1C1508!important','.gold,label.btn.gold{color:var(--black)!important')
R('.seg button[aria-pressed=true]{color:var(--ivory)}','.seg button[aria-pressed=true]{color:var(--black);font-weight:600}')
R('.nogl .g{background:rgba(255,255,255,.08);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)}.nogl .g.gold{background:var(--gold)}','.nogl .g{background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(255,255,255,.04));box-shadow:inset 0 0 0 1px rgba(255,255,255,.14),inset 0 1px 0 rgba(255,255,255,.16)}.nogl .g.gold,.nogl .th.g,.nogl .lit[aria-pressed=true]{background:var(--ivory)}')
t=re.sub(r'\.nogl body\{[^}]*\}','.nogl body{background:radial-gradient(520px 520px at 14% 480px,rgba(230,184,76,.14),transparent),var(--black)}',t)
t=re.sub(r'#pts\[aria-pressed=true\]\{color:[^;]*;','#pts[aria-pressed=true]{color:var(--black);',t)
t=t.replace('rgba(38,29,14,.62)','rgba(22,21,20,.62)').replace('rgba(34,26,13,.8)','rgba(18,18,20,.82)').replace('rgba(38,29,14,.6)','rgba(22,21,20,.6)')
R('[hidden]{display:none!important}\n','''[hidden]{display:none!important}
#poster{position:absolute;inset:0;pointer-events:none;background:#fff}#poster img{position:absolute;inset:2%;width:96%;height:96%;object-fit:contain}#poster .a{clip-path:inset(0 0 0 50%)}#poster .b{clip-path:inset(0 50% 0 0)}
''')
R('<div id="world">','<div id="world">');R('<span class="tag lens" id="tagA"','<div id="poster"><img class="a" src="after.svg" alt=""><img class="b" src="before.jpg" alt=""></div><span class="tag lens" id="tagA"')
R('for="detail" dir="ltr">0<','for="detail" dir="ltr">220<');R('id="eMin"></span>','id="eMin">أقل شي 60</span>');R('id="eMax"></span>','id="eMax">أدق شي 693</span>')
R('res=r;for(const l of','res=r;$("poster")?.remove();for(const l of')
R("'نوري | NORI':'NORI',","'Sketch to vector':'رسمتك فيكتور','الأعمال':'Work','الخدمات':'Services','أدواتنا':'Tools','الملفات':'Files','تواصل':'Contact','سياسة الخصوصية':'Privacy Policy','حذف البيانات':'Data Deletion','شروط الاستخدام':'Terms','© ٢٠٢٦ نوري | NORI':'© 2026 NORI | نوري','أقل شي 60':'Min 60','أدق شي 693':'Max 693',")
R("l==='en'?'عربي':'English'","l==='en'?'العربية':'English'")
R("document.title=tr('رسمتك فيكتور')","document.title=l==='en'?'Sketch to vector | NORI':'رسمتك فيكتور | نوري'")
R('<title>رسمتك فيكتور</title>','<title>رسمتك فيكتور | نوري</title>')
t=re.sub(r'<meta name="claude:search"[^>]*>\n','',t)
R('.big .ends{font-size:14px;color:var(--ash)}','.big .ends{font-size:14px;color:#C9C3B6}') if '.big .ends{font-size:14px;color:var(--ash)}' in t else None
t=t.replace('.row output{color:var(--ash)','.row output{color:#C9C3B6').replace('.seg button{color:var(--ash)','.seg button{color:#C9C3B6')
R('if(!fresh&&!L.on&&!L.wait)','if(res&&!fresh&&!L.on&&!L.wait)')
open('ui.html','w').write(t)

g=open('glass_v5.js').read()
def G(o,n):
    global g
    assert g.count(o)==1,(g.count(o),o[:80]); g=g.replace(o,n)
G('uniform vec3 M;','uniform vec3 M;uniform vec4 A,N;uniform sampler2D X;')
a=g.index('vec3 scene(vec2 p){');b=g.index('void main(){vec2 p')
g=g[:a]+'''float ln(float d){return smoothstep(1.1,.2,abs(d));}
float star(vec2 p,vec2 c,float s){vec2 q=abs(p-c);float a=.55+.45*sin(T*1.5+s);return a*(smoothstep(1.,.2,min(q.x,q.y))*smoothstep(8.,2.,max(q.x,q.y)));}
/* خلفية الموقع نفسها: أسود، خطوط رفيعة ونجوم، وكلمة NORI باهتة بضوء ذهبي */
vec3 scene(vec2 p){
 vec2 m=p-M.xy;p-=m*.10*M.z*exp(-dot(m,m)/40000.);
 vec3 c=vec3(.0471,.0471,.0549);vec2 o=vec2(N.x+N.z*.5,N.y+N.w*.55);
 c+=vec3(.90,.72,.30)*(.125*exp(-dot(p-o,p-o)/(N.z*N.z*.30))+.05*M.z*exp(-dot(m,m)/26000.));
 vec2 u=(p-N.xy)/N.zw;if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.)c+=vec3(.90,.72,.30)*texture2D(X,u).r*.17*(1.-.80*u.y);
 float fx=smoothstep(0.,.18,p.x/S.x)*smoothstep(1.,.82,p.x/S.x),fy=smoothstep(A.y-26.,A.y+30.,p.y)*smoothstep(A.y+A.w+160.,A.y+A.w-40.,p.y);
 vec2 v=vec2(A.x-12.,A.x+A.z+12.),h=vec2(A.y-11.,A.y+A.w+26.);
 c+=vec3(.95,.94,.92)*.15*max(max(ln(p.y-h.x),ln(p.y-h.y))*max(fx,.35),max(ln(p.x-v.x),ln(p.x-v.y))*fy);
 c+=vec3(.95,.92,.84)*.8*(star(p,vec2(v.x,h.x),0.)+star(p,vec2(v.y,h.x),2.)+star(p,vec2(v.x,h.y),4.)+star(p,vec2(v.y,h.y),5.));
 return c;}
'''+g[b:]
G("vec3 bs=vec3(.085,.077,.066);c=mix(c,bs+(c-bs)*.8,","vec3 bs=vec3(.075,.068,.058);c=mix(c,bs+(c-bs)*.72,")
G("vec3 dk=c*1.42+vec3(.062,.059,.055)","vec3 dk=c*1.5+vec3(.052,.049,.044)")
G("vec3 gd=vec3(.905,.735,.345)","vec3 gd=vec3(.945,.937,.917)")
G("contains('th')?.30:0","contains('th')?1:0")
G("for(const n of['S','K','T','M','R','P'])","for(const n of['S','K','T','M','R','P','A','N','X'])")
G("const flatGlass=","""const word=()=>{const c=document.createElement('canvas');c.width=1024;c.height=300;const x=c.getContext('2d');x.fillStyle='#fff';x.font='700 380px Inter,system-ui,sans-serif';x.textAlign='center';x.textBaseline='alphabetic';if('letterSpacing'in x)x.letterSpacing='-14px';const w=x.measureText('NORI').width;x.setTransform(Math.min(1,1000/w),0,0,1,512,288);x.fillText('NORI',0,0);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v)};
const flatGlass=""")
G("gl.uniform1f(U.K,K);","gl.uniform1f(U.K,K);{const r=aside.getBoundingClientRect(),w=r.width*1.5,x=r.left+sx+r.width/2-w/2,y=r.top+sy;gl.uniform4f(U.A,r.left+sx,y,r.width,r.height);gl.uniform4f(U.N,x,y+r.height*.71,w,w*.30)}")
G("let W=0,H=0,K=1","const aside=document.querySelector('aside');word();document.fonts?.load('700 40px Inter').then(()=>{word();wake()}).catch(()=>{});\n let W=0,H=0,K=1")
open('glass.js','w').write(g)
