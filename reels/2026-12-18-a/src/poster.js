// the «ورقتين» poster (900×1200). One function for the reel, the guide and the cover, so they always match.
// o.logo 0..1 the client's "make it bigger" · o.blue 0..1 brand colour floods from the notebook · o.pat 0..1 pattern from the mark · o.head 0..1 stronger headline
const PI={};
async function loadPoster(base=''){for(const k of['grey','blue']){const i=new Image();i.src=base+'img/'+k+'.jpg';await i.decode();PI[k]=i;}}
function mark(g,x,y,s,c,f){g.save();g.translate(x,y);g.scale(s/345,s/345);g.fillStyle=c;g.beginPath();g.moveTo(65,0);g.lineTo(235,0);g.lineTo(330,95);g.lineTo(330,360);g.lineTo(65,360);g.fill();g.beginPath();g.moveTo(0,80);g.lineTo(40,80);g.lineTo(40,385);g.lineTo(270,385);g.lineTo(270,425);g.lineTo(0,425);g.fill();g.fillStyle=f;g.beginPath();g.moveTo(235,0);g.lineTo(330,95);g.lineTo(235,95);g.fill();g.restore();}
const mix=(a,b,k)=>`rgb(${a.map((v,i)=>Math.round(v+(b[i]-v)*k)).join()})`;
function drawPoster(g,o={}){const {logo=0,blue=0,pat=0,head=0}=o,M=72;g.save();g.beginPath();g.rect(0,0,900,1200);g.clip();g.drawImage(PI.grey,0,0);
 if(blue>0){g.save();if(blue<1){g.beginPath();g.arc(430,760,blue*1010,0,7);g.clip();}g.drawImage(PI.blue,0,0);g.restore();}
 if(pat>0)for(let c=0;c<6;c++){const k=Math.max(0,Math.min(1,pat*2-c*.2));if(!k)continue;g.globalAlpha=.55*k;mark(g,900-72-112-c*160,1200-96*k,112,'#5C78EE','#1B36A8');g.globalAlpha=1;}
 const ink=mix([52,50,48],[248,242,228],blue>.55?1:0),L=1+logo*2.5;
 g.direction='rtl';g.textAlign='right';
 // logo lockup: mark + name, right margin
 const lw=190*L,ly=62;const nm=62*L;g.font=`700 ${nm}px Brand`;g.fillStyle=ink;const tw=g.measureText('ورقتين').width;
 mark(g,900-M-46*L,ly,46*L,ink,blue>.55?'#7F97F5':'#B9B4AC');g.fillText('ورقتين',900-M-60*L,ly+49*L);
 // headline
 const hs=(94+34*head)*(1-.3*logo),hy=ly+150+logo*205;g.font=`700 ${hs}px Brand`;g.fillStyle=ink;g.fillText('لكل فكرة',900-M,hy+hs*.75);g.fillText('صفحة',900-M,hy+hs*1.85);
 const b=[900-M-60*L-tw,ly,60*L+tw,62*L];
 if(o.sel>0){g.globalAlpha=o.sel;const p=26,[x,y,w,h]=[b[0]-p,b[1]-p,b[2]+2*p,b[3]+2*p];g.strokeStyle=o.selc||'#2F7BFF';g.lineWidth=6;if(o.dash)g.setLineDash([22,16]);g.strokeRect(x,y,w,h);g.setLineDash([]);if(!o.dash){g.fillStyle='#fff';for(const i of[0,1,2])for(const j of[0,1,2]){if(i==1&&j==1)continue;const X=x+w*i/2,Y=y+h*j/2;g.fillRect(X-11,Y-11,22,22);g.strokeRect(X-11,Y-11,22,22);}}g.globalAlpha=1;}
 g.restore();return b;}
