// «علب الجمعية» — photo compositor. NORI's 9 Gemini photos ARE the stage; every design element is
// printed ON the target box/paper inside the photo (perspective-mapped, multiplied into the card so the
// photo's own light and grain stay on it), and the photo's slow camera move carries the decals with it.
(function(){
const W=1080,H=1920,GOLD='#E6B84C',INK='#0C0C0E';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,x)=>a+(b-a)*x;
const eOut=x=>1-Math.pow(1-x,4),eOut6=x=>1-Math.pow(1-x,6),eIO=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,eIn=x=>x*x*x;
let WT=null;const T=i=>WT[i][0];
const SCN=[0,6.66,11.55,18.33,23.83,30.55,36.0,45.16,50.63,57.1];
const IMG=[];for(let i=1;i<=9;i++){const im=new Image();im.src='img/0'+i+'.jpg';IMG.push(im);}
const GRAIN=new Image();GRAIN.src='bg-grain-gold.jpg';
window.decalsReady=Promise.all([...IMG,GRAIN].map(im=>im.decode().catch(()=>{})));
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return [c,c.getContext('2d')];};
function rr(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}

// ---- homography: unit square -> quad [TL,TR,BR,BL]
function homog(q){const [x0,y0]=q[0],[x1,y1]=q[1],[x2,y2]=q[2],[x3,y3]=q[3];
  const dx1=x1-x2,dx2=x3-x2,dy1=y1-y2,dy2=y3-y2,sx=x0-x1+x2-x3,sy=y0-y1+y2-y3;let g=0,h=0;
  if(sx||sy){const d=dx1*dy2-dx2*dy1;g=(sx*dy2-dx2*sy)/d;h=(dx1*sy-sx*dy1)/d;}
  const a=x1-x0+g*x1,b=x3-x0+h*x3,c=x0,d=y1-y0+g*y1,e=y3-y0+h*y3,f=y0;
  return (u,v)=>{const w=g*u+h*v+1;return [(a*u+b*v+c)/w,(d*u+e*v+f)/w];};}
// draw a canvas texture onto a quad (subdivided affine triangles)
function warp(ctx,src,q,{n=14,alpha=1,op='source-over',v0=0,v1=1}={}){if(alpha<=0)return;const H_=homog(q);const sw=src.width,sh=src.height;
  ctx.save();ctx.globalAlpha=alpha;ctx.globalCompositeOperation=op;
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){const u0=i/n,u1=(i+1)/n,va=v0+(v1-v0)*j/n,vb=v0+(v1-v0)*(j+1)/n;
    const P=[[u0,va],[u1,va],[u1,vb],[u0,vb]].map(([u,v])=>[H_(u,v),[u*sw,v*sh]]);
    for(const tri of [[0,1,2],[0,2,3]]){const [[d0,s0],[d1,s1],[d2,s2]]=tri.map(k=>P[k]);
      // expand a hair to hide seams
      const cx=(d0[0]+d1[0]+d2[0])/3,cy=(d0[1]+d1[1]+d2[1])/3,ex=p=>[cx+(p[0]-cx)*1.03,cy+(p[1]-cy)*1.03];
      const D0=ex(d0),D1=ex(d1),D2=ex(d2);
      ctx.save();ctx.beginPath();ctx.moveTo(...D0);ctx.lineTo(...D1);ctx.lineTo(...D2);ctx.closePath();ctx.clip();
      const den=(s0[0]*(s1[1]-s2[1])+s1[0]*(s2[1]-s0[1])+s2[0]*(s0[1]-s1[1]));if(Math.abs(den)<1e-9){ctx.restore();continue;}
      const m11=(d0[0]*(s1[1]-s2[1])+d1[0]*(s2[1]-s0[1])+d2[0]*(s0[1]-s1[1]))/den,
            m12=(d0[0]*(s2[0]-s1[0])+d1[0]*(s0[0]-s2[0])+d2[0]*(s1[0]-s0[0]))/den,
            m13=(d0[0]*(s1[0]*s2[1]-s2[0]*s1[1])+d1[0]*(s2[0]*s0[1]-s0[0]*s2[1])+d2[0]*(s0[0]*s1[1]-s1[0]*s0[1]))/den,
            m21=(d0[1]*(s1[1]-s2[1])+d1[1]*(s2[1]-s0[1])+d2[1]*(s0[1]-s1[1]))/den,
            m22=(d0[1]*(s2[0]-s1[0])+d1[1]*(s0[0]-s2[0])+d2[1]*(s1[0]-s0[0]))/den,
            m23=(d0[1]*(s1[0]*s2[1]-s2[0]*s1[1])+d1[1]*(s2[0]*s0[1]-s0[0]*s2[1])+d2[1]*(s0[0]*s1[1]-s1[0]*s0[1]))/den;
      ctx.transform(m11,m21,m12,m22,m13,m23);ctx.drawImage(src,0,0);ctx.restore();}}
  ctx.restore();}
