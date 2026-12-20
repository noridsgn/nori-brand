// «أشهر سهم بالعالم» (Sun 20 Dec 2026). «سهم» first reads as a stock (NORI's idea), then the real arrow: the gap between two letters.
const END=41.4,T=i=>WT[i][0];
const CT=T(68)-.12;
const SC={trade:[0,T(7)-.12],logo:[T(7)-.12,T(55)-.1],cmp:[T(55)-.1,CT],cta:[CT,END]};
const HITS=[T(5)+.1,T(8),T(21),T(34)+.14,T(48),T(53)+.05,T(61),T(67),T(69)];
const G=GOLD,w=(s,i,c)=>[s,T(i),c],RED='#FF6B5F',GRN='#2FBF71',CREAM='#D3CEC3';
// captions = exactly what he said. [text, start, colour]
const PH=[
 {a:0,b:T(3)-.1,l1:[['أشهر',-.4],['سهم',-.2,G]],l2:[w('بالعالم…',2)]},
 {a:T(3),b:T(7)-.1,l1:[w('لا',3),w('لا،',4)],l2:[w('مو',5,RED),w('هذا.',6,RED)]},
 {a:T(7),b:T(9)-.1,l1:[w('هذا',7,G),w('هذا.',8,G)]},
 {a:T(9),b:T(12)-.1,l1:[w('محد',9)],l2:[w('رسمه.',11,G)]},
 {a:T(12),b:T(14)-.1,l1:[w('بلوقو',12)],l2:[w('فيديكس،',13,G)]},
 {a:T(14),b:T(19)-.1,l1:[w('بين',14),w('حرف',15),w('الإي',16,G)],l2:[w('وحرف',17),w('الإكس.',18,G)]},
 {a:T(19),b:T(22)-.1,l1:[w('فيه',19),w('سهم',20)],l2:[w('أبيض.',21,G)]},
 {a:T(22),b:T(27)-.1,l1:[w('وناس',22),w('وايد',23)],l2:[w('ما',24),w('انتبهوا',25),w('له.',26)]},
 {a:T(27),b:T(31)-.1,l1:[w('هذا',27),w('اسمه',28)],l2:[w('الفراغ',29,G),w('السلبي:',30,G)]},
 {a:T(31),b:T(37)-.1,l1:[w('المسافة',31),w('بين',32),w('الأشكال',33)],l2:[w('تصير',34),w('شكل',35,G),w('ثاني.',36,G)]},
 {a:T(37),b:T(41)-.1,l1:[w('بس',37),w('السهم',38)],l2:[w('مو',39,G),w('صدفة.',40,G)]},
 {a:T(41),b:T(45)-.1,l1:[w('فيه',41),w('سبب',42)],l2:[w('خلاه',43),w('يشتغل.',44)]},
 {a:T(45),b:T(49)-.1,l1:[w('والشكل',45),w('المخفي',46)],l2:[w('له',47),w('معنى.',48,G)]},
 {a:T(49),b:T(52)-.1,l1:[w('سهم',49,G)],l2:[w('لشركة',50),w('توصيل،',51)]},
 {a:T(52),b:T(55)-.1,l1:[w('يعني',52)],l2:[w('حركة',53,G),w('سريعة.',54,G)]},
 {a:T(55),b:T(58)-.1,l1:[w('وهني',55),w('الفرق',56)],l2:[w('بين',57)]},
 {a:T(58),b:T(62)-.1,l1:[w('لوقو',58),w('ذكي',59,G)],l2:[w('ولوقو',60),w('متعب.',61,RED)]},
 {a:T(62),b:T(66)-.08,l1:[w('الشكل',62),w('المخفي',63)],l2:[w('يزيد',64,G),w('اللوقو،',65)]},
 {a:T(66),b:CT,l1:[w('ما',66),w('يعقّده.',67,G)]},
 {a:T(68),b:T(73)-.1,l1:[w('علّق',68),w('«فراغ»',69,G)],l2:[w('ويوصلك',70),w('بالخاص',72)]},
 {a:T(73),b:T(79)-.1,l1:[w('ملف',73),w('فيه',74),w('8',75,G),w('لوقوات',76,G)],l2:[w('بالفراغ',77),w('السلبي،',78)]},
 {a:T(79),b:END+1,l1:[w('وتمرين',79),w('على',80)],l2:[w('اسم',81,G),w('براندك.',82,G)]},
];
//HELPERS
function icoin(r,col,draw,metal=0){const o=new THREE.Group();const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,.16,72),new THREE.MeshPhysicalMaterial({color:col,metalness:metal,roughness:.32,clearcoat:.5,envMapIntensity:.5}));m.rotation.x=Math.PI/2;o.add(m);const [c,g]=cv(300,300);draw(g);const f=plane(tex(c),r*2,r*2);f.position.z=.09;o.add(f);return o;}
// ---------- 1) the stock card: candles grow one by one, then «لا لا، مو هذا»
const TR=new THREE.Group();scene.add(TR);const trCard=new THREE.Group();TR.add(trCard);const trC=cv(840,660);
{const m=new THREE.Mesh(new RoundedBoxGeometry(4.2,3.3,.14,6,.07),new THREE.MeshPhysicalMaterial({color:'#0D0D10',roughness:.75,envMapIntensity:.2}));const f=plane(tex(trC[0]),4.2,3.3);f.position.z=.075;
 const rim=new THREE.Mesh(new RoundedBoxGeometry(4.28,3.38,.1,6,.08),new THREE.MeshPhysicalMaterial({color:GOLD,metalness:.6,roughness:.35}));rim.position.z=-.03;trCard.add(rim,m,f);trCard.f=f;}
