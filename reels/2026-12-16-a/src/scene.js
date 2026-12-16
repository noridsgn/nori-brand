// «الذكاء الاصطناعي والبوستر العربي» (Wed 16 Dec 2026): ONE poster is the hero from the first frame to the last; every key word does something to it.
const END=38.6,T=i=>WT[i][0];
const CT=T(71)-.14,GT=T(68)-.14;
const HITS=[T(5),T(15),T(18),T(24)+.2,T(67)+.1,T(72)];
const UP=.42;const RED='#E5534B',GRN='#62D08C',TERRA='#8E2F16',CREAM='#F6E7CF';
const G=GOLD,w=(s,i,c)=>[s,T(i),c];
const PH=[ // exactly what he said
 {a:0,b:T(6)-.1,l1:[['الذكاء',-.4],['الاصطناعي',-.4]],l2:[w('صار',2),w('يكتب',3),w('العربي',4),w('صح.',5,GRN)]},
 {a:T(6),b:T(9)-.1,l1:[w('بس',6),w('شوف',7)],l2:[w('البوستر.',8,G)]},
 {a:T(9),b:T(14)-.1,l1:[w('نفس',9,G),w('الشكل',10,G)],l2:[w('اللي',11),w('عند',12),w('الكل.',13)]},
 {a:T(14),b:T(16)-.1,l1:[w('الكلام؟',14)],l2:[w('صح.',15,GRN)]},
 {a:T(16),b:T(19)-.12,l1:[w('وين',16),w('البراند؟',17)],l2:[w('مافي.',18,'#FF6B5F')]},
 {a:T(19),b:T(25)-.1,l1:[w('السر',19,G),w('إنك',20),w('ما',21)],l2:[w('تخليه',22),w('يكتب',23),w('العنوان.',24,G)]},
 {a:T(25),b:T(31)-.1,l1:[w('قول',25),w('له:',26)],l2:[w('صورة',27),w('بس،',28),w('بدون',29,G),w('نص.',30,G)]},
 {a:T(31),b:T(36)-.12,l1:[w('بس',31),w('جذي…',32)],l2:[w('العنوان',33,G),w('وين',34),w('بيروح؟',35)]},
 {a:T(36),b:T(41)-.1,l1:[w('اطلب',36),w('منه',37)],l2:[w('مكان',38,G),w('فاضي',39,G),w('فوق.',40,G)]},
 {a:T(41),b:T(46)-.12,l1:[w('ويطلع',41),w('لك',42),w('بوستر',43)],l2:[w('ينتظر',44),w('عنوانك.',45,G)]},
 {a:T(46),b:T(50)-.1,l1:[w('وهني',46),w('يبين',47)],l2:[w('الفرق',48,G),w('بينك.',49)]},
 {a:T(50),b:T(56)-.12,l1:[w('وبين',50),w('أي',51),w('واحد',52)],l2:[w('عنده',53),w('نفس',54,G),w('الأداة.',55,G)]},
 {a:T(56),b:T(62)-.12,l1:[w('انت',56),w('تكتب',57),w('العنوان',58)],l2:[w('بخط',59,G),w('البراند',60,G),w('وترتيبك.',61)]},
 {a:T(62),b:T(65)-.1,l1:[w('وهو',62),w('عطاك',63)],l2:[w('صورة.',64)]},
 {a:T(65),b:GT,l1:[w('وانت',65)],l2:[w('سويت',66),w('التصميم.',67,G)]},
 {a:T(68),b:CT,l1:[w('البرومبت',68,G)],l2:[w('كامل',69),w('جاهز.',70)]},
 {a:T(71),b:T(75)-.1,l1:[w('علّق',71),w('«بوستر»',72,G)],l2:[w('ويوصلك',73),w('بالخاص.',74)]},
 {a:T(75),b:END+1,l1:[w('وتابعني.',75,G)]},
];
// ---------- posters. unit box 3 × 4, photo drawn 1080×1440
const IM={};const loadI=(k,u)=>{const i=new Image();i.src=u;IM[k]=i;return i.decode();};
const PW=3,PHt=4,CX=1080,CY=1440;
const slabP=new RoundedBoxGeometry(PW+.05,PHt+.05,.09,5,.045);
const slabM=()=>new THREE.MeshPhysicalMaterial({color:'#2b2419',roughness:.3,metalness:.5,clearcoat:1});
const L2=(cw,ch,pw,ph,f)=>{const [c,g]=cv(cw,ch);f(g,c);const m=plane(tex(c),pw,ph);m.userData.c=c;m.userData.g=g;return m;};
function genTitle(g,a,b,k=1){g.textAlign='center';g.direction='rtl';const gr=g.createLinearGradient(0,150,0,330);gr.addColorStop(0,'#FFF3D2');gr.addColorStop(.5,'#E9C272');gr.addColorStop(1,'#B98836');g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=14;g.fillStyle=gr;g.font='700 168px Amiri';g.fillText(a,540,290);g.font='400 66px Amiri';g.fillStyle='#EAD9B5';g.fillText(b,540,404);g.shadowBlur=0;}
// wall: the same picture, the same centred gold title, another product
const WALL=[['perf','عطور فاخرة','لمسة من الأناقة'],['cup','قهوة مختصة','مذاق لا يقاوم'],['box','هدايا مميزة','لكل مناسبة'],['cup','قهوة الصباح','بداية يوم جميل'],null,['perf','عطور شرقية','عبق لا ينسى'],['box','علب فاخرة','تغليف أنيق'],['candle','شموع طبيعية','دفء المكان'],['cup','قهوة عربية','أصالة وكرم']];
const wallG=new THREE.Group();scene.add(wallG);const wP=[];
function mkWall(){WALL.forEach((o,i)=>{if(!o)return;const r=new THREE.Group();r.add(new THREE.Mesh(slabP,slabM()));const p=L2(540,720,PW,PHt,(g)=>{g.drawImage(IM[o[0]],0,0,540,720);g.scale(.5,.5);genTitle(g,o[1],o[2]);});p.position.z=.05;p.material.transparent=false;p.material.depthWrite=true;r.add(p);wallG.add(r);wP.push({r,i});});}
// hero
const P=new THREE.Group();scene.add(P);const pSlab=new THREE.Mesh(slabP,slabM());P.add(pSlab);
const [phC,phg]=cv(CX,CY);const photo=new THREE.Mesh(new THREE.PlaneGeometry(PW,PHt),new THREE.MeshBasicMaterial({map:tex(phC),toneMapped:false}));photo.position.z=.05;P.add(photo);let phKey='';
const OV=[0,0,0];const [gtC,gtg]=cv(1080,480);
function drawPhoto(a,b,k){const key=a+b+k.toFixed(3)+OV.map(v=>v.toFixed(2));if(key==phKey)return;phKey=key;phg.globalCompositeOperation='source-over';phg.drawImage(IM[a],0,0,CX,CY);
 if(k>0){ // the new picture forms tile by tile behind a gold scan edge
  const N=12,M=16,tw=CX/N,th=CY/M;const front=k*1.35;for(let j=0;j<M;j++)for(let i=0;i<N;i++){const h=((i*73+j*151)%97)/97;const d=(1-(j+.5)/M)+h*.22;const q=cl((front-d)/.13);if(q<=0)continue;phg.globalAlpha=q;const x=i*tw,y=j*th,bl=1-q;
   if(bl>.05){phg.drawImage(IM[b],x+tw*.4,y+th*.4,tw*.2,th*.2,x,y,tw+1,th+1);}else phg.drawImage(IM[b],x,y,tw,th,x,y,tw+.6,th+.6);
   if(q<.95){phg.globalAlpha=(1-Math.abs(q*2-1))*.5;phg.fillStyle=GOLD;phg.fillRect(x,y,tw,th);}}
  phg.globalAlpha=1;if(k>=1)phg.drawImage(IM[b],0,0,CX,CY);}
 if(OV[0]>0||OV[1]>0){for(const [v,x] of[[OV[0],540],[OV[1],0]]){phg.globalAlpha=v;phg.drawImage(gtC,x,0,540,480,x,0,540,480);}phg.globalAlpha=1;}
 if(OV[2]>.01){const q=OV[2],ww=560*q,hh=230*q;phg.save();phg.globalAlpha=cl(q);phg.translate(540,1216);phg.fillStyle='rgba(12,12,14,.78)';rr(phg,-ww/2,-hh/2,ww,hh,26);phg.fill();phg.setLineDash([28,20]);phg.lineWidth=9;phg.strokeStyle='#FF6B5F';phg.stroke();phg.setLineDash([]);phg.fillStyle='#FF6B5F';phg.font=`700 ${Math.round(100*q)}px Plex`;phg.textAlign='center';phg.direction='rtl';phg.fillText('البراند؟',0,32*q);phg.restore();}
 photo.material.map.needsUpdate=true;}