const lerpQ=(a,b,x)=>a.map((p,i)=>[lerp(p[0],b[i][0],x),lerp(p[1],b[i][1],x)]);
const qc=q=>[(q[0][0]+q[1][0]+q[2][0]+q[3][0])/4,(q[0][1]+q[1][1]+q[2][1]+q[3][1])/4];

// ---- target surfaces in each photo (1080×1920 photo space)
const Q={
  gold1:[[478,832],[655,836],[655,1108],[480,1182]],
  net:[[420,795],[545,752],[720,1150],[600,1190]],
  hand:[[344,494],[601,549],[600,1240],[346,1300]],
  box5:[[346,689],[747,653],[742,1390],[352,1450]],
  gold7:[[500,903],[562,903],[562,1002],[500,1002]],
  netA:[[150,470],[390,440],[420,640],[175,680]],
  netB:[[560,1292],[900,1266],[915,1452],[575,1480]],
  netC:[[300,935],[520,905],[545,1110],[325,1140]],
  paper:[[300,1180],[800,1150],[860,1420],[260,1460]],
};
// slow camera per photo: scale s0→s1 about a focus point
const KB=[
  {f:[566,1000],s0:1.0,s1:1.28},{f:[560,980],s0:1.12,s1:1.0},{f:[700,1330],s0:1.22,s1:1.0},
  {f:[470,700],s0:1.08,s1:1.16,dy:230},{f:[545,1000],s0:1.06,s1:1.16},{f:[560,1300],s0:1.0,s1:1.1},
  {f:[531,952],s0:1.55,s1:1.0},{f:[600,960],s0:1.12,s1:1.0},{f:[560,1400],s0:1.0,s1:1.1}];

// ---- surface helpers: keep every artwork at its true proportions on the surface (no stretching)
const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const surf=q=>({w:(dist(q[0],q[1])+dist(q[3],q[2]))/2,h:(dist(q[0],q[3])+dist(q[1],q[2]))/2});
function sub(q,u0,v0,u1,v1){const H_=homog(q);return [H_(u0,v0),H_(u1,v0),H_(u1,v1),H_(u0,v1)];}
// place art (canvas) centred at (uc,vc) on surface q, uw = fraction of the surface width; height follows the art's aspect
function fit(q,art,uc,vc,uw){const S=surf(q);const uh=uw*S.w*(art.height/art.width)/S.h;return sub(q,uc-uw/2,vc-uh/2,uc+uw/2,vc+uh/2);}
const [tmpC,TMP]=cv(W,H);
// print = warp into a clean layer, then multiply that layer onto the photo once (no seams, the card's light stays)
function print(g,art,q,alpha,op='multiply'){if(alpha<=0)return;TMP.setTransform(1,0,0,1,0,0);TMP.clearRect(0,0,W,H);warp(TMP,art,q,{n:16});
  g.save();g.globalAlpha=alpha;g.globalCompositeOperation=op;g.drawImage(tmpC,0,0);g.restore();}

