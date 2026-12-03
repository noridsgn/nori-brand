# renders the 4 covers of 2–3 Dec 2026: HTML background + the «ن» (pose and spot differ on each)
import sys, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/nori-brand/reels/'; D=['2026-12-02-n','2026-12-03-n','2026-12-02-a','2026-12-03-a']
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
 # disgusted squint, bottom-right, looking up-left at the muddy card
 '2026-12-02-n': (dict(eh=0.36, ew=1.1, anger=0.4, lx=-0.6, ly=-0.8, tipL=44, tipR=8, rot=8), 820, 1430, 0.40),
 # shocked, bottom-left, staring up-right at the harsh pure black
 '2026-12-03-n': (dict(a=0.9, b=1.12, tipL=40, tipR=40, ew=1.45, eh=1.45, lx=0.6, ly=-0.8, dy=-110, ds=1.15, oy=-30, rot=-8), 260, 1450, 0.40),
 # laughing at the heavy shadow, centre, bigger
 '2026-12-02-a': (dict(a=1.08, b=0.92, cres=1, tipL=30, tipR=30, rot=-10, lx=0.4, dy=-40), 540, 1480, 0.48),
 # happy (green-free) arms up under the three tidy cards, left of centre
 '2026-12-03-a': (dict(cres=1, tipL=52, tipR=52, ds=1.2, dy=-30, rot=6, lx=0.2), 380, 1460, 0.38),
}
for d in D:
    e, cx, cy, sc = POSE[d]
    nun.keys=[K(0,**e),K(5,**e)]
    fr=np.asarray(Image.open(R+d+"/src/cover_bg.png").convert("RGB"),float)
    layer.composite(fr,nun.params(1.0),1.0,1.0,cx,cy,sc,glow_k=0.9)
    Image.fromarray(np.clip(fr,0,255).astype(np.uint8)).save(R+d+"/cover.png"); print(d)
