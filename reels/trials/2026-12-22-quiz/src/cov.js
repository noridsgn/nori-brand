const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('quiz.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.evaluate(()=>{frame(0.6);for(const id of['qn','h1','h2','opts','gift','nm','noise','c1','c2','c3','mk','pr','pg'])document.getElementById(id).style.display='none';
 for(const id of['ring','num']){const e=document.getElementById(id);e.style.left='470px';e.style.top='950px';e.style.transformOrigin='70px 70px';e.style.transform='scale(3.4)';e.style.opacity=1;}
 document.getElementById('arc').setAttribute('stroke-dashoffset',377*0.25);document.getElementById('num').textContent='4';});
await p.screenshot({path:'cover_bg.png'});
if(process.argv[2]){await p.goto('file://'+path.resolve('cover.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'../cover-2026-12-22.png'});}
await b.close();})();
