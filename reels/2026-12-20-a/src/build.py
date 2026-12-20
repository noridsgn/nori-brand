# index.html = shared parts of the stage-2 reel (parts.json: head + mid) + this reel (helpers.part.js, main.part.js)
import json
p=json.load(open('parts.json'));m=open('main.part.js').read().replace('//HELPERS',open('helpers.part.js').read())
end="""window.renderNun=function(pose){drawBG(0);bg.fillStyle='#000';bg.fillRect(0,0,W,H);bgTex.needsUpdate=true;resetRoots();setScene(T(69)+.3);ROOTS.forEach(Q=>Q.h.visible=false);lensA.visible=false;cam.position.set(0,0,20);bgPlane.position.set(0,0,-6);const Q=ROOTS[4];Q.h.visible=true;Q.h.position.y=0;Q.h.scale.setScalar(1);buildNun(34,34,1.0,1.0);nun.visible=true;nun.scale.setScalar(.5);nun.position.set(0,0,1);nun.rotation.set(.06,-.25,-.08);
 eyes.forEach((e,i)=>{const z=i?1:-1;e.position.set(z*.33*A0+.1*A0,-.36*B0+.16*B0,.05);e.scale.set(1.25,1.45,1);});nunDot.position.set(.06,B0*.42+.3,0);R.render(scene,cam);return gc.toDataURL('image/png');};
window.ready=(async()=>{await Promise.all(Object.values(bgI).map(i=>i.decode()));drawBtn();drawDM();})();
</script></body></html>"""
h=p['head'].replace('<script src="poster.js"></script>','').replace('await loadPoster();\n','').replace("document.fonts.load('700 90px Brand','ورقتين'),",'')
assert 'loadPoster' not in h
open('index.html','w').write(h+m+p['mid']+end)
