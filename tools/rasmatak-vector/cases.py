from playwright.sync_api import sync_playwright
import base64
F=base64.b64encode(open('/home/claude/work/g/fonts/Bold.ttf','rb').read()).decode()
JS='''async(F)=>{const ff=new FontFace('T',`url(data:font/ttf;base64,${F})`);await ff.load();document.fonts.add(ff);
const mk=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h});let s=3;const r=()=>(s=(s*16807)%2147483647)/2147483647;
const out=[];const text=(w,h,fs,col)=>{const c=mk(w,h),x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle=col;x.textAlign='center';x.font=fs+'px T';x.fillText('نقش وتصميم',w/2,h*.6);return c};
const photo=(c,f)=>{const x=c.getContext('2d'),im=x.getImageData(0,0,c.width,c.height),d=im.data;for(let j=0;j<c.height;j++)for(let i=0;i<c.width;i++){const k=(j*c.width+i)*4,q=f(i/c.width,j/c.height,i,j);for(let z=0;z<3;z++)d[k+z]=Math.max(0,Math.min(255,d[k+z]*q[z]+(r()-.5)*q[3]))}x.putImageData(im,0,0);return c};
const cases=[
['خط بظل قوي',text(1400,800,210,'#1c1c22'),c=>photo(c,(u,v)=>{const L=(u+v*.4>.85?.45:.95);return[L,L*.96,L*.86,18]}),1],
['رصاص خفيف',text(1400,800,210,'#8c8c90'),c=>photo(c,(u,v)=>{const L=.92-.25*u;return[L,L,L*.95,26]}),1],
['قلم أزرق ودفتر مسطّر',text(1400,800,210,'#1d3f9e'),c=>{const x=c.getContext('2d');x.globalCompositeOperation='multiply';x.strokeStyle='#c9dcee';x.lineWidth=2;for(let y=40;y<800;y+=52){x.beginPath();x.moveTo(0,y);x.lineTo(1400,y);x.stroke()}x.globalCompositeOperation='source-over';return photo(c,(u,v)=>{const L=.95-.2*v;return[L,L*.98,L*.93,14]})},1],
['صورة صغيرة 300 بكسل',text(300,170,46,'#111'),c=>c,1],
['طباشير على أسود',text(1400,800,210,'#1c1c22'),c=>{const x=c.getContext('2d'),im=x.getImageData(0,0,1400,800);for(let i=0;i<im.data.length;i++)if(i%4<3)im.data[i]=255-im.data[i];x.putImageData(im,0,0);return photo(c,(u,v)=>[.9,.9,.9,20])},1],
['أيقونة ملونة',(()=>{const c=mk(512,512),x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,512,512);x.fillStyle='#2b59c3';x.beginPath();x.roundRect(56,56,400,400,90);x.fill();x.fillStyle='#e6b84c';x.beginPath();x.arc(256,256,120,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.moveTo(220,190);x.lineTo(330,256);x.lineTo(220,322);x.fill();return c})(),c=>c,2]];
for(const[n,c,f,m]of cases){const truth=mk(c.width,c.height);truth.getContext('2d').drawImage(c,0,0);const p=f(c);const blob=await new Promise(y=>p.toBlob(y,'image/jpeg',.85));
 __v.setMode(m===1?'ink':'flat');const old=__v.res;const t0=performance.now();await __v.load(blob,n);await new Promise(y=>{const q=()=>__v.res!==old&&!document.getElementById('busy').classList.contains('on')?y():setTimeout(q,20);setTimeout(q,60)});const ms=Math.round(performance.now()-t0),R=__v.res;
 const W=R.w,H=R.h,a=mk(W,H),b=mk(W,H),X=a.getContext('2d'),Y=b.getContext('2d');X.drawImage(truth,0,0,W,H);Y.fillStyle='#fff';Y.fillRect(0,0,W,H);for(const l of R.layers){Y.fillStyle=l.color;Y.fill(new Path2D(l.d),'evenodd')}
 const A=X.getImageData(0,0,W,H).data,B=Y.getImageData(0,0,W,H).data;let I=0,U=0;const t=n.includes('رصاص')?200:140;for(let i=0;i<A.length;i+=4){const p=m===1?A[i]<t:A[i]+A[i+1]+A[i+2]<720,q=m===1?B[i]<140:B[i]+B[i+1]+B[i+2]<720;if(p&&q)I++;if(p||q)U++}
 const S=mk(700*2,Math.round(700*H/W)),Z=S.getContext('2d');Z.drawImage(p,0,0,700,S.height);Z.drawImage(b,700,0,700,S.height);out.push([n,(I/U).toFixed(4),R.nodes,R.layers.map(l=>l.count+l.color).join(' '),ms+'ms',S.toDataURL('image/jpeg',.8)])}
return out}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-3d-apis','--disable-gpu']);g=b.new_page(viewport={'width':1280,'height':900});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/work/vec/index.html');g.wait_for_function("window.__v&&__v.res")
    for i,o in enumerate(g.evaluate(JS,F)): print(o[:5]);open(f'c{i}.jpg','wb').write(base64.b64decode(o[5].split(',')[1]))
