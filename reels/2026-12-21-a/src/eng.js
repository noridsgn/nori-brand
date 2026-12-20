// tiny deterministic reel engine: frame(t). Needs WD=[[word,start,gold?]], END={t,kw}, scene(t)
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),P=(t,a,d)=>cl((t-a)/d),eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,lerp=(a,b,x)=>a+(b-a)*x;
const back=x=>{const c1=1.5,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
function S(id,o){const e=typeof id==='string'?$(id):id;if(!e)return;const op=o.o===undefined?1:cl(o.o);e.style.opacity=op;e.style.visibility=op<=.002?'hidden':'visible';
 e.style.transform=`translate(${(o.x||0).toFixed(2)}px,${(o.y||0).toFixed(2)}px) perspective(1800px) rotateX(${o.rx||0}deg) rotateY(${o.ry||0}deg) rotate(${o.r||0}deg) scale(${o.sx===undefined?(o.s===undefined?1:o.s):o.sx},${o.s===undefined?1:o.s})`;
 e.style.filter=o.blur>.3?`blur(${o.blur.toFixed(1)}px)`:'';}
// enter at a, leave at b (smooth rise in / rise out, overlapping, no hard cuts)
function io(t,a,b,q={}){const i=P(t,a,q.d||.45),u=b===undefined?0:P(t,b,q.out||.4);const dy=q.dy===undefined?70:q.dy;
 return {o:cl(i*2)*(1-eo(u)),x:q.x||0,y:lerp(dy,0,back(i))-(q.up===undefined?60:q.up)*eo(u),s:lerp(q.s0||.92,1,back(i))*lerp(1,.96,eo(u)),blur:(1-cl(i*1.7))*12+eo(u)*10};}
// captions: chunks split at punctuation or 5 words
let CH=[];
function capInit(){let cur=[];WD.forEach((w,i)=>{cur.push(i);const p=/[.،؟?!,:]$/.test(w[0]);if(p||cur.length>=5){CH.push(cur);cur=[]}});if(cur.length)CH.push(cur);
 $('cap').innerHTML=CH.map((c,k)=>`<div id="ch${k}" class="a" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">`+lines(c).map(l=>'<div class="ln">'+l.map(i=>`<span id="w${i}" class="${WD[i][2]?'g':''}">${WD[i][0].replace(/[.،,]$/,'')}</span>`).join('')+'</div>').join('')+'</div>').join('');}
function lines(c){if(c.length<=3)return[c];const h=Math.ceil(c.length/2);return[c.slice(0,h),c.slice(h)];}
function capFrame(t){CH.forEach((c,k)=>{const a=WD[c[0]][1]-.08,b=k<CH.length-1?WD[CH[k+1][0]][1]-.08:DUR;const vis=(t>=a-.06||a<.3)&&t<b;const e=$('ch'+k);
  if(!vis){e.style.display='none';return}e.style.display='flex';const u=P(t,b-.17,.15);e.style.opacity=1-u;e.style.transform=`translateY(${-30*eo(u)}px)`;
  c.forEach(i=>{const x=WD[i][1]<.25?1:P(t,WD[i][1]-.06,.22);S('w'+i,{o:x,y:lerp(26,0,eo(x)),s:lerp(.9,1,eo(x)),blur:(1-x)*8})})})}
// end card: comment box types keyword, gold follow, glass ن
function endInit(nun){$('end').innerHTML=`<div id="cbox" class="a"><span id="ctx"></span><span id="caret"></span></div><div id="fol" class="a">متابعة +</div><div id="nun" class="a" style="background-image:url(${nun})"></div><div id="ehint" class="a" style="left:0;right:0;top:780px;text-align:center;font:600 46px Plex;color:#cfcac0;direction:rtl">اكتبها بالتعليقات</div>`;}
function endFrame(t){const a=END.t;S('cbox',io(t,a+.1,undefined,{dy:90}));S('ehint',io(t,a,undefined,{dy:40}));const n=[...END.kw];const k=Math.floor(cl((t-a-.6)/.16,0,n.length));
 $('ctx').textContent=n.slice(0,k).join('');$('caret').style.opacity=(Math.floor(t*2.4)%2)?1:0;
 const f=P(t,a+.6+n.length*.16+.2,.5);S('fol',{o:f*2,s:lerp(.6,1,back(f)),y:lerp(30,0,eo(f))});
 const g=P(t,a+.3,.8);S('nun',{o:g,y:lerp(80,0,back(g))+Math.sin(t*2.2)*6,s:lerp(.7,1,back(g)),r:Math.sin(t*1.6)*3});}
function frame(t){capFrame(t);scene(t);endFrame(t);}
function boot(nun){capInit();endInit(nun);if(window.init)init();frame(0);window.ready=true}