let gT;      // generic title layer (two halves so it can break)
let halves=[];
function mkGen(){genTitle(gtg,'شموع معطرة','أجواء دافئة لمنزلك');gT=new THREE.Group();P.add(gT);halves=[0,1].map(h=>{const m=L2(1080,480,PW,PW*480/1080,g=>{g.save();g.beginPath();if(h){g.moveTo(0,0);g.lineTo(590,0);g.lineTo(520,200);g.lineTo(575,300);g.lineTo(500,480);g.lineTo(0,480);}else{g.moveTo(1080,0);g.lineTo(590,0);g.lineTo(520,200);g.lineTo(575,300);g.lineTo(500,480);g.lineTo(1080,480);}g.clip();genTitle(g,'شموع معطرة','أجواء دافئة لمنزلك');g.restore();});gT.add(m);return m;});}
const strike=new THREE.Mesh(new THREE.BoxGeometry(1,.07,.07),new THREE.MeshPhysicalMaterial({color:'#C4180F',emissive:'#C4180F',emissiveIntensity:.35,roughness:.6,envMapIntensity:.3,transparent:true}));P.add(strike);
// empty slot (dashed) used twice: the missing brand mark, and the space for the headline
const dash=(pw,ph,col,txt,fs,fill)=>{const k=300;const m=L2(Math.round(pw*k),Math.round(ph*k),pw,ph,(g,c)=>{g.clearRect(0,0,c.width,c.height);rr(g,8,8,c.width-16,c.height-16,26);g.fillStyle=fill;g.fill();g.setLineDash([26,18]);g.lineWidth=8;g.strokeStyle=col;g.stroke();g.setLineDash([]);if(txt){g.font=`700 ${fs}px Plex`;g.fillStyle=col;g.textAlign='center';g.direction='rtl';g.textBaseline='middle';g.fillText(txt,c.width/2,c.height/2+4);}});return m;};
let space,caret;
// tick / cross medals
const tick=new THREE.Group(),cross=new THREE.Group();{const d=c=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.4,.4,.12,56),new THREE.MeshPhysicalMaterial({color:c,roughness:.5,clearcoat:.4,envMapIntensity:.35,transparent:true}));m.rotation.x=Math.PI/2;return m;};
 const s=new THREE.Shape();[[-.2,0],[-.13,.075],[-.045,-.02],[.145,.18],[.22,.105],[-.045,-.165]].forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));const wm=new THREE.MeshStandardMaterial({color:'#fff',roughness:.6,emissive:'#fff',emissiveIntensity:.25});const k=new THREE.Mesh(new THREE.ExtrudeGeometry(s,{depth:.05,bevelEnabled:false}),wm);k.position.z=.06;tick.add(d('#0E7A3C'),k);
 const bb=[-1,1].map(q=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.42,.095,.05),wm);m.rotation.z=q*Math.PI/4;m.position.z=.085;return m;});cross.add(d('#B3160F'),...bb);}
