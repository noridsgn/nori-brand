// NORI reel kit (3 Dec 2026). Deterministic: frame(t) draws time t. Needs W (word start times) and the reel's own scene code.
// Background: black + light noise + ONE texture image (NORI 29–30 Nov). Headline at the top follows his words, word by word.
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const P=(t,a,d)=>cl((t-a)/d);
const eo=x=>1-Math.pow(1-x,3);
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const ee=x=>x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2;
const back=x=>{const c1=1.6,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const lerp=(a,b,x)=>a+(b-a)*x;
const $=id=>document.getElementById(id);
// set an element: o opacity, x y px, s scale, r deg, rx ry 3D tilt, blur px
function S(id,o){const e=typeof id==='string'?$(id):id;if(!e)return;const op=o.o===undefined?1:cl(o.o);
 e.style.opacity=op;e.style.visibility=op<=0.002?'hidden':'visible';
 e.style.transform=`translate(${(o.x||0).toFixed(2)}px,${(o.y||0).toFixed(2)}px) perspective(1600px) rotateX(${o.rx||0}deg) rotateY(${o.ry||0}deg) rotate(${o.r||0}deg) scale(${o.s===undefined?1:o.s})`;
 e.style.filter=(o.blur>0.25?`blur(${o.blur.toFixed(1)}px) `:'')+(o.f||'');}
// keyframes [[t, v1, v2, ...]] with heavy easy-ease between keys
function K(t,KK,f=ee){if(t<=KK[0][0])return KK[0].slice(1);for(let i=1;i<KK.length;i++){if(t<=KK[i][0]){const a=KK[i-1],b=KK[i];const x=f(P(t,a[0],b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],x));}}return KK[KK.length-1].slice(1);}
// enter at a (spring), leave at b (soft), with direction
function inout(t,a,b,q={}){const d=q.d||.5,i=P(t,a,d),u=b===undefined?0:P(t,b,q.out||.35);const dy=q.dy===undefined?60:q.dy,dx=q.dx||0;
 return {o:cl(i*2.4)*(1-eo(u)),x:lerp(dx,0,back(i))+(q.ox||0)*eo(u),y:lerp(dy,0,back(i))+(q.oy===undefined?-30:q.oy)*eo(u),
  s:lerp(q.s0||.9,1,back(i))*lerp(1,q.s1||.96,eo(u)),blur:(1-cl(i*1.6))*14+eo(u)*12};}
function mixc(a,b,x){const h=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16));const A=h(a),B=h(b);return 'rgb('+A.map((v,i)=>Math.round(lerp(v,B[i],x))).join(',')+')';}

// ---------- background ----------
function bgInit(img){const b=$('bg');b.innerHTML=`<div id="tex" style="background-image:url(${img})"></div><div id="glow"></div><div id="vig"></div>`;
 const n=document.createElement('div');n.id='noise';document.body.appendChild(n);}
function bgFrame(t,dur){const k=t/dur;S('tex',{o:1,x:-30*k,y:-50*k,s:1.04+.05*k});
 $('noise').style.backgroundPosition=`${(Math.floor(t*12)*137)%240}px ${(Math.floor(t*12)*89)%240}px`;}

// ---------- headline (top, centred on x=540) ----------
// HL = [{a, b, lines:[ [ [text, time, cls], ... ], ... ]}]  cls: '' | 'g' gold | 'r' red | 'gr' green | 'm' muted
let HL=[];
function hlInit(list){HL=list;const box=$('hl');box.innerHTML=list.map((h,i)=>`<div class="hlb" id="hl${i}">`+h.lines.map(l=>'<div class="hll">'+l.map(w=>`<span class="${w[2]||''}">${w[0]}</span>`).join(' ')+'</div>').join('')+'</div>').join('');}
function hlFrame(t){HL.forEach((h,i)=>{const e=$('hl'+i);const b=h.b!==undefined?h.b:(HL[i+1]?HL[i+1].a:1e9);
 const on=t>=h.a-.12&&t<b+.02;e.style.visibility=on?'visible':'hidden';if(!on)return;
 const u=P(t,b-.22,.22);e.style.opacity=1-eo(u);e.style.transform=`translateY(${-28*eo(u)}px)`;e.style.filter=u>0?`blur(${(eo(u)*10).toFixed(1)}px)`:'';
 let j=0;h.lines.forEach(l=>l.forEach(w=>{const sp=e.querySelectorAll('span')[j++];const p=P(t,w[1]-.1,.28);
  sp.style.opacity=eo(cl(p*1.4));sp.style.filter=p<1?`blur(${((1-eo(p))*9).toFixed(1)}px)`:'';sp.style.transform=`translateY(${(1-back(p))*26}px)`;}));});}

// ---------- end card: question + button ----------
function endFrame(t,a,btnT){S('endq',inout(t,a,undefined,{dy:40}));S('endbtn',inout(t,btnT,undefined,{dy:50,s0:.7,d:.6}));
 const p=P(t,btnT+.5,1.2);$('endbtn').style.boxShadow=`0 24px 60px rgba(0,0,0,.6),0 0 0 ${(p*22).toFixed(1)}px rgba(230,184,76,${(.35*(1-p)).toFixed(3)})`;}
// hand-drawn stroke reveal: svg path with pathLength=1
function draw(id,t,a,d=.45){const e=$(id);if(!e)return;const p=eo(P(t,a,d));e.style.strokeDashoffset=1-p;e.style.opacity=p>0?1:0;}
