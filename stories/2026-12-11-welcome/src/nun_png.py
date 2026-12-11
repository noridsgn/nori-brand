import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../characters/nun/src'))
from PIL import Image
import nun, layer
from nun import base, GOLD, GREEN, CROP
OUT=os.path.dirname(os.path.abspath(__file__))
poses={
 'laugh':dict(a=1.08,b=0.92,cres=1,bounce=0.4,tipL=30,tipR=48),
 'think':dict(lx=0.5,ly=-0.9,eh=0.75,tipR=40,rot=-5,orbit=1),
 'happy':dict(cres=1,tipL=48,tipR=48,ds=1.25,dy=-30),
}
for name,kw in poses.items():
    p=dict(base); p.update(kw); p['tint']=np.asarray(p['tint'],float)
    rgb,a,glow,tint=layer.char_layer(p,0.35,1.0)
    # opaque on black, premultiplied colour + soft glow: composite with 'screen'
    col=np.clip(rgb+glow[...,None]*tint[None,None,:]*0.35,0,255).astype(np.uint8)
    im=col
    Image.fromarray(im,'RGB').save(f'{OUT}/nun_{name}.png')
    print(name,im.shape)
