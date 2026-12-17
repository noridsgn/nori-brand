// «تعديل رقم 9» (Fri 18 Dec 2026): one poster («ورقتين») goes through 9 revisions. Every key word does something to it.
const END=36.2,T=i=>WT[i][0];
const CT=T(70)-.12;
const SC={stack:[0,T(7)-.1],said:[T(7)-.1,T(15)-.1],ask:[T(15)-.1,T(24)-.1],two:[T(24)-.1,T(46)-.1],ten:[T(46)-.1,T(51)-.08],side:[T(51)-.08,T(60)-.12],guide:[T(60)-.12,CT],cta:[CT,END]};
const HITS=[T(3),T(6),T(18)+.36,T(32),T(41),T(50)+.12,T(54),T(59),T(71)];
const G=GOLD,w=(s,i,c)=>[s,T(i),c],RED='#CC2F25',GRN='#1C8A4A',CREAM='#F4F1EA';
// captions = exactly what he said. [text, start, colour]
const PH=[
 {a:0,b:T(4)-.1,l1:[['وصلك',-.4],w('التعديل',1)],l2:[w('رقم',2,G),w('9',3,G)]},
 {a:T(4),b:T(7)-.1,l1:[w('والعميل',4)],l2:[w('مو',5,G),w('غلطان.',6,G)]},
 {a:T(7),b:T(12)-.08,l1:[w('انت',7),w('قاعد',8),w('تعدّل',9)],l2:[w('اللي',10),w('قاله،',11)]},
 {a:T(12),b:T(15)-.1,l1:[w('مو',12),w('اللي',13)],l2:[w('قصده.',14,G)]},
 {a:T(15),b:T(19)-.1,l1:[w('بدال',15)],l2:[w('«شنو',16),w('تبي',17),w('أغيّر؟»',18)]},
 {a:T(19),b:T(24)-.1,l1:[w('اسأله:',19)],l2:[w('«شنو',20,G),w('اللي',21,G),w('مو',22,G),w('مريحك؟»',23,G)]},
 {a:T(24),b:T(29)-.1,l1:[w('سؤال',24),w('واحد…',25)],l2:[w('بس',26),w('جوابه',27),w('غير.',28,G)]},
 {a:T(29),b:T(33)-.1,l1:[w('الأول',29),w('يقول لك:',30)],l2:[w('«كبّر',31),w('اللوقو»',32)]},
 {a:T(33),b:T(39)-.1,l1:[w('الثاني',33),w('يقول لك:',34)],l2:[w('«أحس',35,G),w('البراند',36,G),w('مو',37,G),w('مبيّن»',38,G)]},
 {a:T(39),b:T(46)-.1,l1:[w('وهذي',39),w('لها',40),w('حلول',41)],l2:[w('أحلى',42,G),w('من',43),w('تكبير',44),w('اللوقو.',45)]},
 {a:T(46),b:T(51)-.1,l1:[w('وعشان',46),w('ما',47),w('يوصل لك',48)],l2:[w('رقم',49,'#FF6B5F'),w('10…',50,'#FF6B5F')]},
 {a:T(51),b:T(56)-.1,l1:[w('حط',51),w('القديم',52),w('واليديد',53)],l2:[w('ينب',54,G),w('بعض.',55,G)]},
 {a:T(56),b:T(60)-.12,l1:[w('يشوف',56),w('الفرق',57),w('بعينه،',58)],l2:[w('ويقرر.',59,G)]},
 {a:T(60),b:T(64)-.08,l1:[w('قالب',60),w('العرض',61)],l2:[w('ينب',62,G),w('بعض،',63,G)]},
 {a:T(64),b:CT,l1:[w('مع',64),w('الأسئلة',65,G),w('اللي',66),w('تقفل',67)],l2:[w('التعديلات،',68),w('جاهز.',69)]},
 {a:T(70),b:T(74)-.1,l1:[w('علّق',70),w('«تعديل»',71,G)],l2:[w('وتوصلك',72),w('بالخاص.',73)]},
 {a:T(74),b:END+1,l1:[w('وتابعني.',74,G)]},
];
// ---------- poster cards: printed board + live canvas face
const boardG=new RoundedBoxGeometry(3.02,4.02,.07,4,.03),boardM=()=>new THREE.MeshPhysicalMaterial({color:'#E9E4DA',roughness:.6});
function mkP(){const [c,g]=cv(900,1200);const t=tex(c);const r=new THREE.Group();const b=new THREE.Mesh(boardG,boardM());const f=new THREE.Mesh(new THREE.PlaneGeometry(3,4),new THREE.MeshBasicMaterial({map:t,toneMapped:false}));f.position.z=.037;r.add(b,f);return {r,g,t,f,b,k:''};}
function setP(P,o){const q={};for(const k in o)q[k]=typeof o[k]=='number'?+o[k].toFixed(3):o[k];const k=JSON.stringify(q);if(k==P.k)return;P.k=k;drawPoster(P.g,q);P.t.needsUpdate=true;}
const shade=(P,v)=>{P.f.material.color.setScalar(v);P.b.material.color.set('#E9E4DA').multiplyScalar(v);};
// ---------- solid slabs (bubbles, pills, tabs) with a printed face
function slabGeo(wd,h,r,d=.16){const x=wd/2-r,y=h/2-r,p=[];[[x,-y,-90],[x,y,0],[-x,y,90],[-x,-y,180]].forEach(([cx,cy,a0])=>{for(let i=0;i<=16;i++){const a=(a0+i*90/16)*Math.PI/180;p.push(new THREE.Vector2(cx+r*Math.cos(a),cy+r*Math.sin(a)));}});
 const g=new THREE.ExtrudeGeometry(new THREE.Shape(p),{depth:d,bevelEnabled:true,bevelSize:.025,bevelThickness:.025,bevelSegments:4});g.translate(0,0,-d/2);return g;}
