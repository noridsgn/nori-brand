import sys,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
D='/home/claude/work/covers/'
R=sys.argv[1:] or ['r6a','r6m','r5a','r5n']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={"width":1080,"height":1920})
    for r in R:
        pg.goto("file://"+D+r+".html");pg.evaluate("document.fonts.ready");pg.wait_for_timeout(600);pg.screenshot(path=D+r+"_bg.png")
    b.close()
sys.path.insert(0,'/home/claude/nori-brand/characters/nun/src');sv=sys.argv;sys.argv=sys.argv[:1]
import nun,layer
from nun import K
sys.argv=sv
POSE={
 'r6a':(dict(a=0.9,b=1.12,tipL=40,tipR=40,ew=1.45,eh=1.45,lx=-0.6,ly=-0.8,dy=-120,ds=1.15,oy=-30,rot=-8),780,1460,0.42),
 'r6m':(dict(lx=0.6,ly=-0.9,eh=0.75,tipR=40,rot=-10,orbit=1),820,1450,0.40),
 'r5a':(dict(a=1.08,b=0.92,cres=1,tipL=30,tipR=30,rot=-10,lx=0.3,dy=-50),540,1470,0.50),
 'r5n':(dict(eh=0.38,ew=1.1,lx=-0.5,ly=-0.9,tipL=34,tipR=6,rot=8,dy=-20),790,1430,0.38),
}
for r in R:
    e,cx,cy,sc=POSE[r];nun.keys=[K(0,**e),K(5,**e)]
    fr=np.asarray(Image.open(D+r+"_bg.png").convert("RGB"),float)
    layer.composite(fr,nun.params(1.0),1.0,1.0,cx,cy,sc,glow_k=0.9)
    Image.fromarray(np.clip(fr,0,255).astype(np.uint8)).save(D+r+"_cover.png");print(r)
