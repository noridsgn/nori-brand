from playwright.sync_api import sync_playwright
import base64
F=base64.b64encode(open('/home/claude/work/g/fonts/Bold.ttf','rb').read()).decode()
JS='''async(F)=>{const ff=new FontFace('T',`url(data:font/ttf;base64,${F})`);await ff.load();document.fonts.add(ff);
const mk=(w,h,f)=>{const c=Object.assign(document.createElement('canvas'),{width:w,height:h});f(c.getContext('2d'),w,h);return c};let s=5;const r=()=>(s=(s*16807)%2147483647)/2147483647;
const px=(x,w,h,f)=>{const im=x.getImageData(0,0,w,h),d=im.data;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const k=(j*w+i)*4,v=f(i,j,[d[k],d[k+1],d[k+2]]);d[k]=v[0];d[k+1]=v[1];d[k+2]=v[2];d[k+3]=255}x.putImageData(im,0,0)};
const word=(x,w,h,fs,c)=>{x.fillStyle=c;x.textAlign='center';x.font=fs+'px T';x.fillText('نقش',w/2,h*.6)};
const C=[
['ورقة بيضا فاضية',mk(1200,900,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h)}),'ink','فاضي'],
['ورقة فاضية بظل وحبيبات',mk(1200,900,(x,w,h)=>px(x,w,h,(i,j)=>{const v=235-110*i/w+(r()-.5)*34;return[v,v*.97,v*.9]})),'ink','فاضي'],
['ورقة فاضية وظل إيد',mk(1200,900,(x,w,h)=>px(x,w,h,(i,j)=>{const q=Math.min(1,Math.max(0,(Math.hypot(i-900,j-800)-300)/120)),v=(110+115*q)+(r()-.5)*16;return[v,v*.97,v*.92]})),'ink','فاضي'],
['سواد كامل',mk(800,600,(x,w,h)=>x.fillRect(0,0,w,h)),'ink','فاضي'],
['بكسل واحد',mk(1,1,x=>x.fillRect(0,0,1,1)),'ink',''],
['8 بكسل',mk(8,8,x=>{x.fillStyle='#fff';x.fillRect(0,0,8,8);x.fillStyle='#000';x.fillRect(2,2,4,4)}),'ink',''],
['شريط طويل 4000×60',mk(4000,60,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);word(x,w,h,44,'#000')}),'ink',''],
['صورة كبيرة 6000×4000',mk(6000,4000,(x,w,h)=>{x.fillStyle='#eee';x.fillRect(0,0,w,h);word(x,w,h,1500,'#222')}),'ink','شكل'],
['PNG شفاف',mk(900,600,(x,w,h)=>word(x,w,h,260,'#000')),'ink','شكل'],
['تشويش كامل',mk(1200,900,(x,w,h)=>px(x,w,h,()=>{const v=r()*255;return[v,v,v]})),'ink',''],
['ورقة على طاولة غامقة',mk(1400,1000,(x,w,h)=>{x.fillStyle='#3a2a20';x.fillRect(0,0,w,h);x.save();x.translate(700,500);x.rotate(.08);x.fillStyle='#f3efe6';x.fillRect(-470,-330,940,660);x.restore();word(x,w,h,300,'#15151a');px(x,w,h,(i,j,c)=>c.map(v=>v+(r()-.5)*14))}),'ink','شكل'],
['ورقة على طاولة خشب فاتحة',mk(1400,1000,(x,w,h)=>{x.fillStyle='#b98f62';x.fillRect(0,0,w,h);x.save();x.translate(700,500);x.rotate(-.06);x.fillStyle='#f6f3ec';x.fillRect(-470,-330,940,660);x.restore();word(x,w,h,300,'#15151a');px(x,w,h,(i,j,c)=>c.map(v=>v+(r()-.5)*14))}),'ink','شكل'],
['لوقو معبّى كبير',mk(1000,1000,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#111';x.beginPath();x.arc(500,500,380,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(500,500,120,0,7);x.fill()}),'ink','2'],
['صورة ملونة (مو أيقونة)',mk(1200,900,(x,w,h)=>px(x,w,h,(i,j)=>[127+120*Math.sin(i/90)+r()*30,127+110*Math.cos(j/70)+r()*30,127+100*Math.sin((i+j)/130)+r()*30])),'flat',''],
['لون واحد',mk(500,500,(x,w,h)=>{x.fillStyle='#e6b84c';x.fillRect(0,0,w,h)}),'flat','فاضي'],
['لوقو 3 ألوان وطلب 16',mk(700,500,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);['#d33','#2a7','#24c'].forEach((c,i)=>{x.fillStyle=c;x.beginPath();x.arc(180+i*170,250,100,0,7);x.fill()})}),'flat16','3']];
const out=[];for(const[n,c,m,want]of C){const ok=document.getElementById('colors');ok.value=m==='flat16'?16:5;__v.setMode(m.slice(0,4)==='flat'?'flat':'ink');const b=await new Promise(y=>c.toBlob(y,'image/png'));const old=__v.res,t=performance.now();await __v.load(b,n);await new Promise(y=>{const q=()=>(__v.res!==old&&!document.getElementById('busy').classList.contains('on'))||performance.now()-t>25000?y():setTimeout(q,20);setTimeout(q,80)});const R=__v.res;
 out.push([n,want,Math.round(performance.now()-t)+'ms','w'+R?.w+'x'+R?.h,'layers '+R?.layers.length,'shapes '+R?.layers.map(l=>l.count).join('/'),'nodes '+R?.nodes,'svg '+Math.round(__v.svgText().length/1024)+'KB',/NaN|Infinity|undefined/.test(__v.svgText())?'NAN!!':'ok',document.getElementById('msg').textContent.slice(0,60)])}
return out}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-3d-apis','--disable-gpu']);g=b.new_page(viewport={'width':1280,'height':900});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/work/vec/index.html');g.wait_for_function("window.__v&&__v.res")
    for o in g.evaluate(JS,F): print(*o,sep=' | ')