const CD=[];{seed=7;let p=.04;const U=[1,1,0,1,1,0,1,0,1,1,1,0,1,1,0,1,1,1];for(let i=0;i<18;i++){const up=U[i],d=(.04+rnd()*.045)*(up?1:-.75);CD.push({o:p,c:p+d,h:Math.max(p,p+d)+.012+rnd()*.03,l:Math.min(p,p+d)-.012-rnd()*.03,up});p+=d;}const mx=Math.max(...CD.map(k=>k.h));CD.forEach(k=>{for(const q of'ochl')k[q]/=mx;});}
let trK=-1;
function drawTrade(t){const k=(Math.round(Math.min(t,T(7))*60));if(k==trK)return;trK=k;const [c,g]=trC;g.clearRect(0,0,840,660);
 const bad=seg(t,T(3)-.02,T(3)+.22),dead=seg(t,T(5),T(5)+.25);
 g.direction='rtl';g.textAlign='right';g.fillStyle='#F2EEE6';g.font='700 56px Plex';g.fillText('السهم',786,100);
 g.fillStyle='rgba(242,238,230,.5)';g.font='600 30px Plex';g.fillText('آخر 18 يوم',786,150);
 const pct=2.41*eOut(seg(t,-.3,T(2)+.1));const col=bad>.5?'#E5484D':GRN;g.direction='ltr';g.textAlign='left';g.font='700 62px Plex';g.fillStyle=col;g.fillText((bad>.5?'−':'+')+pct.toFixed(2)+'%',104,102);
 g.beginPath();if(bad>.5){g.moveTo(54,62);g.lineTo(90,62);g.lineTo(72,96);}else{g.moveTo(54,96);g.lineTo(90,96);g.lineTo(72,62);}g.closePath();g.fill();
 g.strokeStyle='rgba(255,255,255,.07)';g.lineWidth=2;for(let i=0;i<4;i++){const y=215+i*125;g.beginPath();g.moveTo(54,y);g.lineTo(786,y);g.stroke();}
 const Y=v=>600-v*395,dx=40.6;
 CD.forEach((q,i)=>{const a=-.62+i*(T(2)+.5)/18,p=eOut(seg(t,a,a+.3));if(p<=0)return;const x=66+i*dx,mid=(q.o+q.c)/2,L=v=>Y(mid+(v-mid)*p);
  g.globalAlpha=Math.min(1,p*2)*(1-.55*dead);g.fillStyle=g.strokeStyle=bad>.5?(i>18-bad*30?'#E5484D':(q.up?GRN:'#E5484D')):(q.up?GRN:'#E5484D');if(dead>0&&bad>.5)g.fillStyle=g.strokeStyle='#E5484D';
  g.lineWidth=4;g.beginPath();g.moveTo(x+12,L(q.h));g.lineTo(x+12,L(q.l));g.stroke();const y1=L(Math.max(q.o,q.c)),y2=L(Math.min(q.o,q.c));rr(g,x-2,y1,28,Math.max(8,y2-y1),5);g.fill();});
 g.globalAlpha=1;trCard.f.material.map.needsUpdate=true;}
