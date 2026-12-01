import sys, os, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/nori-brand/reels/'; D=['2026-12-01-n','2026-11-30-a','2026-11-30-n','2026-12-01-a']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport={"width":1080,"height":1920})
    for d in D:
        pg.goto("file://"+R+d+"/src/cover.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        pg.screenshot(path=R+d+"/src/cover_bg.png")
    b.close()
sys.path.insert(0,'/home/claude/nori-brand/characters/nun/src'); sv=sys.argv; sys.argv=sys.argv[:1]
import nun, layer
from nun import K
sys.argv=sv
POSE={
 # thinking: bottom-left, tilted, eyes up-right at the play tiles, right tip on the chin
 '2026-12-01-n': (dict(lx=0.6, ly=-0.9, eh=0.75, tipR=40, rot=-10, orbit=1), 290, 1440, 0.40),
 # shocked: bottom-right, tall, big eyes up-left at the split letters, dot jumped
 '2026-11-30-a': (dict(a=0.9, b=1.12, tipL=40, tipR=40, ew=1.45, eh=1.45, lx=-0.5, ly=-0.8, dy=-120, ds=1.15, oy=-30, rot=8), 800, 1440, 0.42),
 # happy: centre, bigger, leaning toward the round card, crescent eyes
 '2026-11-30-n': (dict(a=1.08, b=0.92, cres=1, tipL=30, tipR=30, rot=12, lx=-0.4, dy=-50), 560, 1470, 0.54),
 # squinting: peeking right under the menus, narrow eyes looking up at the fancy one
 '2026-12-01-a': (dict(eh=0.38, ew=1.1, lx=0.5, ly=-0.9, tipL=6, tipR=34, rot=-6, dy=-20), 620, 1380, 0.36),
}
for d in D:
    e, cx, cy, sc = POSE[d]
    nun.keys=[K(0,**e),K(5,**e)]
    fr=np.asarray(Image.open(R+d+"/src/cover_bg.png").convert("RGB"),float)
    layer.composite(fr,nun.params(1.0),1.0,1.0,cx,cy,sc,glow_k=0.9)
    Image.fromarray(np.clip(fr,0,255).astype(np.uint8)).save(R+d+"/cover.png"); print(d)
