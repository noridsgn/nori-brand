import sys,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
D='/home/claude/work/covers/'
R=__import__('sys').argv[1:] or ['c1','c2','c3']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={"width":1080,"height":1920})
    for r in R:
        pg.goto("file://"+D+r+".html");pg.evaluate("document.fonts.ready");pg.wait_for_timeout(700);pg.screenshot(path=D+r+"_bg.png")
    b.close()
sys.path.insert(0,'/home/claude/nori-brand/characters/nun/src');sv=sys.argv;sys.argv=sys.argv[:1]
import nun,layer
from nun import K
sys.argv=sv
POSE={  # different pose + place on each cover, always whole
 'c1':(dict(eh=0.35,anger=0.5,tipL=50,tipR=50,ly=-0.3,rot=8,lx=0.4),800,1500,0.40),        # squinting at the blurry post
 'c2':(dict(lx=0.6,ly=-0.6,eh=1.1,tipR=44,rot=-8,cres=0),250,1440,0.40),                   # looking up-right at the phone
 'c3':(dict(a=0.9,b=1.12,tipL=40,tipR=40,ew=1.45,eh=1.45,ly=-0.8,dy=-120,ds=1.15,oy=-30),540,1470,0.44),  # frozen, shocked
}
for r in R:
    e,cx,cy,sc=POSE[r];nun.keys=[K(0,**e),K(5,**e)]
    fr=np.asarray(Image.open(D+r+"_bg.png").convert("RGB"),float)
    layer.composite(fr,nun.params(1.0),1.0,1.0,cx,cy,sc,glow_k=0.9)
    Image.fromarray(np.clip(fr,0,255).astype(np.uint8)).save(D+r+"_cover.png");print(r)