const upC=icoin(.6,'#1C9A55',g=>{g.strokeStyle='#fff';g.lineWidth=34;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(150,222);g.lineTo(150,84);g.moveTo(92,140);g.lineTo(150,80);g.lineTo(208,140);g.stroke();});TR.add(upC);
const xC=coin('✕',.78,'#C4262D','#fff');TR.add(xC);
// ---------- 2) the two letters on a matte board. The arrow is only the gap between them.
const LG=new THREE.Group();scene.add(LG);const LC=new THREE.Group();LG.add(LC);const LS=2.45;
const lgBoard=new THREE.Mesh(new RoundedBoxGeometry(4.5,3.5,.1,5,.05),new THREE.MeshPhysicalMaterial({color:CREAM,roughness:.82}));lgBoard.renderOrder=-2;LC.add(lgBoard);
const shp=p=>{const s=new THREE.Shape();p.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath();return s;};
const EW=.58,ST=.2,XW=.66,XS=.24,XH=.62,YB=XH*(XW-2*XS)/(2*(XW-XS)),OX=-(XW-EW)/2;
const eP=[[-EW,0],[0,0],[0,.2],[-EW+ST,.2],[-EW+ST,.42],[0,.42],[0,XH],[-EW+ST,XH],[-EW+ST,.8],[0,.8],[0,1],[-EW,1]];
const xP=[[0,0],[XS,0],[XW/2,YB],[XW-XS,0],[XW,0],[(XW+XS)/2,XH/2],[XW,XH],[XW-XS,XH],[XW/2,XH-YB],[XS,XH],[0,XH],[(XW-XS)/2,XH/2]];
const aP=[[-EW+ST,.2],[0,.2],[0,0],[(XW-XS)/2,XH/2],[0,XH],[0,.42],[-EW+ST,.42]];
const AC=[(-EW+ST+(XW-XS)/2)/2,XH/2];
const inkM=()=>new THREE.MeshPhysicalMaterial({color:'#060607',roughness:.85,envMapIntensity:.15,transparent:true});
function letter(P){const g=new THREE.ExtrudeGeometry(shp(P),{depth:.045,bevelEnabled:false,curveSegments:1});const m=new THREE.Mesh(g,inkM());const e=new THREE.LineSegments(new THREE.EdgesGeometry(g),new THREE.LineBasicMaterial({color:GOLD,transparent:true,opacity:0,toneMapped:false}));const o=new THREE.Group();o.add(m,e);o.m=m;o.e=e;o.scale.setScalar(LS);LC.add(o);return o;}
const LE=letter(eP),LX=letter(xP),GC=new THREE.Color('#B8862B');
const arrG=new THREE.ExtrudeGeometry(shp(aP),{depth:.045,bevelEnabled:true,bevelSize:.008,bevelThickness:.008,bevelSegments:3});arrG.translate(-AC[0],-AC[1],0);
const arrM=new THREE.MeshStandardMaterial({color:'#B07A14',emissive:'#3A2A08',emissiveIntensity:1,roughness:.45,metalness:.25});
const arr=new THREE.Mesh(arrG,arrM);LG.add(arr);
const AH=[(AC[0]+OX)*LS,(AC[1]-.5)*LS];  // the arrow's home: inside the gap
const chipF=slab(2.0,.62,{r:.3,col:'#17171B',ink:'#F2EEE6',txt:'FedEx',size:70,line:GOLD});LG.add(chipF);
const chipN=slab(3.3,.62,{r:.3,col:'#17171B',ink:GOLD,txt:'Negative space',size:62,line:GOLD});LG.add(chipN);
const qs=[0,1,2].map(()=>{const c=coin('؟',.3,'#2A2A2F','#F2EEE6');LG.add(c);return c;});
const bigQ=coin('؟',.62,GOLD);LG.add(bigQ);
const lensA=new THREE.Group();{const lg=new THREE.Mesh(new THREE.SphereGeometry(1,96,64),clearGlass());lg.material.thickness=1.25;lg.material.attenuationDistance=30;lg.scale.z=.42;lensA.add(lg,lensRim);}scene.add(lensA);
const box=new THREE.Group();{const b=new THREE.Mesh(new RoundedBoxGeometry(2.5,1.75,1.5,4,.05),new THREE.MeshPhysicalMaterial({color:'#8A5E34',roughness:.9}));const tp=new THREE.Mesh(new THREE.BoxGeometry(.42,1.76,1.52),new THREE.MeshPhysicalMaterial({color:'#B9A27A',roughness:.8}));box.add(b,tp);}LG.add(box);
const streaks=[...Array(7)].map((_,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1,.035),new THREE.MeshBasicMaterial({color:i%2?GOLD:'#fff',transparent:true,toneMapped:false}));LG.add(m);return m;});
// ---------- 3) two marks for a fictional brand («ورقة»): the clean one and the tired one
const CM=new THREE.Group();scene.add(CM);
function leaf(g,cx,cy,s,rot=0){g.save();g.translate(cx,cy);g.rotate(rot);g.beginPath();g.moveTo(0,-s);g.bezierCurveTo(s*.95,-s*.35,s*.7,s*.75,0,s);g.bezierCurveTo(-s*.7,s*.75,-s*.95,-s*.35,0,-s);g.closePath();g.restore();}
function mkCard(draw){const [c,g]=cv(500,640);g.fillStyle=CREAM;g.fillRect(0,0,500,640);draw(g);const r=new THREE.Group();const b=new THREE.Mesh(new RoundedBoxGeometry(2.52,3.22,.08,4,.04),new THREE.MeshPhysicalMaterial({color:'#D9D4C9',roughness:.8}));b.renderOrder=-2;const f=new THREE.Mesh(new THREE.PlaneGeometry(2.5,3.2),new THREE.MeshBasicMaterial({map:tex(c),toneMapped:false}));f.renderOrder=-1;f.position.z=.045;r.add(b,f);r.f=f;r.b=b;CM.add(r);return r;}
const nameOf=(g)=>{g.fillStyle=INK;g.font='700 64px Plex';g.direction='rtl';g.textAlign='center';g.fillText('ورقة',250,560);};
const cGood=mkCard(g=>{g.fillStyle=INK;g.beginPath();g.arc(250,265,165,0,7);g.fill();g.fillStyle=CREAM;leaf(g,250,265,112,.5);g.fill();g.strokeStyle=INK;g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(205,330);g.lineTo(296,198);g.stroke();nameOf(g);});
const cBad=mkCard(g=>{g.strokeStyle=INK;g.lineWidth=5;g.beginPath();g.arc(250,265,188,0,7);g.stroke();g.setLineDash([4,9]);g.beginPath();g.arc(250,265,176,0,7);g.stroke();g.setLineDash([]);
 g.fillStyle=INK;g.beginPath();g.arc(250,265,165,0,7);g.fill();g.fillStyle=CREAM;leaf(g,205,225,62,.5);g.fill();
 g.beginPath();g.moveTo(262,180);g.lineTo(330,180);g.lineTo(330,160);g.lineTo(372,198);g.lineTo(330,236);g.lineTo(330,216);g.lineTo(262,216);g.closePath();g.fill();
 g.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,r=i%2?19:44;g.lineTo(190+r*Math.cos(a),335+r*Math.sin(a));}g.closePath();g.fill();
 g.beginPath();g.moveTo(300,262);g.lineTo(256,338);g.lineTo(290,338);g.lineTo(270,402);g.lineTo(338,312);g.lineTo(302,312);g.lineTo(326,262);g.closePath();g.fill();
 g.strokeStyle=CREAM;g.lineWidth=4;g.beginPath();g.arc(250,265,148,.2,2.6);g.stroke();
 nameOf(g);g.font='600 26px Plex';g.fillStyle='rgba(12,12,14,.7)';g.fillText('قهوة · ورق · توصيل · طبيعي',250,606);});
