# index.html = shared parts of the stage-2 reel (parts.json, from 2026-12-15-a) + this reel's scene
import json
p=json.load(open('parts.json'));s=open('scene.part.js').read();v=open('set.part.js').read()
txt="""function drawText(t){X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,W,H);
 for(const p of PH){if(t<p.a-.1||t>p.b+.3)continue;line(p.l1,400,t,94,p.b);if(p.l2)line(p.l2,538,t,94,p.b);}
 X.save();X.globalAlpha=.55;X.font='600 24px Plex';X.fillStyle='#fff';X.direction='ltr';X.textAlign='center';X.letterSpacing='8px';X.fillText('NORI DESIGN',W/2,272);X.restore();
 if(t>T(3)+.3&&t<SC.guide[0]){X.save();X.globalAlpha=.7*seg(t,T(3)+.3,T(3)+.6);X.font='400 26px Plex';X.direction='rtl';X.textAlign='center';X.fillStyle='#CFCBC2';X.fillText('«ورقتين» براند وهمي سويناه للتوضيح',W/2,1590);X.restore();}}
"""
end="""window.renderNun=function(){drawBG(0);bg.fillStyle='#000';bg.fillRect(0,0,W,H);bgTex.needsUpdate=true;resetRoots();setScene(T(71));ROOTS.forEach(Q=>Q.h.visible=false);lensA.visible=false;cam.position.set(0,0,20);bgPlane.position.set(0,0,-6);const Q=ROOTS[8];Q.h.visible=true;Q.h.position.y=0;Q.h.scale.setScalar(1);buildNun(30,12,1.0,1.0);nun.visible=true;nun.scale.setScalar(.5);nun.position.set(0,0,1);nun.rotation.set(.06,.3,.1);
 eyes.forEach((e,i)=>{const z=i?1:-1;e.position.set(z*.33*A0-.14*A0,-.12*B0,.05);e.scale.set(1.1,1.2,1);});nunDot.position.set(-.1,B0*.42+.16,0);R.render(scene,cam);return gc.toDataURL('image/png');};
window.ready=(async()=>{await grainImg.decode();aP.forEach((P,i)=>setP(P,{logo:VL[i]}));await loadPages();drawBtn();drawDM();})();
</script></body></html>"""
h=p['head'].replace("const W=1080","await loadPoster();\nconst W=1080",1)
open('index.html','w').write(h+s.replace('const curB=',p['cursor']+'const curB=',1)+p['loadp']+p['trans']+v+p['ctab']+p['nunpose'].replace("'PDF'","'PSD'")+p['bg']+txt+p['mid']+end)