const BRAND='الدولية';
// label sized to the surface aspect (w×h px), k: 0 = brand big, 1 = product name big
function printLabel(k,w,h){const [c,g]=cv(w,h);g.direction='rtl';g.textAlign='center';const m=w*.06,cx=w/2;
  g.fillStyle='#1E3A33';rr(g,m,m,w-2*m,h-2*m,w*.05);g.fill();
  const bw=w*.62,by=h*.80;g.fillStyle='#E8D6AE';g.beginPath();g.arc(cx,by,bw/2,0,Math.PI);g.fill();
  for(let i=0;i<30;i++){const r1=Math.sin(i*12.9898)*43758.5453,a=(r1-Math.floor(r1))*Math.PI,r2=Math.sin(i*78.233)*43758.5453,rad=bw*.08+(r2-Math.floor(r2))*bw*.36;
    g.fillStyle=i%3?'#D8B271':'#C59E5A';g.beginPath();g.arc(cx+Math.cos(a)*rad,by+4-Math.abs(Math.sin(a))*bw*.04-(r2-Math.floor(r2))*bw*.04,bw*.045,0,7);g.fill();}
  const fit1=(txt,size,maxW)=>{g.font=`700 ${size}px Plex`;const tw=g.measureText(txt).width;return tw>maxW?size*maxW/tw:size;};
  const bs=fit1(BRAND,lerp(w*.2,w*.085,k),w*.78),ns=fit1('حمص',lerp(w*.1,w*.34,k),w*.8);
  g.fillStyle='#F2EEE6';g.font=`700 ${bs}px Plex`;g.fillText(BRAND,cx,lerp(h*.27,h*.16,k));
  g.fillStyle=k>.5?GOLD:'#cfe3dc';g.font=`700 ${ns}px Plex`;g.fillText('حمص',cx,lerp(h*.37,h*.42,k));
  g.fillStyle='rgba(242,238,230,.7)';g.font=`600 ${Math.max(14,w*.05)}px Plex`;g.fillText('حبوب مختارة · 400 غ',cx,lerp(h*.44,h*.5,k));
  return c;}
const cache={};const label=(k,w,h)=>{const key=Math.round(cl(k)*20)+'_'+w+'_'+h;return cache[key]||(cache[key]=printLabel(Math.round(cl(k)*20)/20,w,h));};
const sizeOf=(q,base)=>{const S=surf(q);return [Math.round(base),Math.round(base*S.h/S.w)];};
const [slotC,SL]=cv(400,400);
function drawSlot(p,q){SL.clearRect(0,0,400,400);SL.fillStyle='rgba(20,20,24,.55)';rr(SL,24,24,352,352,30);SL.fill();SL.strokeStyle=`rgba(230,184,76,${.6+.4*q})`;SL.lineWidth=14;SL.setLineDash([28,18]);rr(SL,24,24,352,352,30);SL.stroke();SL.setLineDash([]);
  SL.globalAlpha=p;SL.fillStyle=GOLD;SL.font='700 230px Plex';SL.textAlign='center';SL.fillText('؟',200,282);SL.globalAlpha=1;return slotC;}