const lbG=slab(1.5,.58,{r:.28,col:'#B8862B',ink:INK,txt:'ذكي',size:64});CM.add(lbG);
const lbB=slab(1.5,.58,{r:.28,col:'#A81F26',ink:'#fff',txt:'متعب',size:64});CM.add(lbB);
const okC=coin('✓',.58,GOLD);CM.add(okC);
// ---------- transitions: rise + fade, overlapping (no hard cuts)
const ROOTS=[[TR,...SC.trade],[LG,...SC.logo],[CM,...SC.cmp],[cta,...SC.cta],[nun,...SC.cta]].map(([r,a,b])=>({r,a,b}));
ROOTS.forEach(Q=>{const h=new THREE.Group();scene.add(h);scene.remove(Q.r);h.add(Q.r);Q.h=h;});
function resetRoots(){for(const Q of ROOTS)Q.h.traverse(m=>{if(m.material&&!(m.material.transmission>0)){if(m.userData.o0===undefined)m.userData.o0=m.material.opacity,m.userData.t0=m.material.transparent;m.material.opacity=m.userData.o0;m.material.transparent=m.userData.t0;}});}
function applyRoots(t){for(const Q of ROOTS){const i=Q.a<=0?1:eOut(seg(t,Q.a-.06,Q.a+.46)),o=Q.b>=END?0:seg(t,Q.b-.36,Q.b+.02)**2;const e=i*(1-o);Q.h.position.y=(1-i)*-1.6+o*1.5;Q.h.scale.setScalar(lerp(.92,1,e));Q.h.visible=e>.004;
 if(e<.999)Q.h.traverse(m=>{if(m.material&&!(m.material.transmission>0)){m.material.transparent=true;m.material.opacity*=e;}});}}
