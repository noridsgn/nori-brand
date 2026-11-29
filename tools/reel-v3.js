// NORI reel style v3 (29 Nov 2026, NORI's brief after the Novra reference): calm and straight, one hero per moment,
// thin lines + tiny labels, one accent (gold), Plex, real photos, NORI's own backgrounds used ONE AT A TIME with a soft
// cross-dissolve + slow drift (never a cut), the «ن» thumb-sized and interactive (composited by comp).
// Needs reel-engine.js first. Backgrounds live in tools/bg/ (see its README).
(function(){
const css=`
#bgs{position:absolute;inset:0;overflow:hidden;background:#0A0A0B;z-index:0}
#stage{z-index:1}
#bgs .bg{position:absolute;left:-60px;top:-107px;width:1200px;height:2134px;background-size:cover;background-position:center;will-change:transform,opacity}
#bgshade{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(8,8,9,.25),rgba(8,8,9,0) 30%,rgba(8,8,9,0) 70%,rgba(8,8,9,.45))}
.ln{position:absolute;height:2px;background:rgba(242,240,235,.28);transform-origin:0 50%}
.lb{position:absolute;font:600 22px Inter;letter-spacing:4px;color:rgba(242,240,235,.5);white-space:nowrap}
.lbA{position:absolute;font:500 26px Plex;color:rgba(242,240,235,.55);white-space:nowrap;direction:rtl}
.hd2{position:absolute;white-space:nowrap;direction:rtl;font-family:Plex;font-weight:700;color:#F2F0EB;text-align:center;width:1080px;left:0}
.pv{position:absolute;overflow:hidden}
.pv>img{position:absolute;left:0;top:0}
.pv .cr{position:absolute;box-shadow:0 0 0 3000px rgba(8,8,9,.62);outline:2px solid rgba(242,240,235,.9);z-index:2}
.pv .cr i{position:absolute;width:34px;height:34px;border:5px solid #F2F0EB}
.pv .cr i:nth-child(1){left:-5px;top:-5px;border-right:0;border-bottom:0}.pv .cr i:nth-child(2){right:-5px;top:-5px;border-left:0;border-bottom:0}
.pv .cr i:nth-child(3){left:-5px;bottom:-5px;border-right:0;border-top:0}.pv .cr i:nth-child(4){right:-5px;bottom:-5px;border-left:0;border-top:0}
.post{position:absolute;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6)}
.post>img{position:absolute}
.ptx{position:absolute;direction:rtl;text-align:right;color:#1D2633;font-family:Plex;font-weight:700;white-space:nowrap}
.ptx small{display:block;font-weight:600;color:#5B6B85}
.mk{position:absolute;width:56px;height:56px}
.mk path{fill:none;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}
.list{position:absolute;direction:rtl}
.list div{font-family:Plex;font-weight:700;white-space:nowrap;line-height:1}
#capbox{top:1452px;z-index:60}.cap{font-size:48px;padding:16px 40px 20px;background:rgba(14,14,16,.78);border:1.5px solid rgba(255,255,255,.1)}
#fade{position:absolute;inset:0;background:#0A0A0B;z-index:90;opacity:0}
`;const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
// BG = [[name, from, to], ...] in order; each overlaps the next by DX seconds (soft dissolve), every layer drifts slowly.
let BGL=[];const DX=1.1;
window.bgInit=function(list,root='../../../../tools/bg/'){BGL=list;const h=document.getElementById('bgs');
 h.innerHTML=list.map((b,i)=>`<div class="bg" id="bg${i}" style="background-image:url(${root}${b[0]}.jpg)"></div>`).join('')+'<div id="bgshade"></div>';};
window.bgFrame=function(t){BGL.forEach((b,i)=>{const e=document.getElementById('bg'+i);
 const a=i===0?-1:b[1]-DX/2,z=i===BGL.length-1?1e9:b[2]+DX/2;
 // only the dissolve window shows two layers; otherwise exactly one
 let o=0;if(t>=a&&t<=z){o=1;if(i>0)o=Math.min(o,eio(cl((t-a)/DX)));}
 // the layer under a fading-in one stays at full until the new one is fully in, so there is never a dark dip
 if(i<BGL.length-1){const n=BGL[i+1];const na=n[1]-DX/2;if(t>na+DX)o=0;}
 e.style.opacity=o;e.style.visibility=o>0?'visible':'hidden';e.style.zIndex=i;
 const k=(t-(b[1]-DX))/(b[2]-b[1]+2*DX);const s=1.0+.06*k,dx=(i%2?-1:1)*30*k,dy=-24*k;
 e.style.transform=`translate(${dx}px,${dy}px) scale(${s})`;});};
// photo crop tool: box W×H, photo iw×ih fitted to height H (centred), crop rect c=[x,y,w,h] in photo px
window.pvSet=function(id,iw,ih,c){const e=document.getElementById(id);const W=e.clientWidth,H=e.clientHeight;const s=H/ih,ox=(W-iw*s)/2;
 const im=e.querySelector('img');im.style.width=iw*s+'px';im.style.height=H+'px';im.style.left=ox+'px';
 const r=e.querySelector('.cr');r.style.left=ox+c[0]*s+'px';r.style.top=c[1]*s+'px';r.style.width=c[2]*s+'px';r.style.height=c[3]*s+'px';return {s,ox};};
// a post showing crop c of the photo, filling the post box
window.postSet=function(id,iw,ih,c){const e=document.getElementById(id);const W=e.clientWidth;const s=W/c[2];const im=e.querySelector('img');
 im.style.width=iw*s+'px';im.style.height=ih*s+'px';im.style.left=-c[0]*s+'px';im.style.top=-c[1]*s+'px';return s;};
// smooth entrance: rise + un-blur, no tilt (calm). out = soft fade up
window.rise=function(t,a,b,dy=50){const i=P(t,a,.6),u=b===undefined?0:P(t,b,.35);const e=eout(i);
 return {o:cl(i*2.2)*(1-eo(u)),y:dy*(1-e)-20*eo(u),blur:(1-e)*14+eo(u)*8,s:1};};
window.stroke=function(id,p){const e=document.getElementById(id);if(!e)return;const L=e.getTotalLength();e.style.strokeDasharray=L;e.style.strokeDashoffset=L*(1-cl(p));};
})();
