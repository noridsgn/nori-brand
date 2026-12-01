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
e=dict(cres=1,tipL=40,tipR=40,ly=-0.6,lx=0.1,dy=-40,ds=1.15)
nun.keys=[K(0,**e),K(5,**e)]
for d in D:
    fr=np.asarray(Image.open(R+d+"/src/cover_bg.png").convert("RGB"),float)
    layer.composite(fr,nun.params(1.0),1.0,1.0,540,1452,0.46,glow_k=0.9)
    Image.fromarray(np.clip(fr,0,255).astype(np.uint8)).save(R+d+"/cover.png"); print(d)