const [tickC,TK]=cv(400,400);TK.strokeStyle=GOLD;TK.lineWidth=40;TK.lineCap='round';TK.lineJoin='round';TK.beginPath();TK.moveTo(70,210);TK.lineTo(160,300);TK.lineTo(330,110);TK.stroke();
function stamp(txt,col,w=700,h=260,size=110){const [c,g]=cv(w,h);g.strokeStyle=col;g.lineWidth=14;rr(g,14,14,w-28,h-28,30);g.stroke();g.fillStyle=col;g.font=`700 ${size}px Plex`;g.textAlign='center';g.direction='rtl';g.fillText(txt,w/2,h/2+size*.36);return c;}
let ST=null;function stamps(){if(ST)return ST;ST={print:stamp('قبل الطباعة','#B8862A'),good:stamp('✓ يشد','#1F8F55',560,230,104),bad:stamp('✕ يطيّح','#C23A31',560,230,104),
  guide:(()=>{const [w,h]=sizeOf(Q.netC,640);const [c,g]=cv(w,h);g.fillStyle='#14141a';rr(g,0,0,w,h,30);g.fill();g.direction='rtl';g.textAlign='right';const r=w-50;
    g.fillStyle=GOLD;g.font='700 40px Plex';g.fillText('نوري | NORI',r,90);g.fillRect(r-60,110,60,4);
    g.fillStyle='#F2EEE6';g.font='700 96px Plex';g.fillText('دليل',r,250);g.fillStyle=GOLD;g.font='700 84px Plex';g.fillText('علب الجمعية',r,360);
    g.fillStyle='rgba(242,238,230,.65)';g.font='600 34px Plex';g.fillText('شنو اللي يشد… وشنو اللي يطيّح',r,h-70);return c;})()};return ST;}

// ---- per-photo decals (drawn in photo space, under the same camera move)
function brackets(g,q,a,pad=16,len=34){if(a<=0)return;const xs=q.map(p=>p[0]),ys=q.map(p=>p[1]);const x0=Math.min(...xs)-pad,x1=Math.max(...xs)+pad,y0=Math.min(...ys)-pad,y1=Math.max(...ys)+pad;
  g.save();g.globalAlpha=a;g.strokeStyle=GOLD;g.lineWidth=6;g.lineCap='round';g.shadowColor='rgba(230,184,76,.7)';g.shadowBlur=18;
  [[x0,y0,1,1],[x1,y0,-1,1],[x1,y1,-1,-1],[x0,y1,1,-1]].forEach(([x,y,sx,sy])=>{g.beginPath();g.moveTo(x+sx*len,y);g.lineTo(x,y);g.lineTo(x,y+sy*len);g.stroke();});g.restore();}
