t=open('ui_v5.html').read();js=open('lang.js').read()
def R(o,n,c=1):
    global t
    assert t.count(o)==c,(t.count(o),o[:90]); t=t.replace(o,n)
R("--t:linear-gradient(to left,","--t:linear-gradient(var(--dir),")
R(":root{color-scheme:dark;",":root{--dir:to left;color-scheme:dark;")
R("[hidden]{display:none!important}","[hidden]{display:none!important}\nhtml[dir=ltr]{--dir:to right}html[dir=ltr] .seg.two .th{transform:translateX(100%)}html[dir=ltr] .tog input:checked::after{transform:translateX(18px)}")
R("bottom:5px;right:5px;","bottom:5px;inset-inline-start:5px;")
R("top:3px;right:3px;","top:3px;inset-inline-start:3px;")
R(".save{display:grid",".save #png,.save #copy{padding:0 6px;white-space:nowrap;font-size:15.5px;gap:8px}\n.save{display:grid")
R("header a{color","#lang{min-height:46px;padding:0 20px;border-radius:23px;margin-inline-start:auto}\nheader a{color")
R('  <a href="https://noridsgn.com">نوري | NORI</a>','  <a href="https://noridsgn.com">نوري | NORI</a>\n  <button type="button" id="lang" class="g" lang="en">English</button>')
R("header a{position:absolute;opacity:0;pointer-events:none}","header h1{flex:1 1 auto;font-size:32px}header p{order:3;flex-basis:100%}header a{display:none}#lang{padding:0 18px}")
for i in('id="tagA" dir="rtl"','id="tagB" dir="rtl"','id="busy" dir="rtl"','id="cropbar" dir="rtl"'): R(i,i.replace('dir="rtl"','data-d dir="rtl"'))
R("const say=t=>$('msg').textContent=t,ctx=","const ctx=")
R("const nf=n=>n.toLocaleString('en');","const nf=n=>n.toLocaleString('en');\n"+js)
R("$('step').textContent=s[1];","$('step').textContent=tr(s[1]);")
R("$('step').textContent=step;","$('step').textContent=tr(step);")
R("شيل علامة «شيل اللي لازق بطرف الصورة»","طفّي «شيل الأطراف»")
R("$('eMin').textContent='أقل شي '+","$('eMin').textContent=tr('أقل شي ')+");R("$('eMax').textContent='أدق شي '+","$('eMax').textContent=tr('أدق شي ')+")
R("'غيّر اللون '+k","tr('غيّر اللون ')+k");R("textContent=m==='ink'?'اللون':'الألوان'","textContent=tr(m==='ink'?'اللون':'الألوان')")
R("say('نزل الملف: '+filename)","say(()=>tr('نزل الملف: ')+filename)",2)
a=t.index(" else say([sample?");e=".filter(Boolean).join(' '))}";b=t.index(e,a)+len(e)
t=t[:a]+""" else{const was=sample,m=mode,ask=+$('colors').value,got=r.found+($('keepBg').checked?0:1),s=$('clean').checked?r.specks:0;say(()=>[tr(was?'هذي رسمة مثال سويناها احنا.':'جاهزة.'),m==='flat'&&got<ask?lang==='en'?`Found only ${nf(got)} colors, background included.`:`لقيت بالصورة ${nf(got)} ألوان بس، مع الخلفية.`:'',s?lang==='en'?`Removed ${nf(s)} ${s===1?'speck':'specks'}.`:'شلت '+(s===1?'بقعة وحدة':s===2?'بقعتين':nf(s)+(s<11?' بقع':' بقعة'))+'.':''].filter(Boolean).join(' '))}}"""+t[b:]
R("nums();orig=demo();use(orig);","nums();msg='هذي رسمة مثال سويناها احنا. ارفع رسمتك وبتتبدّل.';orig=demo();use(orig);\ntry{if(localStorage.getItem('nori-lang')==='en')setLang('en')}catch{}")
R("وأزرار زجاجية تكسر اللي وراها. تشبه","وأزرار زجاجية تكسر اللي وراها، وزر يحوّل اللغة للإنجليزي. Sketch to vector converter in Arabic and English. تشبه")
i=t.index("$('copy').onclick=");j=t.index("\n",i)
t=t[:i]+r'''const copyText=async s=>{try{await navigator.clipboard.writeText(s);return true}catch{const a=Object.assign(document.createElement('textarea'),{value:s,readOnly:true});a.style.cssText='position:fixed;top:0;opacity:0;font-size:16px';document.body.append(a);a.select();let ok=false;try{ok=document.execCommand('copy')}catch{}a.remove();return ok}};
let copyT=0;const cb=$('copy'),cIcon=cb.querySelector('svg'),cWord=[...cb.childNodes].find(n=>n.nodeType===3&&n.data.trim()),cDraw=cIcon.innerHTML;
cb.onclick=async()=>{const ok=await copyText(svgText());cb.focus({preventScroll:true});if(!ok){say('المتصفح ما سمح بالنسخ. نزّل SVG.');return}say('انتسخ كود الـ SVG.');cIcon.innerHTML='<path class="tick" pathLength="1" d="M4 12.5l5.2 5.2L20 6.5"/>';cWord.data=tr('تم النسخ');cb.classList.add('ok');clearTimeout(copyT);copyT=setTimeout(()=>{cIcon.innerHTML=cDraw;cWord.data=tr('انسخ الكود');cb.classList.remove('ok')},2200)};'''+t[j:]
R(".save{display:grid","#copy.ok{color:var(--gold);font-weight:600}.tick{stroke-width:2.6;stroke-dasharray:1;animation:tick .35s ease-out}@keyframes tick{from{stroke-dashoffset:1}}\n.save{display:grid")
open('ui.html','w').write(t)
