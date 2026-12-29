{
/* الزجاج السائل: الخلفية والأزرار ينرسمون مع بعض بكرت الشاشة، فكل زر يكسر الخطوط اللي وراه صج */
const cv=document.getElementById('bg'),still=matchMedia('(prefers-reduced-motion:reduce)'),MAXG=16;
const gl=cv.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true,powerPreference:'low-power'});
const VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;uniform vec2 S;uniform float K,T;uniform vec3 M;uniform vec4 A,N;uniform sampler2D X;uniform vec4 R[${MAXG}],P[${MAXG}];
float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
float sg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
float ln(float d){return smoothstep(1.1,.2,abs(d));}
float star(vec2 p,vec2 c,float s){vec2 q=abs(p-c);float a=.55+.45*sin(T*1.5+s);return a*(smoothstep(1.,.2,min(q.x,q.y))*smoothstep(8.,2.,max(q.x,q.y)));}
/* خلفية الموقع نفسها: أسود، خطوط رفيعة ونجوم، وكلمة NORI باهتة بضوء ذهبي */
vec3 scene(vec2 p){
 vec2 m=p-M.xy;p-=m*.10*M.z*exp(-dot(m,m)/40000.);
 vec3 c=vec3(.0471,.0471,.0549);vec2 o=vec2(N.x+N.z*.5,N.y+N.w*.55);
 c+=vec3(.90,.72,.30)*(.125*exp(-dot(p-o,p-o)/(N.z*N.z*.30))+.05*M.z*exp(-dot(m,m)/26000.));
 vec2 u=(p-N.xy)/N.zw;if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.)c+=vec3(.90,.72,.30)*texture2D(X,u).r*.17*(1.-.80*u.y);
 float fx=smoothstep(0.,.18,p.x/S.x)*smoothstep(1.,.82,p.x/S.x),fy=smoothstep(A.y-26.,A.y+30.,p.y)*smoothstep(A.y+A.w+160.,A.y+A.w-40.,p.y);
 vec2 v=vec2(A.x-12.,A.x+A.z+12.),h=vec2(A.y-11.,A.y+A.w+26.);
 c+=vec3(.95,.94,.92)*.15*max(max(ln(p.y-h.x),ln(p.y-h.y))*max(fx,.35),max(ln(p.x-v.x),ln(p.x-v.y))*fy);
 c+=vec3(.95,.92,.84)*.8*(star(p,vec2(v.x,h.x),0.)+star(p,vec2(v.y,h.x),2.)+star(p,vec2(v.x,h.y),4.)+star(p,vec2(v.y,h.y),5.));
 return c;}