scene.add(tick,cross);
const lensA=new THREE.Group();lensA.add(lens,lensRim);scene.add(lensA);lens.material.thickness=.35;lens.material.attenuationDistance=40;lens.material.ior=1.35;
// prompt bar
const bar=new THREE.Group();scene.add(bar);bar.add(new THREE.Mesh(new RoundedBoxGeometry(5.1,1.0,.24,6,.42),new THREE.MeshPhysicalMaterial({color:'#F2EEE6',roughness:.25,clearcoat:1,transparent:true})));
const [pbC,pbg]=cv(1020,200);const pbT=plane(tex(pbC),5.1,1.0);pbT.position.z=.14;bar.add(pbT);let pbK='';
function drawPB(txt,hl,on,send){const k=txt+on+send;if(k==pbK)return;pbK=k;const g=pbg;g.clearRect(0,0,1020,200);g.direction='ltr';g.textAlign='left';g.textBaseline='alphabetic';g.font='700 58px Plex';const x0=54;const i=txt.indexOf(hl);
 if(i>=0){const a=g.measureText(txt.slice(0,i)).width,b=g.measureText(hl).width;g.fillStyle=GOLD;rr(g,x0+a-9,56,b+18,88,16);g.fill();}
 g.fillStyle=txt?INK:'rgba(12,12,14,.5)';g.fillText(txt||'Prompt…',x0,120);if(on){g.fillStyle=INK;g.fillRect(x0+(txt?g.measureText(txt).width+8:-8),66,5,68);}
 g.fillStyle=send?GOLD:INK;g.beginPath();g.arc(938,100,50,0,7);g.fill();g.strokeStyle=send?INK:'#F2EEE6';g.lineWidth=9;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(938,124);g.lineTo(938,78);g.moveTo(918,97);g.lineTo(938,77);g.lineTo(958,97);g.stroke();pbT.material.map.needsUpdate=true;}
// the headline looking for a home
const plq=new THREE.Group();scene.add(plq);const plB=new THREE.Mesh(new RoundedBoxGeometry(2.3,.8,.2,6,.16),new THREE.MeshPhysicalMaterial({color:'#D39A22',roughness:.28,envMapIntensity:.6,metalness:.35,clearcoat:1,transparent:true}));plq.add(plB);
let plT;
// brand layer
let bLogo,bT1,bT2,bSub,bPlain;const guides=new THREE.Group();P.add(guides);const gdM=new THREE.MeshBasicMaterial({color:'#FFD77A',transparent:true,toneMapped:false});
const gV=new THREE.Mesh(new THREE.PlaneGeometry(.014,PHt),gdM),gH=[0,1,2].map(()=>new THREE.Mesh(new THREE.PlaneGeometry(PW,.010),gdM));guides.add(gV,...gH);
const RX=PW/2-.27; // the right margin everything aligns to
const rt=(txt,font,fs,col,pw,ph)=>{const k=420;const m=L2(Math.round(pw*k),Math.round(ph*k),pw,ph,(g,c)=>{g.direction='rtl';g.textAlign='right';g.textBaseline='alphabetic';g.fillStyle=col;g.font=font.replace('#',Math.round(fs*k));const b=g.measureText(txt).actualBoundingBoxRight;g.fillText(txt,c.width-2-b,c.height*.68);m_w=g.measureText(txt).width/k;});m.userData.w=m_w;m.geometry.translate(-pw/2,0,0);return m;};let m_w=0;
function drawFlame(g,x,y,s,c){g.fillStyle=c;g.beginPath();g.moveTo(x,y-s);g.bezierCurveTo(x+s*.75,y-s*.1,x+s*.55,y+s*.62,x,y+s*.62);g.bezierCurveTo(x-s*.55,y+s*.62,x-s*.75,y-s*.1,x,y-s);g.fill();}
function mkBrand(){bLogo=rt('شمعة','700 #px Brand',.27,CREAM,1.2,.5);P.add(bLogo);
 bT1=rt('خلّ البيت','700 #px Brand',.57,CREAM,2.9,1.1);bT2=rt('يهدا','700 #px Brand',.57,CREAM,2.9,1.1);bSub=rt('شموع بعطر العود','500 #px Brand',.205,'#F3D3B0',2.6,.4);P.add(bT1,bT2,bSub);
 bPlain=L2(1260,360,PW,PW*360/1260,g=>{g.direction='rtl';g.textAlign='center';g.fillStyle='#fff';g.font='400 150px Amiri';g.fillText('خلّ البيت يهدا',630,215);});P.add(bPlain);}