function slab(wd,h,{r=.26,col=CREAM,ink=INK,txt='',who='',size=76,line=null,d=.16,al='center'}={}){const K=200,[c,g]=cv(Math.round(wd*K),Math.round(h*K));const o=new THREE.Group();
 const m=new THREE.Mesh(slabGeo(wd,h,r,d),new THREE.MeshPhysicalMaterial({color:col,roughness:.34,clearcoat:.7,clearcoatRoughness:.2}));const f=plane(tex(c),wd,h);f.position.z=d/2+.034;o.add(m,f);
 g.direction='rtl';g.fillStyle=ink;g.font=`700 ${size}px Plex`;const W2=c.width,H2=c.height;
 if(line){g.strokeStyle=line;g.lineWidth=5;g.beginPath();g.roundRect(5,5,W2-10,H2-10,r*K-5);g.stroke();}
 const yy=who?H2*.5+size*.62:H2*.5+size*.34;if(al=='center'){g.textAlign='center';g.fillText(txt,W2/2,yy);}else{g.textAlign='right';g.fillText(txt,W2-52,yy);}
 if(who){g.font='600 36px Plex';g.globalAlpha=.62;g.textAlign='right';g.fillText(who,W2-52,H2*.5-size*.42);g.globalAlpha=1;}
 o.m=m;o.f=f;return o;}
