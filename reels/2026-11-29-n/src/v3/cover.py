# cover-v3 = cover.html + the thumb-sized ن next to the lonely word, poking it
import sys, numpy as np
from PIL import Image
sys.path.insert(0, "../../../../characters/nun/src"); _a = sys.argv; sys.argv = sys.argv[:1]
import nun, layer; sys.argv = _a
from nun import RED
p = dict(nun.base); p.update(anger=1, tint=RED, tipR=58, rot=-8, ly=-0.6, eh=0.9, lx=-0.9)
fr = np.asarray(Image.open("cover-base.png").convert("RGB"), float)
layer.composite(fr, p, 0.4, 1.0, 905, 712, 0.3, glow_k=0.7)
Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save("../../cover-v3.png")