// the other person's poster (the same tool, left as it came out)
const Q=new THREE.Group();scene.add(Q);Q.add(new THREE.Mesh(slabP,slabM()));let Qp;
let tagY,tagN;const tag=(txt,bg,fg,wd)=>{const r=new THREE.Group();const b=new THREE.Mesh(new RoundedBoxGeometry(wd,.56,.12,5,.24),new THREE.MeshPhysicalMaterial({color:bg,roughness:.3,clearcoat:1,transparent:true}));const t=L2(Math.round(wd*260),146,wd,.56,(g,c)=>{g.font='700 74px Plex';g.direction='rtl';g.textAlign='center';g.fillStyle=fg;g.fillText(txt,c.width/2,98);});t.position.z=.075;r.add(b,t);scene.add(r);return r;};
/*CURSOR*/
/*BADGE*/
scene.add(badge);
/*PAGES*/
const ROOTS=[[F,GT,CT],[cta,CT,END],[nun,CT,END]].map(([r,a,b])=>({r,a,b}));
/*ROOTFN*/
/*CLICK*/
// keyframed hero pose: [time, x, y, z, scale, rotY, rotX]; eased between keys
const KP=()=>[
 [-.9,0,-1.5,-3,.95,.75,-.1],[.45,0,-1.06,0,1.2,.10,-.04],[T(6)-.1,0,-1.06,0,1.2,-.13,-.04],[T(8)+.1,0,-1.04,1.3,1.22,.16,-.06],[T(9)-.06,0,-1.04,1.3,1.22,.1,-.06],
 [T(10)+.25,0,-1.1,0,.40,0,0],[T(14)-.2,0,-1.1,0,.40,0,0],[T(14)+.3,0,-1.06,0,1.2,-.14,-.04],[T(19)-.1,0,-1.06,0,1.2,.16,-.04],
 [T(19)+.5,0,-1.06,0,1.16,-.34,-.06],[T(24)+.1,0,-1.06,0,1.16,-.2,-.06],[T(25)-.05,0,-.86,0,1.0,-.04,-.03],[T(31),0,-.86,0,1.0,.1,-.03],[T(33)-.1,0,-1.06,0,1.2,.08,-.03],[T(36)-.15,0,-1.06,0,1.2,-.08,-.03],
 [T(36)+.35,0,-.86,0,1.0,-.02,-.03],[T(41)-.05,0,-.86,0,1.0,.08,-.03],[T(41)+.5,0,-1.06,0,1.2,.12,-.04],[T(46)-.1,0,-1.06,.5,1.2,-.08,-.04],
 [T(46)+.5,1.36,-1.16,0,.82,-.16,-.02],[T(56)-.16,1.36,-1.16,0,.82,-.10,-.02],[T(56)+.4,0,-1.06,0,1.2,.07,-.03],[T(62)-.1,0,-1.06,0,1.2,-.05,-.03],
 [T(62)+.5,.05,-1.06,-.3,1.02,-.66,-.1],[T(66)-.1,.05,-1.06,-.3,1.02,-.5,-.1],[T(67)+.1,0,-1.06,0,1.2,.06,-.03],[GT+.5,0,-1.02,0,1.2,.12,-.03]];