function glow(g,x,y,r,a){if(a<=0)return;g.save();g.globalCompositeOperation='screen';const rg=g.createRadialGradient(x,y,0,x,y,r);rg.addColorStop(0,`rgba(255,214,130,${.55*a})`);rg.addColorStop(1,'rgba(255,214,130,0)');g.fillStyle=rg;g.fillRect(x-r,y-r,2*r,2*r);g.restore();}
function bowlPath(g){g.beginPath();g.ellipse(783,1296,176,54,0,Math.PI,2*Math.PI);g.lineTo(959,1300);g.bezierCurveTo(950,1420,880,1500,783,1502);g.bezierCurveTo(686,1500,616,1420,607,1300);g.closePath();}
function note(g,txt,a){if(a<=0)return;g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=a*.6;g.font='600 26px Plex';g.fillStyle='#fff';g.textAlign='center';g.direction='rtl';g.fillText(txt,W/2,1640);g.restore();}
const DEC=[
 // 01 shelf: focus brackets + light on the one box
 (g,t)=>{const a=eOut(seg(t,T(3)-.1,T(3)+.4));glow(g,566,1000,260,a*(.8+.2*Math.sin(t*5)));brackets(g,Q.gold1,a);},
 // 02 desk: the designer's label is printed on the front panel of the flat box (true proportions), tick on «قرر»
 (g,t)=>{const p=eIO(seg(t,T(18)-.2,T(18)+.9));const [w,h]=sizeOf(Q.net,360);const L=label(0,w,h);
   if(p>0){TMP.setTransform(1,0,0,1,0,0);TMP.clearRect(0,0,W,H);warp(TMP,L,Q.net,{n:16,v1:Math.max(.001,p)});g.save();g.globalAlpha=.95;g.globalCompositeOperation='multiply';g.drawImage(tmpC,0,0);g.restore();}
   const tk=eOut6(seg(t,T(19),T(19)+.3));if(tk>0){const s=lerp(1.5,1,tk);print(g,tickC,fit(Q.net,tickC,.5,.62,.7*s),tk,'source-over');}},
 // 03 colour row: the yellow row lights up on «لون واحد», a 2 m tape on the floor on «مترين»
 (g,t)=>{const a=eOut(seg(t,T(31),T(31)+.5));g.save();g.globalCompositeOperation='screen';g.globalAlpha=a*(.5+.15*Math.sin(t*4));const lg=g.createLinearGradient(0,1110,0,1260);
   lg.addColorStop(0,'rgba(255,200,90,0)');lg.addColorStop(.5,'rgba(255,200,90,.6)');lg.addColorStop(1,'rgba(255,200,90,0)');g.fillStyle=lg;g.fillRect(60,1110,960,150);g.restore();
   const m=eOut6(seg(t,T(37),T(38)+.3));if(m>0){g.save();g.strokeStyle=GOLD;g.lineWidth=8;g.setLineDash([26,16]);g.shadowColor='rgba(230,184,76,.7)';g.shadowBlur=14;
   g.beginPath();g.moveTo(180,1760);g.lineTo(180+700*m,1700);g.stroke();g.setLineDash([]);g.fillStyle=GOLD;g.font='700 60px Plex';g.textAlign='center';g.globalAlpha=m;g.fillText('2 متر',540,1680);g.restore();}},
 // 04 hand: an empty square label slot printed on the box (true square), «؟» on «تقرر»
 (g,t)=>{const q=.5+.5*Math.sin(t*6);const p=eOut(seg(t,T(52),T(52)+.3));const a=eOut(seg(t,T(45),T(45)+.4));
   print(g,drawSlot(p,q*eOut(seg(t,T(46),T(46)+.3))),fit(Q.hand,slotC,.42,.2,.6),a,'source-over');},
 // 05 box + chickpeas: label printed on the box at the face's proportions; brand shrinks, «حمص» grows; the bowl stays in front
 (g,t)=>{const a=eOut(seg(t,T(53)-.15,T(53)+.35));const k=eIO(seg(t,T(57)-.1,T(57)+.8));const [w,h]=sizeOf(Q.box5,560);
   print(g,label(k,w,h),Q.box5,a);
   if(a>0){g.save();bowlPath(g);g.clip();g.globalAlpha=1;g.drawImage(IMG[4],0,0,W,H);g.restore();}
   if(t>T(62)){const f=Math.exp(-(t-T(62))*2.5);glow(g,545,940,260,f);}
   note(g,'«'+BRAND+'» براند وهمي سويته للتوضيح',a);},
 // 06 printer: «قبل الطباعة» stamped on the sheet (the glass lens is real 3D)
 (g,t)=>{const p=eOut6(seg(t,T(76),T(76)+.3));if(p<=0)return;const S=stamps();print(g,S.print,fit(Q.paper,S.print,.5,.5,.62*lerp(1.4,1,p)),cl(p*2)*.92);},
 // 07 far shelf: brackets on our box, a 10-box band that follows the shelf's slant, the 3 s ring, red on «غيّر»
 (g,t)=>{brackets(g,Q.gold7,eOut(seg(t,SCN[6]+.3,SCN[6]+.8)),10,18);const [cx,cy]=qc(Q.gold7);
   const a10=eOut(seg(t,T(84),T(84)+.4))*(1-seg(t,T(88)-.3,T(88)));if(a10>0){g.save();g.globalAlpha=a10;g.strokeStyle='rgba(242,238,230,.9)';g.lineWidth=4;g.setLineDash([12,9]);
     g.beginPath();g.moveTo(215,876);g.lineTo(845,893);g.lineTo(845,1006);g.lineTo(215,1023);g.closePath();g.stroke();g.restore();}
   if(t>T(88)){const a=eOut(seg(t,T(88),T(88)+.4));const run=seg(t,T(91),T(91)+1.4);const bad=t>T(93);g.save();g.globalAlpha=a;g.lineWidth=10;g.strokeStyle='rgba(255,255,255,.18)';g.beginPath();g.arc(cx,cy,95,0,7);g.stroke();
     g.strokeStyle=bad?'#FF5A52':GOLD;g.lineCap='round';g.shadowColor=bad?'rgba(255,90,82,.8)':'rgba(230,184,76,.8)';g.shadowBlur=20;g.beginPath();g.arc(cx,cy,95,-Math.PI/2,-Math.PI/2+Math.PI*2*(1-run));g.stroke();
     g.shadowBlur=0;g.fillStyle='#fff';g.font='700 64px Plex';g.textAlign='center';g.fillText(String(Math.max(0,3-Math.floor(run*3))),cx,cy-120);g.restore();
     if(bad){const b=eOut6(seg(t,T(93),T(93)+.25));g.save();g.globalAlpha=b;g.strokeStyle='#FF5A52';g.lineWidth=12;g.lineCap='round';g.beginPath();g.moveTo(cx-34,cy-40);g.lineTo(cx+34,cy+40);g.moveTo(cx+34,cy-40);g.lineTo(cx-34,cy+40);g.stroke();g.restore();}}},
 // 08 flat lay: the guide card printed on a box net (its own proportions), then «يشد» / «يطيّح» stamped on two nets
 (g,t)=>{const S=stamps();print(g,S.guide,fit(Q.netC,S.guide,.5,.5,.94),eOut(seg(t,T(101)-.1,T(101)+.4))*.97,'source-over');
   const pa=eOut6(seg(t,T(103),T(103)+.3)),pb=eOut6(seg(t,T(105),T(105)+.3));
   if(pa>0)print(g,S.good,fit(Q.netA,S.good,.5,.5,.82*lerp(1.4,1,pa)),cl(pa*2)*.95);
   if(pb>0)print(g,S.bad,fit(Q.netB,S.bad,.5,.5,.7*lerp(1.4,1,pb)),cl(pb*2)*.95);},
 // 09 trolley: the CTA (3D glass) sits above it
 (g,t)=>{glow(g,560,1420,320,eOut(seg(t,T(112),T(112)+.5))*.7);},
];