void main(){vec2 p=vec2(gl_FragCoord.x/K,S.y-gl_FragCoord.y/K);vec4 r=vec4(0.),o=vec4(0.);float D=1e4,sh=1.;
 for(int i=0;i<${MAXG};i++){vec4 a=R[i];if(a.z<1.)continue;vec2 w=abs(p-a.xy)-a.zw+P[i].x;float d=length(max(w,0.))+min(max(w.x,w.y),0.)-P[i].x;if(d<.7){D=d;r=a;o=P[i];}else{vec2 u=abs(p-a.xy-vec2(0.,9.))-a.zw+P[i].x;sh=min(sh,1.-.24*exp(-max(length(max(u,0.))-P[i].x,0.)/20.));}}
 vec3 c;if(D>.7)c=scene(p)*sh;else{
  vec2 q=p-r.xy,w=abs(q)-r.zw+o.x,n=sign(q)*(min(w.x,w.y)>0.?normalize(w):(w.x>w.y?vec2(1.,0.):vec2(0.,1.)));
  float e=min(o.x,26.),t=1.-clamp(-D/e,0.,1.),b=t*t*e*(2.6+1.6*o.z);vec2 z=r.xy+q*(.90-.05*o.z)-n*b;
  if(t>.02){vec2 u=n*t*t*2.;c=vec3(scene(z-u).r,scene(z).g,scene(z+u).b);}else c=scene(z);
  vec3 bs=vec3(.075,.068,.058);c=mix(c,bs+(c-bs)*.72,(1.-t)*(1.-.75*o.y));
  float near=exp(-length(p-M.xy)/95.)*M.z;vec2 L=normalize(mix(vec2(-.45,-1.),(M.xy-r.xy)/(length(M.xy-r.xy)+1.),.65*M.z));
  vec3 dk=c*1.5+vec3(.052,.049,.044)+vec3(.036,.034,.030)*(1.-smoothstep(-r.w,r.w,q.y))+vec3(.95,.78,.45)*near*(.03+.09*o.w);
  vec3 gd=vec3(.945,.937,.917)*(1.01-.045*q.y/r.w)+(c-.10)*.35+near*(.02+.05*o.w);
  c=mix(dk,gd,o.y);float f=dot(n,L),sp=pow(abs(f),2.5)*(f>0.?1.:.55);
  c+=vec3(1.,.93,.78)*smoothstep(1.7,.2,-D)*(.10+.42*sp)*mix(1.,.5,o.y)+vec3(1.,.98,.95)*t*t*t*(.035+.075*sp);
  c=mix(scene(p)*sh,c,clamp(.5-D*K,0.,1.));}
 c+=(hs(gl_FragCoord.xy)-.5)/200.;gl_FragColor=vec4(c,1.);}`;
let ok=false,U={};
if(gl){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.warn(gl.getShaderInfoLog(o));return o},pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);ok=gl.getProgramParameter(pr,gl.LINK_STATUS);
 if(ok){gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);for(const n of['S','K','T','M','R','P','A','N','X'])U[n]=gl.getUniformLocation(pr,n)}}
const word=()=>{const c=document.createElement('canvas');c.width=1024;c.height=300;const x=c.getContext('2d');x.fillStyle='#fff';x.font='700 380px Inter,system-ui,sans-serif';x.textAlign='center';x.textBaseline='alphabetic';if('letterSpacing'in x)x.letterSpacing='-14px';const w=x.measureText('NORI').width;x.setTransform(Math.min(1,1000/w),0,0,1,512,288);x.fillText('NORI',0,0);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v)};
const flatGlass=()=>{ok=false;document.documentElement.classList.add('nogl')};
if(!ok)flatGlass();else{
 cv.addEventListener('webglcontextlost',flatGlass);
 const G=[...document.querySelectorAll('.g')].map(el=>({el,press:0,hov:0,gold:0,hot:false,down:false})),R=new Float32Array(MAXG*4),Q=new Float32Array(MAXG*4);
 for(const g of G){g.rad=parseFloat(getComputedStyle(g.el).borderRadius)||16;g.el.addEventListener('pointerenter',()=>{g.hot=true;wake()});g.el.addEventListener('pointerleave',()=>{g.hot=g.down=false;wake()});g.el.addEventListener('pointerdown',()=>{g.down=true;wake()});for(const t of['pointerup','pointercancel'])g.el.addEventListener(t,()=>{g.down=false;if(t==='pointercancel')g.hot=false;wake()})}
 const aside=document.querySelector('aside');word();document.fonts?.load('700 40px Inter').then(()=>{word();wake()}).catch(()=>{});
 let W=0,H=0,K=1,q=1,mx=0,my=0,mz=0,tx=0,ty=0,tz=0,last=0,slow=0,n=0,full=true,asked=false;
 const size=()=>{const w=document.documentElement.clientWidth,h=Math.max(document.body.offsetHeight,innerHeight);const k=Math.min(devicePixelRatio||1,1.6,Math.sqrt(2.2e6/(w*h)))*q;if(w===W&&h===H&&k===K)return;W=w;H=h;K=k;cv.style.height=h+'px';cv.width=Math.round(w*K);cv.height=Math.round(h*K);gl.viewport(0,0,cv.width,cv.height);full=true};
 const draw=now=>{asked=false;const dt=now-last;if(dt<30){wake();return}last=now;if(dt<400){slow+=dt;if(++n===40){if(slow/n>62&&q>.45){q*=.7;W=0}slow=n=0}}
  size();const sx=scrollX,sy=scrollY;mx+=(tx-mx)*.2;my+=(ty-my)*.2;mz+=(tz-mz)*.1;R.fill(0);let busy=Math.abs(tz-mz)>.01||Math.hypot(tx-mx,ty-my)>.5;
  G.forEach((g,i)=>{if(i>=MAXG)return;const r=g.el.getBoundingClientRect(),off=g.el.disabled;if(r.width<1)return;const E=(a,b)=>{const v=a+(b-a)*.28;if(Math.abs(v-b)>.01)busy=true;return v};g.press=E(g.press,g.down&&!off?1:0);g.hov=E(g.hov,g.hot&&!off?1:0);g.gold=E(g.gold,g.el.classList.contains('gold')||g.el.getAttribute('aria-pressed')==='true'&&g.el.classList.contains('lit')?1:g.el.classList.contains('th')?1:0);
   const s=1.6*g.press;R.set([r.left+sx+r.width/2,r.top+sy+r.height/2,r.width/2-s,r.height/2-s],i*4);Q.set([Math.min(g.rad,r.height/2),g.gold*(off?.45:1),g.press,g.hov],i*4)});
  gl.uniform2f(U.S,W,H);gl.uniform1f(U.K,K);{const r=aside.getBoundingClientRect(),w=r.width*1.5,x=r.left+sx+r.width/2-w/2,y=r.top+sy;gl.uniform4f(U.A,r.left+sx,y,r.width,r.height);gl.uniform4f(U.N,x,y+r.height*.71,w,w*.30)}gl.uniform1f(U.T,still.matches?2:now/1000%9000);gl.uniform3f(U.M,mx,my,mz);gl.uniform4fv(U.R,R);gl.uniform4fv(U.P,Q);
  if(full)gl.disable(gl.SCISSOR_TEST);else{gl.enable(gl.SCISSOR_TEST);const y=Math.max(0,sy-240),b=Math.min(H,sy+innerHeight+240);gl.scissor(0,Math.floor((H-b)*K),cv.width,Math.ceil((b-y)*K))}full=false;gl.drawArrays(gl.TRIANGLES,0,3);
  if(!still.matches||busy)wake()};
 const wake=()=>{if(!asked&&!document.hidden){asked=true;requestAnimationFrame(draw)}};
 addEventListener('pointermove',e=>{const x=e.clientX+scrollX,y=e.clientY+scrollY;if(mz<.02){mx=x;my=y}tx=x;ty=y;tz=1;wake()},{passive:true});
 addEventListener('pointerup',e=>{if(e.pointerType!=='mouse')tz=0},{passive:true});addEventListener('pointercancel',()=>tz=0);document.documentElement.addEventListener('pointerleave',()=>{tz=0;wake()});
 document.addEventListener('visibilitychange',wake);const gr=new ResizeObserver(wake);gr.observe(document.body);addEventListener('resize',wake);addEventListener('scroll',wake,{passive:true});document.addEventListener('transitionend',wake);window.__glass=()=>({W,H,K,q,n:G.length});wake()}
}
