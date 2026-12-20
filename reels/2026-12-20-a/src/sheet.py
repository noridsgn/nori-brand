import sys,glob
from PIL import Image
fs=sys.argv[2:];w=int(sys.argv[1].split(':')[1]) if ':' in sys.argv[1] else 270
ims=[Image.open(f) for f in fs];t=[i.resize((w,int(i.height*w/i.width))) for i in ims]
s=Image.new('RGB',(w*len(t),t[0].height));[s.paste(i,(k*w,0)) for k,i in enumerate(t)];s.save(sys.argv[1].split(':')[0])
