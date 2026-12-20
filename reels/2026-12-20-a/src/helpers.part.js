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