function drawPhotoScene(g,k,alpha,t){if(alpha<=0)return;const im=IMG[k];if(!im.complete||!im.naturalWidth)return;
  const a=SCN[k],b=SCN[k+1],life=seg(t,a-.3,b+.3),kb=KB[k],s=lerp(kb.s0,kb.s1,eIO(life));
  g.save();g.globalAlpha=alpha;g.setTransform(s,0,0,s,kb.f[0]*(1-s),kb.f[1]*(1-s)+(kb.dy||0));
  g.drawImage(im,0,0,W,H);
  g.globalAlpha=1;g.save();g.globalAlpha=alpha;DEC[k](g,t);g.restore();
  g.restore();}
window.composite=function(g,t,PH,wt){WT=wt;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle=INK;g.fillRect(0,0,W,H);
  let k=0;for(let i=0;i<9;i++)if(t>=SCN[i])k=i;
  const fade=k>0?seg(t,SCN[k]-.05,SCN[k]+.4):1;
  if(fade<1)drawPhotoScene(g,k-1,1,t);
  drawPhotoScene(g,k,eIO(fade),t);
  g.setTransform(1,0,0,1,0,0);
  // light grade so captions and 3D stay on top, photo stays the star
  g.fillStyle='rgba(12,12,14,0.18)';g.fillRect(0,0,W,H);
  const v=g.createRadialGradient(540,1000,380,540,1000,1150);v.addColorStop(0,'rgba(12,12,14,0)');v.addColorStop(1,'rgba(12,12,14,.6)');g.fillStyle=v;g.fillRect(0,0,W,H);};

})();
