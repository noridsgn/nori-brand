function setScene(t){
 cam.position.set(Math.sin(t*.6)*.1,Math.cos(t*.5)*.07,20);let sh=0;for(const a of HITS)sh+=t>a?Math.exp(-(t-a)*9)*.045:0;cam.position.x+=Math.sin(t*90)*sh;cam.position.y+=Math.cos(t*77)*sh;
 bgPlane.position.set(cam.position.x,cam.position.y*.92,-6);
 // ===== A
 if(t<SC.stack[1]+.3){
  A.position.set(0,-.95,0);A.rotation.set(-.04,.15*Math.sin(t*.8+.5),0);
  const at=i=>-.55+(T(3)+.5)*Math.pow(i/8,.82);const pr=aP.map((P,i)=>eOut(seg(t,at(i),at(i)+.34)));
  aP.forEach((P,i)=>{let d=0;for(let j=i+1;j<9;j++)d+=pr[j];const k=pr[i];P.r.visible=k>.005;P.r.position.set(0,d*.115+(1-k)*-4.4,-d*.42+(1-k)*3);P.r.rotation.set((1-k)*-.9,0,(1-k)*.12*(i%2?1:-1));setP(P,{logo:VL[i]});const s=Math.max(.34,1-d*.1);P.f.material.color.setRGB(VT[i][0]*s,VT[i][1]*s,VT[i][2]*s);});
  const c=sp(t,T(3)+.02,.6);pop(c9,c);c9.position.set(-1.5,2.0,.45);c9.rotation.y=(1-Math.min(1,c))*3+.25*Math.sin(t*2.2);
  const b=sp(t,T(4)-.06,.6);pop(bubA,b);bubA.position.set(0,-1.35,1.1);bubA.rotation.set(0,0,.015*Math.sin(t*5)*Math.exp(-Math.max(0,t-T(4))));
  const f=eIO(seg(t,T(6)-.12,T(6)+.22));xA.visible=f<.5;vA.visible=f>=.5;xA.rotation.y=f*Math.PI;vA.rotation.y=(f-1)*Math.PI;vA.scale.setScalar(1+.35*Math.sin(seg(t,T(6)+.1,T(6)+.5)*Math.PI));}
 // ===== B
 if(t>SC.said[0]-.3&&t<SC.said[1]+.3){
  B.position.set(0,-.1,0);B.rotation.set(-.04,-.13*Math.sin((t-SC.said[0])*.9+.4),0);pB.r.scale.setScalar(.8);pB.r.position.set(0,0,0);
  const g=path(t,[[T(7),0,0],[T(8),0,0],[T(9),.34,0],[T(9)+.22,.2,0],[T(10),.6,0],[T(11)-.05,.45,0],[T(11)+.3,.8,0]])[0];
  const ml=eIO(seg(t,T(12),T(14)+.2));setP(pB,{logo:g,sel:eOut(seg(t,T(7)+.1,T(7)+.3))*(1-ml)});shade(pB,1-.62*ml);
  const L=1+g*2.5,tw=3.32*62*L*.62;const cx=(900-72-60*L-tw-26-450)/300*.8,cy=(600-(62+62*L+26))/300*.8;
  curB.visible=ml<.6;curB.position.set(cx+(1-eOut(seg(t,T(7),T(8))))*2.5+ml*3,cy-(1-eOut(seg(t,T(7),T(8))))*2-ml*2,.5);clickRing(curB,t,t>T(10)?T(10)+.05:T(8)+.05);
  const b=sp(t,T(10)-.1,.55);pop(flip,b);flip.position.set(0,-2.22,1.2+Math.sin(ml*Math.PI)*1.1);flip.rotation.x=-ml*Math.PI;}
 // ===== C
 if(t>SC.ask[0]-.3&&t<SC.ask[1]+.3){
  C.position.set(0,-.55,0);setP(pCc,{logo:.8});pCc.r.position.set(0,0,-2.5);pCc.r.scale.setScalar(1.22);pCc.r.rotation.set(-.04,.16*Math.sin(t*.7),0);shade(pCc,.24);
  const a=sp(t,T(16)-.1,.55),o=eIn(seg(t,T(19)-.08,T(20)-.05));pop(q1,o>=1?0:a);q1.position.set(0,.75-o*7.5,1+o*1.5);q1.rotation.set(-o*.8,0,-o*.35);
  const st=eOut6(seg(t,T(18)+.34,T(18)+.6));strike.visible=st>.01;strike.scale.x=Math.max(.001,2.34*st);strike.position.set(2.05-1.17*st,-.17,.2);q1.f.material.opacity=1-.35*st;
  const b=sp(t,T(20)-.12,.7,6,9);pop(q2,b,1.02+.02*Math.sin(t*3));q2.position.set(0,lerp(-1.6,.35,eOut(seg(t,T(20)-.12,T(20)+.4))),1.4);q2.rotation.set(0,(1-Math.min(1,b))*-.8+.07*Math.sin(t*1.5),0);}
 // ===== D
 if(t>SC.two[0]-.3&&t<SC.two[1]+.3){
  D.position.set(0,-.62,0);D.rotation.set(-.03,.05*Math.sin(t*.9),0);
  const sep=eIO(seg(t,T(26)-.15,T(28)+.1)),go=eIO(seg(t,T(39)-.14,T(39)+.5)),fr=eOut(seg(t,T(29)-.1,T(29)+.25)),fl=eOut(seg(t,T(33)-.1,T(33)+.25));
  const X=1.36,s0=lerp(.95,.8,sep),big=eOut6(seg(t,T(32)-.12,T(32)+.22));
  setP(pR,{logo:big,sel:big>0?1-seg(t,T(32)+.4,T(32)+.65):0});
  const bl=eIO(seg(t,T(41)-.05,T(41)+.75)),hd=eIO(seg(t,T(42)-.05,T(42)+.4)),pt=seg(t,T(44)-.05,T(44)+.75);
  const ring=eOut(seg(t,T(36),T(36)+.25))*(1-seg(t,T(39),T(39)+.3)),clr=eOut(seg(t,T(42),T(42)+.2))*(1-seg(t,T(44)+.1,T(44)+.4));
  setP(pL,{blue:bl,head:hd,pat:pt,sel:Math.max(ring,clr),dash:1,selc:'#FFD36B'});
  pR.r.position.set(X*sep+go*5,0,.02+.35*fr*(1-fl));pR.r.scale.setScalar(s0*(1+.04*fr*(1-fl)));shade(pR,1-.58*fl);
  pL.r.position.set(lerp(-X*sep,0,go),lerp(0,.12,go),-.05+.35*fl);pL.r.scale.setScalar(lerp(s0*(1+.04*fl),1.0,go));pL.r.rotation.set(0,Math.sin(seg(t,T(41),T(41)+.9)*Math.PI)*.22,0);shade(pL,1-.58*fr*(1-fl));
  const h1=sp(t,T(27)-.05,.5),h2=sp(t,T(28)-.1,.5);pop(hR,h1);pop(hL,h2*(1-go));hR.position.set(X+go*5,1.95,.3);hL.position.set(-X,1.95,.3);
  pop(aR,sp(t,T(31)-.1,.5));aR.position.set(X+go*5,-2.0,.6);pop(aL,sp(t,T(35)-.05,.5)*(1-go));aL.position.set(-X,-2.0,.6);
  [T(41)+.05,T(42),T(44)].forEach((a,i)=>{const b=sp(t,T(39)+.25+i*.07,.5),f=eIO(seg(t,a,a+.3)),P=pills[i];pop(P.off,f<.5?b:0);pop(P.on,f>=.5?b*(1+.1*Math.sin(f*Math.PI)):0);for(const q of[P.off,P.on])q.position.set(1.72*(1-i),-2.32,.3);P.off.rotation.x=f*Math.PI;P.on.rotation.x=(f-1)*Math.PI;});}
 // ===== E
 if(t>SC.ten[0]-.3&&t<SC.ten[1]+.4){
  E_.position.set(0,-.75,0);E_.rotation.set(-.04,0,0);const X=1.6;
  stE.position.set(-X,-.15,0);stE.scale.setScalar(.7);stE.rotation.y=.04*Math.sin(t*2);
  const gl=sp(t,T(47)-.1,.6);wall.visible=gl>.01;wall.position.set(0,-.05,.7);wall.scale.set(1,Math.max(.001,gl),1);wall.rotation.y=.52;
  const hit=T(50)+.12,k=eIO(seg(t,T(47)+.05,hit))**1.0,bx=seg(t,hit,hit+.8),bk=1-(1-bx)**2;const wob=t>hit?Math.sin((t-hit)*38)*Math.exp(-(t-hit)*9)*.07:0;wall.rotation.z=-wob;
  setP(p10,{logo:1});p10.r.visible=t>T(48);p10.r.scale.setScalar(.7);p10.r.position.set(lerp(6.2,X,k)+bk*4.6,-.15+bk*.5-bk*bk*1.4,.25);p10.r.rotation.set(0,0,lerp(.16,0,k)-bk*.5);}
 // ===== G
 if(t>SC.side[0]-.3&&t<SC.side[1]+.3){
  G_.position.set(0,-.55,0);G_.rotation.set(-.03,0,0);const X=1.36,s=.85,hit=T(54)+.06;
  const o=eOut(seg(t,T(52)-.12,T(52)+.45)),n=eOut(seg(t,T(53)-.12,T(53)+.45)),j=eIO(seg(t,T(54)-.16,hit));const gap=lerp(.16,0,j);
  const dec=eIO(seg(t,T(59)-.05,T(59)+.35));setP(gO,{});setP(gN,{blue:1,head:1,pat:1});
  gO.r.position.set(X+gap+(1-o)*4.5,0,-.3*dec);gN.r.position.set(-X-gap-(1-n)*4.5,0,.3*dec);gO.r.rotation.y=-(1-o)*.9;gN.r.rotation.y=(1-n)*.9;gO.r.scale.setScalar(s);gN.r.scale.setScalar(s*(1+.03*dec));shade(gO,1-.6*dec);
  pop(lO,sp(t,T(52)+.15,.5));pop(lN,sp(t,T(53)+.15,.5));lO.position.set(X+gap,-2.14,.3);lN.position.set(-X-gap,-2.14,.3);
  seam.visible=t>hit-.05;seam.material.opacity*=Math.exp(-Math.max(0,t-hit)*3.2);seam.position.set(0,0,.12);
  const c=sp(t,T(59)+.02,.6);pop(okG,c);okG.position.set(-X,1.72,.75);okG.rotation.y=(1-Math.min(1,c))*3;}
 {const p=seg(t,T(56)-.3,T(59)+.15);lensA.visible=p>0&&p<1;const x=path(t,[[T(56)-.3,4.2,0],[T(57),1.35,0],[T(57)+.18,1.35,0],[T(58)+.25,-1.35,0],[T(59)-.15,-1.35,0],[T(59)+.15,-4.4,0]])[0];lensA.position.set(x,-.1+.04*Math.sin(t*2),2.2);lensA.scale.setScalar(.98);}
 // ===== F: the real file: the template, then the questions
 if(t>SC.guide[0]-.3&&t<SC.guide[1]+.3&&pages.length){
  F.position.set(0,-.85,0);F.rotation.set(-.05,.1*Math.sin(t*.9),0);const f=eOut(seg(t,T(60)+.1,T(61)+.35)),k=eIO(seg(t,T(65)-.22,T(65)+.28));
  const slot=[[0,0,.6,0],[-.95,-.12,0,.12],[.95,-.12,-.1,-.12],[-1.3,-.3,-.6,.22],[1.3,-.3,-.7,-.22]];
  pages.forEach((r,i)=>{let [x,y,z,q]=slot[i].map((v,j)=>j==2?v:v*f);if(i==1){x=lerp(x,0,k);y=lerp(y,0,k);z=lerp(z,.75,k)+Math.sin(k*Math.PI)*.8;q=lerp(q,0,k);}if(i==0){x=lerp(x,.95,k);y=lerp(y,-.1,k);z=lerp(z,.2,k);q=lerp(q,-.12,k);}if(i==2){x=lerp(x,-.95,k);q=lerp(q,.12,k);}
   const p=sp(t,SC.guide[0]+.02+i*.04,.7);r.position.set(x,y,z);r.rotation.z=q;r.scale.setScalar(Math.max(.001,p)*1.0);r.children[1].material.color.setScalar(i==(k>.5?1:0)?1:.45);});}
 // ===== CTA