const path=(t,K)=>{let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;if(i>=K.length-1)return K[K.length-1].slice(1);const a=K[i],b=K[i+1],k=eIO(seg(t,a[0],b[0]));return [lerp(a[1],b[1],k),lerp(a[2],b[2],k)];};
const pulse=(t,a,d=.5)=>Math.sin(seg(t,a,a+d)*Math.PI);
window.__dbg=()=>[LE.m.material.opacity,LX.m.material.opacity,LE.m.material.transparent,LX.m.material.transparent,LX.m.renderOrder,LX.m.material.depthWrite];
function setScene(t){
 cam.position.set(Math.sin(t*.6)*.1,Math.cos(t*.5)*.07,20);let sh=0;for(const a of HITS)sh+=t>a?Math.exp(-(t-a)*9)*.045:0;cam.position.x+=Math.sin(t*90)*sh;cam.position.y+=Math.cos(t*77)*sh;
 bgPlane.position.set(cam.position.x,cam.position.y*.92,-6);
 // ===== 1 stock card
 if(t<SC.trade[1]+.3){drawTrade(t);
  const inn=eOut(seg(t,-.35,.35)),no=t>T(3)?Math.sin((t-T(3))*42)*Math.exp(-(t-T(3))*6)*.09:0,fall=eIn(seg(t,T(6)+.12,T(6)+.85));
  TR.position.set(0,-.7,0);trCard.position.set(no*1.2,-fall*7.5,fall*1.5);trCard.rotation.set(-.05+fall*.9,lerp(.55,0,inn)+.1*Math.sin(t*1.1),no*.5-fall*.7);trCard.scale.setScalar(lerp(.86,1,inn));
  const u=sp(t,T(1)-.12,.55)*(1-seg(t,T(3)-.05,T(3)+.18));pop(upC,u);upC.position.set(1.55,1.55+.06*Math.sin(t*4),.5);upC.rotation.y=(1-Math.min(1,u))*3+.2*Math.sin(t*2.4);
  const x=sp(t,T(5)-.04,.5)*(1-seg(t,T(6)+.3,T(6)+.6));pop(xC,x);xC.position.set(0,-.1,.9);xC.rotation.y=(1-Math.min(1,x))*-3;}
 // ===== 2 the letters
 if(t>SC.logo[0]-.3&&t<SC.logo[1]+.3){
  const inn=sp(t,SC.logo[0]+.02,.7,6,9);
  const orbit=eIO(seg(t,T(27)-.2,T(28)+.3))*(1-eIO(seg(t,T(31)-.3,T(31)+.3)));
  const push=eIO(seg(t,T(19)-.15,T(20)))*(1-eIO(seg(t,T(27)-.3,T(27)+.2)));
  const mean=eIO(seg(t,T(45)-.05,T(46)+.25));               // «له معنى»: the board steps back, the arrow comes forward
  const a2w=eOut(seg(t,T(20)-.05,T(20)+.25))*(1-eIO(seg(t,T(24)-.1,T(25)+.3)));
  LG.position.set(0,-.62,0);LG.rotation.set(-.04,(1-Math.min(1,inn))*-1.1+.09*Math.sin(t*.8)+orbit*.55*Math.sin((t-T(27))*1.3+.6),0);LG.scale.setScalar(1+.1*push);
  LC.position.set(0,mean*.7,-mean*3.2);LC.scale.setScalar(1-.1*mean);lgBoard.material.color.set(CREAM).multiplyScalar(1-.62*mean-.5*a2w);
  // letters: lift on their names, ghost on «الفراغ السلبي», slide apart on «المسافة», slam on «تصير»
  const eUp=pulse(t,T(16)-.1,T(17)-T(16)+.15),xUp=pulse(t,T(18)-.1,.95);
  const ghost=eIO(seg(t,T(29)-.1,T(29)+.3))*(1-eIO(seg(t,T(31)-.2,T(31)+.15)));
  const apart=eIO(seg(t,T(31)-.05,T(32)+.2))*(1-eOut6(seg(t,T(34)-.02,T(34)+.14)));
  const sl=t>T(34)+.14?Math.sin((t-T(34)-.14)*40)*Math.exp(-(t-T(34)-.14)*10)*.03:0;
  LE.position.set(OX*LS-apart*.55-sl,-.5*LS,.05+eUp*.5);LX.position.set(OX*LS+apart*.55+sl,-.5*LS,.05+xUp*.5);
  LE.m.material.opacity=(1-.82*ghost)*(1-.55*xUp);LX.m.material.opacity=(1-.82*ghost)*(1-.55*eUp);LE.e.material.opacity=LX.e.material.opacity=ghost;
  LE.m.material.color.set('#060607').lerp(GC,eUp);LX.m.material.color.set('#060607').lerp(GC,xUp);
  // the arrow piece: flash on the 2nd «هذا», gone on «محد رسمه», white on «سهم أبيض», gold on «الفراغ السلبي» / «شكل ثاني», then it leaves the board
  const a1=eOut(seg(t,T(8)-.05,T(8)+.2))*(1-eIO(seg(t,T(9),T(11)+.2)));
  const a2=eOut(seg(t,T(20)-.05,T(20)+.25))*(1-eIO(seg(t,T(24)-.1,T(25)+.3)));
  const a3=eOut(seg(t,T(29)-.05,T(29)+.25))*(1-seg(t,T(31)-.1,T(31)+.1));
  const a4=sp(t,T(35)-.06,.5);
  const on=Math.max(a1,a2,a3,Math.min(1,a4));const white=a2>.01&&a2>=a1&&a3<.01&&a4<=0;
  arrM.color.set(white?'#ffffff':'#B07A14');arrM.emissive.set(white?'#ffffff':'#3A2A08');arrM.emissiveIntensity=white?1:1+1.2*pulse(t,T(8),.5)+1.2*pulse(t,T(35),.5);
  const lift=a2*.9+pulse(t,T(35)-.05,.5)*.35;
  const fx=(()=>{const z=seg(t,T(53)-.02,T(53)+.42),back=seg(t,T(54)+.05,T(54)+.6);if(z<=0)return 0;if(z<1)return eIn(z)*9;if(back<=0)return 9;return -9*(1-eOut6(back))+Math.sin(back*Math.PI)*.25;})();
  const bob=mean*.05*Math.sin(t*3);
  arr.visible=on>.01||a4>.01;arr.scale.setScalar(LS*lerp(1,1.5,mean)*(a4>0?Math.max(.6,Math.min(1.15,a4)):lerp(.92,1,on)));
  arr.position.set(lerp(AH[0],.1,mean)+fx,lerp(AH[1],-.15,mean)+bob,.1+lift+mean*1.55);arr.rotation.set(0,mean?.12*Math.sin(t*1.6):a2*.25*Math.sin(t*3),0);
  arr.material.opacity=1;if(a4<=0)arr.scale.multiplyScalar(1);arr.material.transparent=on<.98&&a4<=0;arr.material.opacity=a4>0?1:on;
  // chips
  const cf=sp(t,T(13)-.08,.5)*(1-seg(t,T(19)-.2,T(19)+.05));pop(chipF,cf);chipF.position.set(-1.2,2.06,.4);chipF.rotation.z=.02*Math.sin(t*3);
  const cn=sp(t,T(29)-.05,.5)*(1-seg(t,T(37)-.25,T(37)));pop(chipN,cn);chipN.position.set(0,2.2,.4);
  // «ما انتبهوا له»: question marks around a gap nobody looks at
  qs.forEach((q,i)=>{const p=sp(t,T(24)+i*.14,.5)*(1-seg(t,T(27)-.3,T(27)-.05));pop(q,p);q.position.set([-1.75,1.8,-.2][i],[.9,.55,-1.55][i]+.05*Math.sin(t*3+i),.7);q.rotation.y=(1-Math.min(1,p))*3+.25*Math.sin(t*2+i);});
  // «مو صدفة… فيه سبب»: the glass goes over the gap, the question stays open
  const bq=sp(t,T(42)-.08,.6)*(1-seg(t,T(45)-.2,T(45)+.05));pop(bigQ,bq);bigQ.position.set(1.55,1.5+.06*Math.sin(t*3),1.2);bigQ.rotation.y=(1-Math.min(1,bq))*4+.3*Math.sin(t*2.2);
  // «سهم لشركة توصيل»: a parcel under the arrow. «حركة سريعة»: both shoot off and come back
  const bx=sp(t,T(50)-.1,.6,6,9);pop(box,bx);box.position.set(.1+fx,-.35+bob,.35);box.rotation.set(.12,-.38+.06*Math.sin(t*1.4),0);
  if(bx>.01){arr.position.set(.1+fx-.04,-.3+bob,1.32);arr.rotation.set(.12*0,-.38+.06*Math.sin(t*1.4),0);arr.position.x+=-.28;arr.position.z=.35+.78;arr.scale.setScalar(LS*lerp(1.5,1.12,Math.min(1,bx)));}
  const zz=seg(t,T(53)-.05,T(54)+.5);streaks.forEach((s,i)=>{s.visible=zz>0&&zz<1;const p=(zz*2.2+i*.37)%1;s.position.set(3.4-p*7,-1.5+i*.44,.2+i*.1);s.scale.set(1.6+1.4*((i*7)%3),1,1);s.material.opacity=Math.sin(p*Math.PI)*.8*Math.sin(zz*Math.PI);});}
 {const p=seg(t,T(38)-.35,T(45)+.1);lensA.visible=p>0&&p<1;const q=path(t,[[T(38)-.35,4.4,.3],[T(39),AH[0]+.15,AH[1]-.62],[T(44)+.2,AH[0]+.1,AH[1]-.62],[T(45)+.1,-4.6,0]]);lensA.position.set(q[0],q[1]+.04*Math.sin(t*2),2.3);lensA.scale.setScalar(.95);}
 // ===== 3 clever vs tired
 if(t>SC.cmp[0]-.3&&t<SC.cmp[1]+.3){
  CM.position.set(0,-.6,0);CM.rotation.set(-.03,0,0);const X=1.38,s=.92;
  const a=eOut(seg(t,SC.cmp[0],SC.cmp[0]+.5)),up=pulse(t,T(59)-.1,.8),shk=t>T(61)?Math.sin((t-T(61))*44)*Math.exp(-(t-T(61))*7)*.07:0;
  const win=eIO(seg(t,T(64)-.15,T(65)+.2)),drop=eIn(seg(t,T(66)+.05,T(67)+.35));
  cGood.position.set(lerp(X+(1-a)*4.5,0,win),up*.12+win*.05,.1+up*.3+win*.5);cGood.rotation.set(0,-(1-a)*.9+.07*Math.sin(t*1.3),0);cGood.scale.setScalar(s*lerp(1,1.16,win));
  cBad.position.set(-X-(1-a)*4.5-win*.75+shk,-drop*7,-win*.8+drop);cBad.rotation.set(drop*.8,(1-a)*.9,shk*.6-drop*.6);cBad.scale.setScalar(s*lerp(1,.86,win));
  const dim=1-.6*win;cBad.f.material.color.setScalar(dim);cBad.b.material.color.set('#D9D4C9').multiplyScalar(dim);
  pop(lbG,sp(t,T(59)-.08,.5));lbG.position.set(lerp(X,0,win),-2.02-win*.22,.5);
  pop(lbB,sp(t,T(61)-.08,.5)*(1-seg(t,T(66),T(66)+.2)));lbB.position.set(-X-win*.75+shk,-2.02,.3);
  const c=sp(t,T(67)-.02,.6);pop(okC,c);okC.position.set(1.25,1.55,1.0);okC.rotation.y=(1-Math.min(1,c))*3;}
 // ===== CTA
 {const a=T(68);cta.position.set(0,-.5,0);cta.rotation.set(-.08,Math.sin(t*.6)*.08,0);
  const p=sp(t,a-.05,.6),up=eOut6(seg(t,T(79)-.2,T(79)+.3));barGlass.scale.setScalar(Math.max(.001,p*(1-up)));barTxt.scale.copy(barGlass.scale);barGlass.position.y=barTxt.position.y=lerp(1.5,2.6,up);
  const d=sp(t,T(70)-.05,.6);dm.visible=d>.01;dm.position.set(0,lerp(.1,1.45,up),.2);dm.scale.setScalar(Math.max(.001,d)*lerp(1.05,.8,up));
  const b=sp(t,T(79)+.05,.6),press=1-.12*Math.sin(seg(t,T(81)+.1,T(81)+.4)*Math.PI);btn.visible=b>.01;btn.scale.setScalar(Math.max(.001,b)*press*1.08);btn.position.set(0,-.1,.2);}
 drawBar(t);
 {const P=nunPose(t);buildNun(P.tipL,P.tipR,P.a,P.b);nun.visible=P.pop>.01;nun.scale.setScalar(.5*Math.max(.001,P.pop));nun.position.set(0,-2.35+Math.sin(t*1.6)*.04,.8);nun.rotation.set(.06,Math.sin(t*.9)*.18,0);
  eyes.forEach((e,i)=>{const s=i?1:-1;e.position.set(s*.33*A0*P.a+P.lx*.12*A0,-(.36*B0*P.b+P.ly*.12*B0)+P.cres*.04,.05);e.scale.set(1,Math.max(.08,P.eh*(1-.55*P.cres)),1);});nunDot.position.set(0,B0*P.b*.42+.05+P.dotY,0);nunLight.position.set(0,-.3,.6);}
}
function nunPose(t){const s=T(68)+.15;let tipL=14,tipR=14,a=1,b=1,ly=-.8,eh=1,cres=0,dotY=0;const pop=sp(t,s,.9,6,10);
 if(t>T(69)&&t<T(79)){eh=1.25;dotY=.12*Math.abs(Math.sin((t-T(69))*6))*Math.exp(-(t-T(69))*.6);tipL=tipR=24;}
 if(t>=T(79)){const k=seg(t,T(79),T(79)+.3);cres=k;ly=-.8*(1-k);tipL=tipR=lerp(24,42,k);a=1+.05*Math.sin(t*14)*k*Math.exp(-(t-T(79))*1.2);b=1-.05*Math.sin(t*14)*k*Math.exp(-(t-T(79))*1.2);dotY=Math.abs(Math.sin((t-T(79))*7))*.22*k*Math.exp(-(t-T(79))*.9);}
 let bl=1;for(const x of[T(68)+.9,T(74),T(78)]){const d=Math.abs(t-x);if(d<.09)bl=.1+.9*(d/.09)**1.5;}return{tipL,tipR,a,b,lx:0,ly,eh:eh*bl,cres,dotY,pop};}
