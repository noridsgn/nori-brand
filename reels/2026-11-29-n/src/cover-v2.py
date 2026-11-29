# cover.png = cover.html + the ن sitting on the empty line next to the lonely word, looking at it (sad)
import sys, os, numpy as np
from PIL import Image
sys.path.insert(0, "../../../characters/nun/src"); _a = sys.argv; sys.argv = sys.argv[:1]
import nun, layer; sys.argv = _a
p = dict(nun.base); p.update(lx=0.8, ly=-0.3, eh=0.72, tipL=10, tipR=34, rot=-6)
fr = np.asarray(Image.open("cover-base-v2.png").convert("RGB"), float)
layer.composite(fr, p, 0.4, 1.0, 400, 1010, 0.62, glow_k=0.8)
Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(sys.argv[1])
