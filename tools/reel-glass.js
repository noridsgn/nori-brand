// NORI reel style v2 (29 Nov 2026, after NORI's references: after_render7 + m_diab700; see reels/references/2026-11-29-animation.md)
// Dark modern background (NORI's 29 Nov refs): defocused light, prism leak, halftone dots, grain, brushed-metal sheen.
// A camera over one big board ("the page never cuts"), words that fly in from the side with motion blur, hand-drawn strokes.
// Usage: <div id="gbg"></div> first in <body>; <div id="cam"><div id="world">…</div></div>; call glassInit() in init(), glass(t, camX, camY) in frame(t).
(function(){
const css=`
#gbg{position:absolute;inset:0;overflow:hidden;background:#0A0A0C}
#gbg .lt{position:absolute;border-radius:50%;will-change:transform;filter:blur(70px)}
#gbg .lk{position:absolute;border-radius:50%;mix-blend-mode:screen;filter:blur(26px)}
#gbg .sheen{position:absolute;left:-200px;width:1480px;height:3px;border-radius:50%;background:linear-gradient(90deg,transparent,rgba(255,236,200,.55) 40%,rgba(255,236,200,.75) 55%,transparent);filter:blur(1.5px);mix-blend-mode:screen}
#gbrush{position:absolute;inset:-40px;opacity:.5;mix-blend-mode:overlay;background:repeating-linear-gradient(0deg,rgba(255,255,255,.07) 0 1px,transparent 1px 3px,rgba(0,0,0,.08) 3px 4px,transparent 4px 7px);filter:blur(.4px)}
#gdots{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;opacity:.6;background-image:radial-gradient(rgba(0,0,0,.9) 1.1px,transparent 1.6px);background-size:6px 6px}
#gnoise{position:absolute;inset:-100px;opacity:.11;z-index:80;pointer-events:none;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>")}
#gvig{position:absolute;inset:0;z-index:79;pointer-events:none;background:radial-gradient(ellipse 85% 70% at 50% 45%,transparent 50%,rgba(0,0,0,.6))}
#cam{position:absolute;inset:0;overflow:hidden}
#world{position:absolute;left:0;top:0;transform-origin:0 0}
.wd{position:absolute;white-space:nowrap;direction:rtl;font-family:Plex;font-weight:700;color:#F2F0EB;text-shadow:0 18px 40px rgba(0,0,0,.65),0 4px 10px rgba(0,0,0,.5)}
.pill{position:absolute;white-space:nowrap;direction:rtl;font-family:Plex;font-weight:700;border-radius:34px;padding:18px 40px 24px;
 background:linear-gradient(180deg,#1B1B20,#111114);color:#F2F0EB;border:1.5px solid rgba(255,255,255,.12);box-shadow:0 30px 60px rgba(0,0,0,.6),inset 0 1.5px 0 rgba(255,255,255,.1)}
.pill .n{font-family:Inter;font-weight:700;color:rgba(242,240,235,.45);margin-left:18px}
.card{position:absolute;overflow:hidden;border-radius:10px;box-shadow:0 50px 100px rgba(0,0,0,.7),0 0 0 1.5px rgba(255,255,255,.14)}
svg.hd{position:absolute;overflow:visible;pointer-events:none}
svg.hd path{fill:none;stroke-linecap:round;stroke-linejoin:round}
`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
// NORI 29 Nov background refs (his Pinterest saves): dark, defocused real light (warm cream/gold + cool slate), a prism light leak,
// fine halftone dot screen, grain, brushed-metal streaks with a soft sheen. All generated here; no reference image is used.
// lights: [size, colour, x, y, ampX, ampY, fx, fy, stretchX]
const LIGHTS=[[1000,'rgba(214,196,160,.75)',200,330,120,90,.07,.05,1.3],[1100,'rgba(96,112,136,.75)',700,820,140,120,.05,.08,1],
 [900,'rgba(206,168,100,.62)',560,1700,160,90,.06,.04,1.6],[800,'rgba(4,4,6,.9)',300,1150,90,110,.08,.06,1.1],[700,'rgba(160,160,150,.45)',920,230,100,80,.09,.07,1]];
// prism leak: a warm core with a blue edge on one side, an orange edge on the other (chromatic split)
const LEAKS=[[420,180,250,1250,.8],[260,120,820,640,.6]];
const SHEENS=[[520,.05],[1460,.035]];
window.glassInit=function(){const g=document.getElementById('gbg');let s='';
 LIGHTS.forEach((l,i)=>s+=`<div class="lt" id="gl${i}" style="width:${l[0]}px;height:${l[0]}px;background:radial-gradient(circle,${l[1]},transparent 68%)"></div>`);
 LEAKS.forEach((k,i)=>s+=`<div class="lk" id="gkb${i}" style="width:${k[0]}px;height:${k[1]}px;background:radial-gradient(ellipse,rgba(90,140,255,.55),transparent 70%)"></div><div class="lk" id="gko${i}" style="width:${k[0]}px;height:${k[1]}px;background:radial-gradient(ellipse,rgba(255,150,80,.5),transparent 70%)"></div><div class="lk" id="gkc${i}" style="width:${k[0]*.8}px;height:${k[1]*.8}px;background:radial-gradient(ellipse,rgba(255,244,225,.75),transparent 70%)"></div>`);
 SHEENS.forEach((h,i)=>s+=`<div class="sheen" id="gs${i}"></div>`);
 s+='<div id="gbrush"></div><div id="gdots"></div><div style="position:absolute;inset:0;background:rgba(10,10,12,.12)"></div>';g.innerHTML=s;
 ['gvig','gnoise'].forEach(id=>{const d=document.createElement('div');d.id=id;document.body.appendChild(d);});};
// camX/camY = camera position on the board: lights drift a little against it (depth)
window.glass=function(t,camX=0,camY=0){const px=-camX*.04,py=-camY*.035;
 LIGHTS.forEach((l,i)=>{let y=(l[3]+py+l[5]*Math.cos(t*l[7]+i*2))%2400;if(y<-500)y+=2400;
  document.getElementById('gl'+i).style.transform=`translate(${l[2]-l[0]/2+px+l[4]*Math.sin(t*l[6]+i)}px,${y-l[0]/2}px) scale(${l[8]},1)`;});
 LEAKS.forEach((k,i)=>{let y=(k[3]+py*1.4+40*Math.sin(t*.3+i))%2400;if(y<-300)y+=2400;const x=k[2]+px*1.4+60*Math.sin(t*.22+i*2)-k[0]/2,r=-14+6*Math.sin(t*.15+i);
  const f=`rotate(${r}deg)`;const o=k[4]*(.75+.25*Math.sin(t*.9+i));
  [['gkb',-18],['gko',18],['gkc',0]].forEach(([id,dx])=>{const e=document.getElementById(id+i);e.style.opacity=o;e.style.transform=`translate(${x+dx+(id==='gkc'?k[0]*.1:0)}px,${y+(id==='gkc'?k[1]*.1:0)}px) ${f}`;});});
 SHEENS.forEach((h,i)=>{const e=document.getElementById('gs'+i);let y=(h[0]+py*1.2+30*Math.sin(t*h[1]*6+i))%2000;if(y<-50)y+=2000;e.style.top=y+'px';e.style.opacity=.35+.25*Math.sin(t*.7+i);e.style.transform=`rotate(${-2+1.5*Math.sin(t*.1+i)}deg)`;});
 document.getElementById('gbrush').style.transform=`translate(${px*.5}px,${py*.5}px)`;
 const n=document.getElementById('gnoise');n.style.transform=`translate(${(Math.floor(t*24)*37)%100-50}px,${(Math.floor(t*24)*53)%100-50}px)`;};
// camera over the board: K=[[t, x, y, scale, rot]] (x,y = board point shown at screen (540,FY)); returns speed for motion blur
window.FY=800;
window.camera2=function(t,K){const a=keysE(t,K),b=keysE(t+1/60,K);const v=Math.hypot(b[0]-a[0],b[1]-a[1])*60;
 const [x,y,s,r]=a;const w=document.getElementById('world');
 w.style.transform=`translate(540px,${FY}px) rotate(${r||0}deg) scale(${s}) translate(${-x}px,${-y}px)`;
 const bl=Math.min(18,v/320);w.style.filter=bl>.4?`blur(${bl.toFixed(1)}px)`:'';return {x,y,s,v};};
// word flies in from a side with motion blur, settles with easy-ease. dir: 1 = from right, -1 = from left, 0 = from below
window.fly=function(t,a,b,dir=1,dist=520){const i=P(t,a,.5),u=b===undefined?0:P(t,b,.28);const e=eout(i);
 const sp=Math.sin(Math.min(1,i*1.15)*Math.PI)*(1-i);
 return {o:cl(i*4)*(1-ein(u)),x:dir*dist*(1-e)+(-dir)*dist*.6*ein(u),y:(dir===0?dist*(1-e):0),s:lerp(1.08,1,e),blur:sp*30+ein(u)*14};};
// hand-drawn stroke: path element drawn from 0..1
window.draw=function(id,p){const e=document.getElementById(id);if(!e)return;const L=e.getTotalLength();e.style.strokeDasharray=L;e.style.strokeDashoffset=L*(1-cl(p));};
})();