let KPv;const pose=t=>{KPv=KPv||KP();let i=0;while(i<KPv.length-2&&t>=KPv[i+1][0])i++;const a=KPv[i],b=KPv[i+1],k=eIO(seg(t,a[0],b[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],k));};
const vis=(o,a)=>{o.visible=a>.004;if(o.material)o.material.opacity=a;};
const popIn=(o,t,a,b,s=1)=>{const p=sp(t,a,.6)*(1-eIn(seg(t,b-.25,b)));o.visible=p>.01;o.scale.setScalar(Math.max(.001,p)*s);return p;};
const typed=(s,t,a,b)=>s.slice(0,Math.round(s.length*seg(t,a,b)));
function setScene(t){
 cam.position.set(Math.sin(t*.6)*.12,Math.cos(t*.5)*.08,20);let sh=0;for(const a of HITS)sh+=t>a?Math.exp(-(t-a)*9)*.045:0;cam.position.x+=Math.sin(t*90)*sh;cam.position.y+=Math.cos(t*77)*sh;
 bgPlane.position.set(cam.position.x,cam.position.y*.92,-6);
 const po=pose(t);const out=eIO(seg(t,GT-.12,GT+.4));P.visible=out<.99;P.position.set(po[0]-out*8,po[1]+UP,po[2]-out*2);P.scale.setScalar(po[3]);P.rotation.set(po[5]+.015*Math.sin(t*1.1),po[4]+.03*Math.sin(t*.9)-out*.9,0);
 // picture: dark look → (same, no text) → terracotta with room on top
 {const on=t<T(22)-.1;OV[0]=on?eOut(seg(t,-.8,.5)):0;OV[1]=on?eOut(seg(t,T(3)-.1,T(4)+.25)):0;const p=sp(t,T(18)-.06,.5)*(1-seg(t,T(19)-.1,T(19)+.15));OV[2]=p;}
 drawPhoto('candle','brand',seg(t,T(38)+.1,T(40)+.15));
 // generic title: written on, confirmed, then pulled off and broken
 {const ex=eOut(seg(t,T(22)-.1,T(23)+.2)),br=eIn(seg(t,T(24)+.25,T(24)+.8));gT.visible=t>=T(22)-.1&&br<.99;gT.position.set(0,PHt/2-PW*240/1080,.09+ex*.95);
  halves.forEach((m,i)=>{const q=i?-1:1;m.position.set(q*br*.9,-br*3.2,0);m.rotation.z=-q*br*.7;m.material.opacity=1-br;});
  const s=eOut6(seg(t,T(24)-.06,T(24)+.16));strike.visible=s>.01&&br<.9;strike.scale.set(2.5*Math.max(.001,s),1,1);strike.position.set(1.25-1.25*s,PHt/2-.74-br*2.6,1.14);strike.rotation.z=.07;strike.material.opacity=1-br;}
 // medals
 {const p1=popIn(tick,t,T(5)-.06,T(8)+.2,1),p2=sp(t,T(15)-.06,.6)*(1-eIn(seg(t,T(16)-.1,T(16)+.15)));if(t>T(14)){tick.visible=p2>.01;tick.scale.setScalar(Math.max(.001,p2));}
  tick.position.set(P.position.x+1.5*P.scale.x,P.position.y+1.62*P.scale.x,P.position.z+.9);tick.rotation.set(0,(1-Math.min(1,t>T(14)?p2:p1))*3,0);
  popIn(cross,t,T(18)-.05,T(19)+.1);cross.position.set(1.62,-3.1+UP,1.1);cross.rotation.y=(1-Math.min(1,sp(t,T(18)-.05,.6)))*3;}
 // wall of twins
 wallG.visible=t>T(9)-.15&&t<T(14)+.6;if(wallG.visible)wP.forEach(({r,i},n)=>{const c=i%3-1,l=1-Math.floor(i/3);const p=eOut(seg(t,T(9)+.1+n*.07,T(9)+.75+n*.07)),o=eIn(seg(t,T(14)-.3,T(14)+.2));
   r.visible=p>.01&&o<.99;const e=p*(1-o);r.position.set(c*1.42*e,-1.1+UP+l*1.7*e,-.6*(1-e));r.scale.setScalar(.40);r.rotation.set((1-e)*.5*l,(1-e)*-1.0*c+.05*Math.sin(t*1.3+i),0);});
 // «وين البراند؟»: the lens searches the poster, finds an empty spot
 {const a=T(16)-.15,b=T(19);lensA.visible=t>a&&t<b+.2;const K=[[a,-4,.6],[T(16)+.22,-1.15,.75],[T(17)+.15,1.05,.55],[T(17)+.5,-.95,-2.6],[T(18)-.04,0,-2.72],[T(19)-.15,0,-2.72],[T(19)+.15,4.2,-3.4]];const c=path(t,K);lensA.position.set(c[0],c[1]+UP,2.2);lensA.scale.setScalar(.78);}
 // prompt bar
 {const one=t<T(34);const a=one?T(25)-.1:T(36)-.1,b=one?T(31)+.15:T(41)+.1;const p=sp(t,a,.6,7,9)*(1-eIn(seg(t,b-.3,b)));bar.visible=p>.01;bar.scale.setScalar(Math.max(.001,p));bar.position.set(0,-3.0-(1-Math.min(1,p))*1.2,1.0);bar.rotation.set(-.1,.05*Math.sin(t*1.2),0);
  if(one)drawPB(typed('image only, no text',t,T(27)-.1,T(30)+.05),'no text',Math.floor(t*2.6)%2==0,t>T(30)+.15);else drawPB(typed('empty space on top',t,T(36)+.05,T(38)+.05),'empty space',Math.floor(t*2.6)%2==0,t>T(38)+.08);}
 // the headline tries every wrong place
 {const p=sp(t,T(33)-.08,.5)*(1-eIn(seg(t,T(36)-.12,T(36)+.12)));plq.visible=p>.01;plq.scale.setScalar(Math.max(.001,p));const c=path(t,[[T(33)-.1,2.4,-.2],[T(33)+.4,.1,-1.0],[T(34)+.05,.1,-1.0],[T(34)+.4,-.35,-2.75],[T(35)-.02,-.35,-2.75],[T(35)+.35,.35,-.4],[T(36),.35,-.4]]);plq.position.set(c[0],c[1]+UP,1.35);plq.rotation.set(0,.1*Math.sin(t*3),-.07*Math.sin(t*7));}
 // the empty space + a waiting caret
 {const a=T(39)-.02,p=eOut(seg(t,a,a+.4))*(1-seg(t,T(58)-.25,T(58)));space.visible=p>.01&&t<T(62);space.material.opacity=p;space.scale.setScalar(lerp(1.15,1,eOut(seg(t,a,a+.4))));space.position.set(0,1.12,.1+.12*Math.sin(seg(t,T(45)-.1,T(45)+.5)*Math.PI));
  caret.visible=p>.3&&t>T(41)+.3&&Math.floor((t-T(41))*2.5)%2==0;caret.position.set(0,1.12,.14);}
 // you / anyone else with the same tool
 {const p=eOut(seg(t,T(50)-.12,T(50)+.5))*(1-eIn(seg(t,T(56)-.25,T(56)+.12)));Q.visible=p>.01;Q.position.set(-1.36-(1-p)*4.5,-1.16+UP,0);Q.scale.setScalar(.82);Q.rotation.set(-.02,.14+(1-p)*.9+.03*Math.sin(t),0);
  popIn(tagY,t,T(49)-.1,T(56)+.05);tagY.position.set(1.36,-3.28+UP,.5);popIn(tagN,t,T(52)-.1,T(56)+.05);tagN.position.set(-1.36,-3.28+UP,.5);}
 // your turn: type it plain, switch to the brand font, then lock it to one margin
 {const a=T(58)-.12,f=T(60)-.04,al=T(61)+.02;const out=0;
  const tp=seg(t,a,a+.3),sw=eOut6(seg(t,f,f+.22));bPlain.visible=tp>0&&sw<.98;bPlain.material.opacity=tp*(1-sw);bPlain.position.set(0,1.12,.12);bPlain.scale.setScalar(1+.1*sw);
  const k=eIO(seg(t,al,al+.5));const ex=eIO(seg(t,T(62)-.05,T(63)+.1))*(1-eIn(seg(t,T(66),T(67)+.1)));
  const put=(m,y,s0,at,z)=>{const s=sp(t,at,.5);m.visible=s>.01;m.scale.setScalar(Math.max(.001,s));m.material.opacity=cl(s);const cx=m.userData.w/2;m.position.set(lerp(cx,RX,k),y,.1+ex*z);};
  put(bT1,1.10,1,f,1.15);put(bT2,.48,1,f+.06,1.15);put(bSub,.06,1,al+.15,.75);put(bLogo,1.67,1,al+.02,1.55);
  const gk=eOut(seg(t,al,al+.3))*(1-seg(t,T(62)-.15,T(62)+.1));guides.visible=gk>.01;gdM.opacity=gk*.95;gV.position.set(RX+.012,0,.2);gV.scale.y=gk;gH.forEach((h,i)=>{h.position.set(0,[1.575,.895,.275][i],.2);h.scale.x=gk;});}
 {const b=sp(t,T(67)+.06,.6)*(1-eIn(seg(t,GT-.15,GT+.15)));badge.visible=b>.01;badge.scale.setScalar(Math.max(.001,b)*.85);badge.position.set(-1.62-eIO(seg(t,GT-.12,GT+.4))*8,-3.1+UP,1);badge.rotation.set(0,(1-Math.min(1,b))*3+.2*Math.sin(t*2),0);}
 // guide pages
 if(t>GT-.3&&t<CT+.3&&pages.length){F.position.set(0,-1.0,0);F.rotation.set(-.05,.12*Math.sin(t*.9),0);const f=eOut(seg(t,T(68)+.15,T(69))),k=eIO(seg(t,T(69),T(69)+.45));
  const slot=[[0,0,.5,0],[-.8,-.1,0,.13],[.8,-.1,-.1,-.13],[-1.2,-.3,-.6,.24],[1.2,-.3,-.7,-.24]];
  pages.forEach((r,i)=>{let [x,y,z,q]=slot[i].map((v,j)=>j==2?v:v*f);if(i==1){x=lerp(x,0,k);y=lerp(y,0,k);z=lerp(z,1.2,k)+Math.sin(k*Math.PI)*.6;q=lerp(q,0,k);}if(i==0){x=lerp(x,-.5,k);z=lerp(z,.3,k);q=lerp(q,.09,k);}
   const p=sp(t,GT+.02+i*.04,.7);r.position.set(x,y,z);r.rotation.z=q;r.scale.setScalar(Math.max(.001,p)*(i==1?lerp(.9,1.02,k):.95));});}
 // CTA
 {const a=T(71);cta.position.set(0,-.5,0);cta.rotation.set(-.08,Math.sin(t*.6)*.08,0);const A=T(75);
  const p=sp(t,a-.05,.6),up=eOut6(seg(t,A-.2,A+.3));barGlass.scale.setScalar(Math.max(.001,p*(1-up)));barTxt.scale.copy(barGlass.scale);barGlass.position.y=barTxt.position.y=lerp(1.5,2.6,up);
  const d=sp(t,T(73)-.05,.6);dm.visible=d>.01;dm.position.set(0,lerp(.1,1.45,up),.2);dm.scale.setScalar(Math.max(.001,d)*lerp(1.05,.8,up));
  const b=sp(t,A-.05,.6),press=1-.12*Math.sin(seg(t,A+.75,A+1.05)*Math.PI);btn.visible=b>.01;btn.scale.setScalar(Math.max(.001,b)*press*1.08);btn.position.set(0,-.1,.2);}
 drawBar(t);
 {const N=nunPose(t);buildNun(N.tipL,N.tipR,N.a,N.b);nun.visible=N.pop>.01;nun.scale.setScalar(.5*Math.max(.001,N.pop));nun.position.set(0,-2.35+Math.sin(t*1.6)*.04,.8);nun.rotation.set(.06,Math.sin(t*.9)*.18,0);
  eyes.forEach((e,i)=>{const s=i?1:-1;e.position.set(s*.33*A0*N.a,-(.36*B0*N.b+N.ly*.12*B0)+N.cres*.04,.05);e.scale.set(1,Math.max(.08,N.eh*(1-.55*N.cres)),1);});nunDot.position.set(0,B0*N.b*.42+.05+N.dotY,0);nunLight.position.set(0,-.3,.6);}
}
function nunPose(t){const s=T(71)+.15;let tipL=14,tipR=14,a=1,b=1,ly=-.8,eh=1,cres=0,dotY=0;const pop=sp(t,s,.9,6,10);const A=T(75);
 if(t>T(72)&&t<A){eh=1.25;dotY=.12*Math.abs(Math.sin((t-T(72))*6));tipL=tipR=24;}
 if(t>=A){const k=seg(t,A,A+.3);cres=k;ly=-.8*(1-k);tipL=tipR=lerp(24,42,k);a=1+.05*Math.sin(t*14)*k;b=1-.05*Math.sin(t*14)*k;dotY=Math.abs(Math.sin((t-A)*7))*.22*k;}
 let bl=1;for(const x of[T(71)+.9,T(74)]){const d=Math.abs(t-x);if(d<.09)bl=.1+.9*(d/.09)**1.5;}return{tipL,tipR,a,b,ly,eh:eh*bl,cres,dotY,pop};}