function drawBar(t){const [c,g]=barTxtC;g.clearRect(0,0,900,170);g.direction='rtl';g.textAlign='right';const s='فراغ',n=Math.floor(s.length*seg(t,T(69)-.05,T(69)+.45)+.001);g.font='700 66px Plex';g.fillStyle=n?INK:'rgba(12,12,14,.6)';const tx=n?s.slice(0,n):'اكتب تعليق…';g.fillText(tx,860,108);
 if(Math.floor(t*2.4)%2==0){g.fillStyle=INK;g.fillRect(860-(n?g.measureText(tx).width:0)-12,58,5,60);}
 g.fillStyle=GOLD;g.beginPath();g.arc(70,85,42,0,7);g.fill();g.fillStyle=INK;g.beginPath();g.moveTo(50,85);g.lineTo(92,64);g.lineTo(80,85);g.lineTo(92,106);g.closePath();g.fill();barTxt.material.map.needsUpdate=true;}
function drawDM(){DM.clearRect(0,0,700,200);rr(DM,3,3,694,194,40);DM.fillStyle='#1d1d21';DM.fill();DM.strokeStyle='rgba(230,184,76,.7)';DM.lineWidth=3;DM.stroke();DM.fillStyle=GOLD;rr(DM,560,40,100,120,14);DM.fill();DM.fillStyle=INK;DM.font='700 34px Plex';DM.textAlign='center';DM.direction='ltr';DM.fillText('PDF',610,112);DM.direction='rtl';DM.textAlign='right';DM.fillStyle='#F2EEE6';DM.font='700 40px Plex';DM.fillText('8 لوقوات بالفراغ السلبي',530,92);DM.fillStyle='#BDB8AE';DM.font='600 30px Plex';DM.fillText('وصلك بالخاص',530,148);dm.children[0].material.map.needsUpdate=true;}
// ---------- backdrop: NORI's Gemini photos, dimmed, slow move, crossfading with the words
const BGS=[['g05',0],['g01',T(7)-.3],['g03',T(27)-.3],['g01',T(37)-.3],['g05',T(45)-.3],['g03',T(55)-.3],['g09',CT-.3]];
const bgI={};for(const n of['g01','g03','g05','g09']){const im=new Image();im.src='img/'+n+'.jpg';bgI[n]=im;}
function photo(n,t,a){const im=bgI[n],s=1.12+.04*Math.sin(t*.13),wd=W*s,h=wd*im.height/im.width;bg.globalAlpha=a;bg.drawImage(im,(W-wd)/2+22*Math.sin(t*.11),(H-h)/2+16*Math.cos(t*.09),wd,h);}
function drawBG(t){bg.globalCompositeOperation='source-over';bg.globalAlpha=1;bg.fillStyle=INK;bg.fillRect(0,0,W,H);let k=0;while(k<BGS.length-1&&t>=BGS[k+1][1])k++;const f=k?seg(t,BGS[k][1],BGS[k][1]+.7):1;
 if(f<1)photo(BGS[k-1][0],t,1);photo(BGS[k][0],t,f);bg.globalAlpha=.5;bg.fillStyle=INK;bg.fillRect(0,0,W,H);bg.globalAlpha=1;
 bg.globalCompositeOperation='lighter';for(const [x,y,r,a] of [[W*.5+180*Math.sin(t*.35),1080+60*Math.cos(t*.3),760,.12]]){const g=bg.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(230,184,76,${a})`);g.addColorStop(1,'rgba(230,184,76,0)');bg.fillStyle=g;bg.fillRect(0,0,W,H);}
 bg.globalCompositeOperation='source-over';bgTex.needsUpdate=true;}
function drawText(t){X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,W,H);
 for(const p of PH){if(t<p.a-.5||t>p.b+.3)continue;line(p.l1,400,t,94,p.b);if(p.l2)line(p.l2,538,t,94,p.b);}
 X.save();X.globalAlpha=.55;X.font='600 24px Plex';X.fillStyle='#fff';X.direction='ltr';X.textAlign='center';X.letterSpacing='8px';X.fillText('NORI DESIGN',W/2,272);X.restore();
 if(t>T(58)&&t<CT){X.save();X.globalAlpha=.7*seg(t,T(58),T(58)+.3)*(1-seg(t,CT-.3,CT));X.font='400 26px Plex';X.direction='rtl';X.textAlign='center';X.fillStyle='#CFCBC2';X.fillText('«ورقة» براند وهمي سويناه للتوضيح',W/2,1590);X.restore();}}
