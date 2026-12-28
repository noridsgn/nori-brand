{
/* الزجاج السائل: الخلفية والأزرار ينرسمون مع بعض بكرت الشاشة، فكل زر يكسر الخطوط اللي وراه صج */
const cv=document.getElementById('bg'),still=matchMedia('(prefers-reduced-motion:reduce)'),MAXG=16;
const gl=cv.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true,powerPreference:'low-power'});
const VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;uniform vec2 S;uniform float K,T;uniform vec3 M;uniform vec4 R[${MAXG}],P[${MAXG}];
float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
float sg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
vec3 scene(vec2 p){
 vec2 m=p-M.xy;p-=m*.3*M.z*exp(-dot(m,m)/30000.);
 vec3 c=vec3(.040,.040,.048);
 vec2 l1=vec2(S.x*(.80+.10*sin(T*.21)),S.y*.18+90.*cos(T*.17)),l2=vec2(S.x*(.12+.08*cos(T*.19)),S.y*.86);
 c+=vec3(.90,.66,.22)*.30*exp(-length(p-l1)/330.)+vec3(.55,.50,.44)*.13*exp(-length(p-l2)/360.)+vec3(.90,.70,.30)*.13*M.z*exp(-length(m)/150.);
 float k0=floor(p.y/118.);
 for(int i=-1;i<2;i++){float k=k0+float(i),g=step(mod(k+1.,3.),.5),f1=.0050+.0008*sin(k*4.1),A=p.x*f1+k*1.9+T*.22,B=p.x*.0112-k*2.3-T*.15;
  float y=(k+.5)*118.+40.*sin(A)+15.*sin(B),s=40.*f1*cos(A)+15.*.0112*cos(B),d=abs(p.y-y)/sqrt(1.+s*s);
  c+=mix(vec3(.86,.84,.80)*.17,vec3(.95,.72,.26)*.62,g)*smoothstep(mix(1.3,1.9,g),.3,d);
  if(g>.5){float cx=(floor(p.x/330.)+.5)*330.,A2=cx*f1+k*1.9+T*.22,B2=cx*.0112-k*2.3-T*.15;vec2 n=vec2(cx,(k+.5)*118.+40.*sin(A2)+15.*sin(B2)),t=normalize(vec2(1.,40.*f1*cos(A2)+15.*.0112*cos(B2)))*66.;
   c+=vec3(.95,.93,.88)*.34*smoothstep(1.2,.3,sg(p,n-t,n+t));float e=min(length(p-n-t),length(p-n+t));c=mix(c,vec3(.93,.91,.86),smoothstep(4.,3.,e)*.75);
   vec2 q=abs(p-n);float b=max(q.x,q.y);c=mix(c,mix(vec3(.05),vec3(.96,.76,.32),step(3.4,b)),smoothstep(5.8,5.,b));}}
 return c;}