function drawBar(t){const [c,g]=barTxtC;g.clearRect(0,0,900,170);g.direction='rtl';g.textAlign='right';const s='بوستر',n=Math.floor(s.length*seg(t,T(72)-.05,T(72)+.4)+.001);g.font='700 66px Plex';g.fillStyle=n?INK:'rgba(12,12,14,.6)';const tx=n?s.slice(0,n):'اكتب تعليق…';g.fillText(tx,860,108);
 if(Math.floor(t*2.4)%2==0){g.fillStyle=INK;g.fillRect(860-(n?g.measureText(tx).width:0)-12,58,5,60);}
 g.fillStyle=GOLD;g.beginPath();g.arc(70,85,42,0,7);g.fill();g.fillStyle=INK;g.beginPath();g.moveTo(50,85);g.lineTo(92,64);g.lineTo(80,85);g.lineTo(92,106);g.closePath();g.fill();barTxt.material.map.needsUpdate=true;}
function drawDM(){DM.clearRect(0,0,700,200);rr(DM,3,3,694,194,40);DM.fillStyle='#1d1d21';DM.fill();DM.strokeStyle='rgba(230,184,76,.7)';DM.lineWidth=3;DM.stroke();DM.fillStyle=GOLD;rr(DM,560,40,100,120,14);DM.fill();DM.fillStyle=INK;DM.font='700 34px Plex';DM.textAlign='center';DM.direction='ltr';DM.fillText('PDF',610,112);DM.direction='rtl';DM.textAlign='right';DM.fillStyle='#F2EEE6';DM.font='700 42px Plex';DM.fillText('برومبت البوستر كامل',530,92);DM.fillStyle='#BDB8AE';DM.font='600 30px Plex';DM.fillText('وصلك بالخاص',530,148);dm.children[0].material.map.needsUpdate=true;}
const grainImg=new Image();grainImg.src='bg-grain-gold.jpg';
function drawBG(t){bg.globalCompositeOperation='source-over';bg.fillStyle=INK;bg.fillRect(0,0,W,H);bg.globalAlpha=.3;const s=1.12,dx=-60+30*Math.sin(t*.12),dy=-110+40*Math.cos(t*.1);bg.drawImage(grainImg,dx,dy,W*s,H*s);bg.globalAlpha=1;
 const k=seg(t,T(38)+.2,T(40)+.3)*(1-seg(t,GT-.2,GT+.3));const tone=[lerp(230,226,k),lerp(184,96,k),lerp(76,54,k)].map(Math.round).join();
 bg.globalCompositeOperation='lighter';for(const [x,y,r,a] of [[W*.5+180*Math.sin(t*.35),1080+60*Math.cos(t*.3),780,.2+.08*k],[W*.12,420+50*Math.sin(t*.4),520,.07]]){const g=bg.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${tone},${a})`);g.addColorStop(1,`rgba(${tone},0)`);bg.fillStyle=g;bg.fillRect(0,0,W,H);}
 bg.globalCompositeOperation='source-over';bgTex.needsUpdate=true;}
function drawText(t){X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,W,H);
 for(const p of PH){if(t<p.a-.1||t>p.b+.3)continue;line(p.l1,384,t,94,p.b);if(p.l2)line(p.l2,522,t,94,p.b);}
 X.save();X.globalAlpha=.55;X.font='600 24px Plex';X.fillStyle='#fff';X.direction='ltr';X.textAlign='center';X.letterSpacing='8px';X.fillText('NORI DESIGN',W/2,262);X.restore();
 const a=seg(t,T(6),T(6)+.3)*(1-seg(t,GT-.2,GT));if(a>0&&!(t>T(25)-.2&&t<T(31)+.2)&&!(t>T(36)-.2&&t<T(41)+.2)){X.save();X.globalAlpha=.75*a;X.font='400 26px Plex';X.direction='rtl';X.textAlign='center';X.fillStyle='#CFCBC2';X.fillText('«شمعة» براند وهمي، والبوسترات سويناها للتوضيح',W/2,1598);X.restore();}}
function renderOnce(t){drawBG(t);resetRoots();setScene(t);applyRoots(t);R.render(scene,cam);}
/*GRAIN*/
const CUTS=[T(6),T(9)+.3,T(14),T(16),T(19),T(25),T(33),T(36),T(41),T(46),T(50),T(56),T(62),T(67),T(68),T(71)];
function isFast(t){for(const a of CUTS)if(t>a-.4&&t<a+.5)return true;for(const h of HITS)if(t>h-.05&&t<h+.35)return true;return false;}
window.renderFrame=function(t,sub=1,dt=1/30){
  O.globalAlpha=1;O.globalCompositeOperation='source-over';
  const n=isFast(t)?sub:1;
  for(let i=0;i<n;i++){const ts=t-dt*.5*(i/Math.max(1,n-1));renderOnce(n>1?ts:t);O.globalAlpha=1/(i+1);O.drawImage(gc,0,0);}
  O.globalAlpha=1;
  const sg=O.createLinearGradient(0,200,0,760);sg.addColorStop(0,'rgba(12,12,14,.6)');sg.addColorStop(.7,'rgba(12,12,14,.3)');sg.addColorStop(1,'rgba(12,12,14,0)');O.fillStyle=sg;O.fillRect(0,0,W,760);
  drawText(t);O.drawImage(tc,0,0);
  const vg=O.createRadialGradient(W/2,H*.5,H*.3,W/2,H*.5,H*.78);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,0.5)');O.fillStyle=vg;O.fillRect(0,0,W,H);
  for(const a of HITS){const fl=t>a?Math.exp(-(t-a)*12):0;if(fl>.01){O.fillStyle=`rgba(255,236,190,${fl*.07})`;O.fillRect(0,0,W,H);}}
  grain(t);O.globalAlpha=.07;O.globalCompositeOperation='overlay';for(let y=0;y<H;y+=512)for(let x=0;x<W;x+=512)O.drawImage(nz,x,y);
  O.globalAlpha=1;O.globalCompositeOperation='source-over';
  const fi=seg(t,END-.4,END);if(fi>0){O.fillStyle=`rgba(0,0,0,${cl(fi)})`;O.fillRect(0,0,W,H);}
  return true;};
window.renderCover=function(k){const t=T(72);drawBG(0);if(k=='nun'){bg.fillStyle='#000';bg.fillRect(0,0,W,H);bgTex.needsUpdate=true;}resetRoots();setScene(t);scene.children.forEach(c=>{if(c.isGroup)c.visible=false;});cam.position.set(0,0,20);bgPlane.position.set(0,0,-6);
 const Qn=ROOTS[2];Qn.h.visible=true;Qn.h.position.y=0;Qn.h.scale.setScalar(1);buildNun(30,12,1.0,1.0);nun.visible=true;nun.scale.setScalar(.5);nun.position.set(0,0,1);nun.rotation.set(.1,.24,.08);
 eyes.forEach((e,i)=>{const z=i?1:-1;e.position.set(z*.33*A0-.05*A0,-.16*B0,.05);e.scale.set(1.1,1.3,1);});nunDot.position.set(-.08,B0*.42+.16,0);
 R.render(scene,cam);return gc.toDataURL('image/png');};
window.ready=(async()=>{await Promise.all([...['candle','brand','cup','perf','box'].map(k=>loadI(k,`img/${k}.jpg`)),grainImg.decode()]);await loadPages();
 mkWall();mkGen();mkBrand();space=dash(2.46,1.3,'#FFE3A3','',90,'rgba(255,227,163,.10)');P.add(space);caret=new THREE.Mesh(new THREE.PlaneGeometry(.03,.62),new THREE.MeshBasicMaterial({color:'#fff',toneMapped:false,transparent:true}));P.add(caret);caret.renderOrder=6;space.renderOrder=4;halves.forEach(m=>m.renderOrder=4);[bT1,bT2,bSub,bLogo,bPlain].forEach(m=>m.renderOrder=5);guides.children.forEach(m=>m.renderOrder=7);
 plT=L2(690,240,2.3,.8,g=>{g.font='700 104px Plex';g.direction='rtl';g.textAlign='center';g.fillStyle=INK;g.fillText('العنوان',345,154);});plT.position.z=.11;plq.add(plT);plT.renderOrder=9;
 Qp=L2(CX,CY,PW,PHt,g=>{g.drawImage(IM.candle,0,0,CX,CY);genTitle(g,'شموع معطرة','أجواء دافئة لمنزلك');});Qp.position.z=.05;Qp.material.transparent=false;Qp.material.depthWrite=true;Q.add(Qp);
 tagY=tag('انت','#CF9620',INK,1.1);tagN=tag('أي واحد','#1D1D21','#F2EEE6',1.7);drawBtn();drawDM();})();
</script></body></html>
