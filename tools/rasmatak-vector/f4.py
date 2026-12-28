from playwright.sync_api import sync_playwright
import base64
F=base64.b64encode(open('/home/claude/work/g/fonts/Bold.ttf','rb').read()).decode()
JS='''async(F)=>{const ff=new FontFace('T',`url(data:font/ttf;base64,${F})`);await ff.load();document.fonts.add(ff);
const mk=(w,h,f)=>{const c=Object.assign(document.createElement('canvas'),{width:w,height:h});f(c.getContext('2d'),w,h);return c};let s=5;const r=()=>(s=(s*16807)%2147483647)/2147483647;
const px=(x,w,h,f)=>{const im=x.getImageData(0,0,w,h),d=im.data;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const k=(j*w+i)*4,v=f(i,j,[d[k],d[k+1],d[k+2]]);d[k]=v[0];d[k+1]=v[1];d[k+2]=v[2];d[k+3]=255}x.putImageData(im,0,0)};
const word=(x,w,h,fs,c)=>{x.fillStyle=c;x.textAlign='center';x.font=fs+'px T';x.fillText('نقش',w/2,h*.6)};
const C=[
...[['#3a2a20',470,330,.08,235],['#111',300,250,.3,160],['#5b6b75',560,400,-.12,300],['#7a4a2a',420,420,.7,240]].map(([bg,a,b,rot,fs],n)=>['طاولة '+bg,mk(1400,1000,(x,w,h)=>{x.fillStyle=bg;x.fillRect(0,0,w,h);x.save();x.translate(700,500);x.rotate(rot);x.fillStyle='#f3efe6';x.fillRect(-a,-b,2*a,2*b);x.fillStyle='#15151a';x.textAlign='center';x.font=fs+'px T';x.fillText('نقش',0,fs*.3);x.restore();px(x,w,h,(i,j,c)=>c.map(v=>(v+(r()-.5)*16)*(1-.35*i/w)))}),'ink','8']),
['منظور',mk(1400,1000,(x,w,h)=>{x.fillStyle='#2b211b';x.fillRect(0,0,w,h);x.fillStyle='#eee9df';x.beginPath();x.moveTo(420,200);x.lineTo(1010,230);x.lineTo(1220,860);x.lineTo(180,820);x.fill();word(x,w,h,260,'#15151a')}),'ink','8'],
['شعار دايرة أبيض على أسود',mk(1000,1000,(x,w,h)=>{x.fillRect(0,0,w,h);x.fillStyle='#fff';x.beginPath();x.arc(500,500,380,0,7);x.fill();x.fillStyle='#000';x.beginPath();x.arc(500,500,120,0,7);x.fill()}),'ink','2'],
['خط أبيض على أسود',mk(1200,800,(x,w,h)=>{x.fillRect(0,0,w,h);word(x,w,h,420,'#fff')}),'ink','8'],
];const out=[];for(const[n,c,m,want]of C){const ok=document.getElementById('colors');ok.value=m==='flat16'?16:5;__v.setMode(m.slice(0,4)==='flat'?'flat':'ink');const b=await new Promise(y=>c.toBlob(y,'image/png'));const old=__v.res,t=performance.now();await __v.load(b,n);await new Promise(y=>{const q=()=>(__v.res!==old&&!document.getElementById('busy').classList.contains('on'))||performance.now()-t>25000?y():setTimeout(q,20);setTimeout(q,80)});const R=__v.res;
 const S=__v.svgText();out.push([n,want,Math.round(performance.now()-t)+'ms','w'+R?.w+'x'+R?.h,'layers '+R?.layers.length,'shapes '+R?.layers.map(l=>l.count).join('/'),'nodes '+R?.nodes,'svg '+Math.round(__v.svgText().length/1024)+'KB',/NaN|Infinity|undefined/.test(__v.svgText())?'NAN!!':'ok',document.getElementById('msg').textContent.slice(0,60),S])}
return out}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-3d-apis','--disable-gpu']);g=b.new_page(viewport={'width':1280,'height':900});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/work/vec/index.html');g.wait_for_function("window.__v&&__v.res")
    for o in g.evaluate(JS,F): print(*o[:-1],sep=' | ');open('/tmp/s%d.svg'%(I:=globals().get('I',-1)+1),'w').write(o[-1])
