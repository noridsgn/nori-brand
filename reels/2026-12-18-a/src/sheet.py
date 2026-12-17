import sys,glob
from PIL import Image
t=sys.argv[1].split(',');n=int(sys.argv[2]);w=int(sys.argv[3]) if len(sys.argv)>3 else 360
I=[Image.open(f'stills/t{float(x):g}.jpg').resize((w,w*16//9)) for x in t];S=Image.new('RGB',(w*n,(w*16//9)*-(-len(I)//n)))
for i,x in enumerate(I):S.paste(x,((i%n)*w,(i//n)*(w*16//9)))
S.save('/tmp/s.jpg',quality=88)