function coin(txt,r,col,ink=INK){const o=new THREE.Group();const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,.16,72),new THREE.MeshPhysicalMaterial({color:col,metalness:col==GOLD?.4:0,roughness:.3,clearcoat:col==GOLD?1:.4,envMapIntensity:col==GOLD?1:.35}));m.rotation.x=Math.PI/2;o.add(m);
 const [c,g]=cv(300,300);g.strokeStyle=g.fillStyle=ink;g.lineWidth=34;g.lineCap=g.lineJoin='round';
 if(txt=='✓'){g.beginPath();g.moveTo(88,158);g.lineTo(134,204);g.lineTo(216,104);g.stroke();}else if(txt=='✕'){g.beginPath();g.moveTo(102,102);g.lineTo(198,198);g.moveTo(198,102);g.lineTo(102,198);g.stroke();}
 else{g.font=`700 ${txt.length>1?150:196}px Plex`;g.textAlign='center';g.direction='ltr';const q=g.measureText(txt);g.fillText(txt,150,150+(q.actualBoundingBoxAscent-q.actualBoundingBoxDescent)/2);}
 const f=plane(tex(c),r*2,r*2);f.position.z=.09;o.add(f);return o;}
const pop=(o,s,k=1)=>{o.visible=s>.01;o.scale.setScalar(Math.max(.001,s)*k);};
// ---------- A: nine versions, each one a card in front of the last
const A=new THREE.Group();scene.add(A);
const VL=[0,.12,.05,.26,.16,.42,.3,.62,1],VT=[[1,1,1],[1,.97,.92],[.94,.98,1],[1,1,.96],[.96,.94,.92],[1,.96,.94],[.95,1,.98],[.98,.98,1],[1,1,1]];
const aP=VL.map((l,i)=>{const P=mkP();A.add(P.r);const tb=slab(.3,.34,{r:.07,col:i==8?GOLD:'#3A3A40',ink:i==8?INK:'#F2EEE6',txt:String(i+1),size:44,d:.04});tb.position.set(1.25-i*.262,2.1,-.02);P.r.add(tb);P.tb=tb;return P;});
const c9=coin('9',.56,GOLD);A.add(c9);
const bubA=slab(4.3,1.16,{txt:'تعديل بسيط بس',who:'العميل',al:'right'});A.add(bubA);const xA=coin('✕',.3,RED,'#fff'),vA=coin('✓',.3,GRN,'#fff');bubA.add(xA,vA);xA.position.set(-1.62,0,.2);vA.position.set(-1.62,0,.2);
// ---------- B: what he said / what he meant
const B=new THREE.Group();scene.add(B);const pB=mkP();B.add(pB.r);
const flip=new THREE.Group();B.add(flip);const bF=slab(4.3,1.16,{txt:'كبّر اللوقو',who:'العميل',al:'right'}),bK=slab(4.3,1.16,{col:'#1C1C20',ink:GOLD,txt:'شنو يقصد؟',line:GOLD,size:84});bK.rotation.x=Math.PI;bK.position.z=-.12;bF.position.z=.12;flip.add(bF,bK);
const curB=mkCursor();B.add(curB);
// ---------- C: the question changes
const C=new THREE.Group();scene.add(C);const pCc=mkP();C.add(pCc.r);
const q1=slab(4.5,1.3,{txt:'شنو تبي أغيّر؟',who:'انت',al:'right',size:84});C.add(q1);const strike=new THREE.Mesh(new THREE.BoxGeometry(1,.09,.08),new THREE.MeshPhysicalMaterial({color:RED,roughness:.3,clearcoat:1}));q1.add(strike);
const q2=slab(5.0,1.5,{col:GOLD,txt:'شنو اللي مو مريحك؟',who:'انت',al:'right',size:88});C.add(q2);
// ---------- D: one question, two answers, then the better fixes
const D=new THREE.Group();scene.add(D);const pR=mkP(),pL=mkP();D.add(pR.r,pL.r);
const hR=slab(2.4,.56,{r:.2,col:'#3A3A40',ink:'#F2EEE6',txt:'شنو تبي أغيّر؟',size:46,d:.1}),hL=slab(2.4,.56,{r:.2,col:GOLD,txt:'شنو اللي مو مريحك؟',size:45,d:.1});
const aR=slab(2.4,.72,{r:.2,txt:'كبّر اللوقو',size:56,d:.1}),aL=slab(2.4,.72,{r:.2,col:'#1C1C20',ink:GOLD,line:GOLD,txt:'البراند مو مبيّن',size:54,d:.1});D.add(hR,hL,aR,aL);
const pills=['لون البراند','مساحة حوله','نقشة من الشعار'].map((s,i)=>{const off=slab(1.6,.5,{r:.2,col:'#26262B',ink:'#8f8a80',txt:s,size:40,d:.08}),on=slab(1.6,.5,{r:.2,col:CREAM,ink:INK,txt:s,size:40,d:.08});D.add(off,on);return {off,on};});
// ---------- E: number 10 never lands
const E_=new THREE.Group();scene.add(E_);
const stE=new THREE.Group();E_.add(stE);aP.forEach((P,i)=>{const r=new THREE.Group();const b=new THREE.Mesh(boardG,boardM()),f=new THREE.Mesh(P.f.geometry,new THREE.MeshBasicMaterial({map:P.t,toneMapped:false}));f.position.z=.037;const tb=slab(.3,.34,{r:.07,col:i==8?GOLD:'#3A3A40',ink:i==8?INK:'#F2EEE6',txt:String(i+1),size:44,d:.04});tb.position.set(1.25-i*.262,2.1,-.02);r.add(b,f,tb);const d=8-i;r.position.set(0,d*.1,-d*.4);stE.add(r);});
const p10=mkP();E_.add(p10.r);const c10=coin('10',.6,RED,'#fff');p10.r.add(c10);c10.position.set(-1.0,1.45,.2);
const wall=new THREE.Group();E_.add(wall);
{const gm=clearGlass();gm.thickness=.5;gm.color.set('#fffaf0');gm.envMapIntensity=2.2;wall.add(new THREE.Mesh(new RoundedBoxGeometry(.14,3.9,1.9,4,.05),gm));const gd=new THREE.MeshPhysicalMaterial({color:GOLD,metalness:.5,roughness:.22,clearcoat:1});
 for(const y of[-1,1]){const m=new THREE.Mesh(new RoundedBoxGeometry(.18,.09,2.06,3,.03),gd);m.position.y=y*1.97;wall.add(m);}for(const z of[-1,1]){const m=new THREE.Mesh(new RoundedBoxGeometry(.18,4.02,.09,3,.03),gd);m.position.z=z*.98;wall.add(m);}
 const [c,g]=cv(400,800);const q=g.createLinearGradient(0,0,400,300);q.addColorStop(0,'rgba(255,255,255,.34)');q.addColorStop(1,'rgba(255,255,255,.04)');g.fillStyle=q;for(const[x,wd]of[[40,120],[200,44]]){g.beginPath();g.moveTo(x+150,0);g.lineTo(x+150+wd,0);g.lineTo(x+wd-110,800);g.lineTo(x-110,800);g.fill();}const f=plane(tex(c),1.9,3.9);f.rotation.y=-Math.PI/2;f.position.x=-.085;wall.add(f);}
// ---------- G: old and new, side by side
const G_=new THREE.Group();scene.add(G_);const gO=mkP(),gN=mkP();G_.add(gO.r,gN.r);
const lO=slab(1.5,.56,{r:.2,col:'#3A3A40',ink:'#F2EEE6',txt:'القديم',size:52,d:.1}),lN=slab(1.5,.56,{r:.2,col:GOLD,txt:'اليديد',size:52,d:.1});G_.add(lO,lN);
const seam=new THREE.Mesh(new THREE.PlaneGeometry(.035,3.9),new THREE.MeshBasicMaterial({color:'#FFE3A3',transparent:true,toneMapped:false}));G_.add(seam);
const okG=coin('✓',.42,GRN,'#fff');G_.add(okG);
const lensA=new THREE.Group();{const lg=new THREE.Mesh(new THREE.SphereGeometry(1,96,64),clearGlass());lg.material.thickness=1.25;lg.material.attenuationDistance=30;lg.scale.z=.42;lensA.add(lg,lensRim);}scene.add(lensA);