void main(){vec2 p=vec2(gl_FragCoord.x/K,S.y-gl_FragCoord.y/K);vec4 r=vec4(0.),o=vec4(0.);float D=1e4,sh=1.;
 for(int i=0;i<${MAXG};i++){vec4 a=R[i];if(a.z<1.)continue;vec2 w=abs(p-a.xy)-a.zw+P[i].x;float d=length(max(w,0.))+min(max(w.x,w.y),0.)-P[i].x;if(d<.7){D=d;r=a;o=P[i];}else{vec2 u=abs(p-a.xy-vec2(0.,9.))-a.zw+P[i].x;sh=min(sh,1.-.42*exp(-max(length(max(u,0.))-P[i].x,0.)/13.));}}
 vec3 c;if(D>.7)c=scene(p)*sh;else{
  vec2 q=p-r.xy,w=abs(q)-r.zw+o.x,n=sign(q)*(min(w.x,w.y)>0.?normalize(w):(w.x>w.y?vec2(1.,0.):vec2(0.,1.)));
  float e=min(o.x,20.),t=1.-clamp(-D/e,0.,1.),b=t*t*e*(2.6+1.6*o.z);vec2 z=r.xy+q*(.90-.05*o.z)-n*b;
  if(t>.02){vec2 u=n*t*t*2.;c=vec3(scene(z-u).r,scene(z).g,scene(z+u).b);}else c=scene(z);
  vec3 bs=vec3(.075,.070,.066);c=mix(c,bs+(c-bs)*.34,(1.-t)*(1.-.75*o.y));
  float near=exp(-length(p-M.xy)/95.)*M.z;vec2 L=normalize(mix(vec2(-.45,-1.),(M.xy-r.xy)/(length(M.xy-r.xy)+1.),.65*M.z));
  vec3 dk=c*1.35+.040+.030*(1.-smoothstep(-r.w,r.w,q.y))+vec3(.95,.80,.50)*near*(.05+.13*o.w);
  vec3 gd=vec3(.925,.735,.300)*(1.03-.13*q.y/r.w)+(c-.10)*.42+near*(.05+.10*o.w);
  c=mix(dk,gd,o.y);float f=dot(n,L),sp=pow(abs(f),2.5)*(f>0.?1.:.55);
  c+=vec3(1.,.96,.88)*smoothstep(1.9,.4,-D)*(.13+.85*sp)*mix(1.,.62,o.y)+vec3(1.,.95,.85)*t*t*t*(.07+.16*sp);
  c=mix(scene(p)*sh,c,clamp(.5-D*K,0.,1.));}
 c+=(hs(gl_FragCoord.xy)-.5)/200.;gl_FragColor=vec4(c,1.);}`;
let ok=false,U={};
if(gl){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.warn(gl.getShaderInfoLog(o));return o},pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);ok=gl.getProgramParameter(pr,gl.LINK_STATUS);
 if(ok){gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);for(const n of['S','K','T','M','R','P'])U[n]=gl.getUniformLocation(pr,n)}}
const flatGlass=()=>{ok=false;document.documentElement.classList.add('nogl')};
if(!ok)flatGlass();else{
 cv.addEventListener('webglcontextlost',flatGlass);
 const G=[...document.querySelectorAll('.g')].map(el=>({el,press:0,hov:0,gold:0,hot:false,down:false})),R=new Float32Array(MAXG*4),Q=new Float32Array(MAXG*4);
 for(const g of G){g.rad=parseFloat(getComputedStyle(g.el).borderRadius)||16;g.el.addEventListener('pointerenter',()=>{g.hot=true;wake()});g.el.addEventListener('pointerleave',()=>{g.hot=g.down=false;wake()});g.el.addEventListener('pointerdown',()=>{g.down=true;wake()});for(const t of['pointerup','pointercancel'])g.el.addEventListener(t,()=>{g.down=false;if(t==='pointercancel')g.hot=false;wake()})}
 let W=0,H=0,K=1,q=1,mx=0,my=0,mz=0,tx=0,ty=0,tz=0,last=0,slow=0,n=0,full=true,asked=false;
 const size=()=>{const w=document.documentElement.clientWidth,h=Math.max(document.body.offsetHeight,innerHeight);const k=Math.min(devicePixelRatio||1,1.6,Math.sqrt(2.2e6/(w*h)))*q;if(w===W&&h===H&&k===K)return;W=w;H=h;K=k;cv.style.height=h+'px';cv.width=Math.round(w*K);cv.height=Math.round(h*K);gl.viewport(0,0,cv.width,cv.height);full=true};
 const draw=now=>{asked=false;const dt=now-last;if(dt<30){wake();return}last=now;if(dt<400){slow+=dt;if(++n===40){if(slow/n>62&&q>.45){q*=.7;W=0}slow=n=0}}
  size();const sx=scrollX,sy=scrollY;mx+=(tx-mx)*.2;my+=(ty-my)*.2;mz+=(tz-mz)*.1;R.fill(0);let busy=Math.abs(tz-mz)>.01||Math.hypot(tx-mx,ty-my)>.5;
  G.forEach((g,i)=>{if(i>=MAXG)return;const r=g.el.getBoundingClientRect(),off=g.el.disabled;if(r.width<1)return;const E=(a,b)=>{const v=a+(b-a)*.28;if(Math.abs(v-b)>.01)busy=true;return v};g.press=E(g.press,g.down&&!off?1:0);g.hov=E(g.hov,g.hot&&!off?1:0);g.gold=E(g.gold,g.el.classList.contains('gold')||g.el.getAttribute('aria-pressed')==='true'&&g.el.classList.contains('lit')?1:0);
   const s=1.6*g.press;R.set([r.left+sx+r.width/2,r.top+sy+r.height/2,r.width/2-s,r.height/2-s],i*4);Q.set([Math.min(g.rad,r.height/2),g.gold*(off?.45:1),g.press,g.hov],i*4)});
  gl.uniform2f(U.S,W,H);gl.uniform1f(U.K,K);gl.uniform1f(U.T,still.matches?2:now/1000%9000);gl.uniform3f(U.M,mx,my,mz);gl.uniform4fv(U.R,R);gl.uniform4fv(U.P,Q);
  if(full)gl.disable(gl.SCISSOR_TEST);else{gl.enable(gl.SCISSOR_TEST);const y=Math.max(0,sy-240),b=Math.min(H,sy+innerHeight+240);gl.scissor(0,Math.floor((H-b)*K),cv.width,Math.ceil((b-y)*K))}full=false;gl.drawArrays(gl.TRIANGLES,0,3);
  if(!still.matches||busy)wake()};
 const wake=()=>{if(!asked&&!document.hidden){asked=true;requestAnimationFrame(draw)}};
 addEventListener('pointermove',e=>{const x=e.clientX+scrollX,y=e.clientY+scrollY;if(mz<.02){mx=x;my=y}tx=x;ty=y;tz=1;wake()},{passive:true});
 addEventListener('pointerup',e=>{if(e.pointerType!=='mouse')tz=0},{passive:true});addEventListener('pointercancel',()=>tz=0);document.documentElement.addEventListener('pointerleave',()=>{tz=0;wake()});
 document.addEventListener('visibilitychange',wake);const gr=new ResizeObserver(wake);gr.observe(document.body);addEventListener('resize',wake);addEventListener('scroll',wake,{passive:true});document.addEventListener('transitionend',wake);window.__glass=()=>({W,H,K,q,n:G.length});wake()}
}
