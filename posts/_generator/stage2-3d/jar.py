# برطمان عسل «سدر»: same jar, different light. mode: front side back top hero
from bl import *
import time
W,H,SPP=[int(x) for x in sys.argv[1:4]];mode=sys.argv[4];out=sys.argv[5];t0=time.time()
reset(W,H,SPP);bright=mode=='front'
glass=mat('glass',(1,1,1),.0,trans=1,ior=1.47);honey=mat('honey',(1,.50,.06),.0,trans=1,ior=1.49)
R=1.0;HT=2.05
def prof(r,h,b=.16,neck=.8):
    p=[(0,0),(r-b,0)]
    for i in range(1,9):a=math.pi/2*i/8;p.append((r-b+b*math.sin(a),b-b*math.cos(a)))
    p.append((r,h-.32))
    for i in range(1,9):a=math.pi/2*i/8;p.append((r-(r-neck)*(1-math.cos(a)),h-.32+.3*math.sin(a)))
    return p
p=prof(R,HT);ins=[(max(0,r-.07),max(.09,z)) for r,z in p]
lathe(p+[(.8,HT+.22),(.73,HT+.22)]+[(r,z) for r,z in reversed(ins)],glass)
hp=[(max(0,r-.075),max(.095,z)) for r,z in p if z<HT-.2];hp+=[(hp[-1][0],HT-.2),(0,HT-.2)];lathe(hp,honey)
lid=mat('lid',(.012,.012,.013),.3,.0,coat=.6);gold=mat('gold',(.83,.55,.16),.18,1)
lathe([(0,HT+.56),(.86,HT+.56),(.91,HT+.51),(.91,HT+.08),(.88,HT+.05),(.0,HT+.05)],lid);lathe([(.9,HT+.1),(.925,HT+.1),(.925,HT+.17),(.9,HT+.17)],gold,96,True)
# wrapped paper label
lb=mat('lb',(1,1,1),.65);n=lb.node_tree;im=n.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.abspath('tex/label.png'));n.links.new(im.outputs[0],bs(lb).inputs['Base Color'])
N=64;A=1.12;v=[];f=[];uv=[]
for i in range(N+1):
    a=-math.pi/2+(i/N-.5)*2*A
    for k,z in enumerate((.42,1.5)):v.append((1.012*math.cos(a),1.012*math.sin(a),z));uv.append((i/N,k))
for i in range(N):f.append((2*i,2*i+2,2*i+3,2*i+1))
o=mesh('label',v,f,lb,smooth=True);u=o.data.uv_layers.new()
for l in o.data.loops:u.data[l.index].uv=uv[l.vertex_index]
so=o.modifiers.new('s','SOLIDIFY');so.thickness=.01
base=(.55,.54,.52) if bright else (.013,.012,.011)
fl=mat('fl',base,.5 if bright else .3);mesh('fl',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[(0,1,2,3)],fl)
mesh('w',[(-40,7,-1),(40,7,-1),(40,7,40),(-40,7,40)],[(0,1,2,3)],mat('wall',base,.95))
w=(1,.93,.82)
if mode=='front':world(.35);area((0,-9,3.2),(0,0,1.2),1.2,900);
elif mode=='side':world(.006);o=area((-4.8,-1.2,2.2),(0,0,1.3),1.3,420,w,5);area((-6,5,4),(-3,7,2.5),2,60,(1,.7,.4));area((5,-5,2),(0,0,1),3,16,w)
elif mode=='back':world(.004);glow((0,5.6,1.5),(0,0,1.5),8,6.4,(1,.62,.22),(.5,.12,.01),4.6,2.2);area((-3.4,2.6,2.4),(0,0,1.4),.35,120,w,5);area((3.4,2.6,2.4),(0,0,1.4),.35,120,w,5);area((0,-7,2),(0,0,1),3,42,w)
elif mode=='top':world(.005);area((0,.5,6.6),(0,0,1),3.2,620,w);area((0,-7,1.6),(0,0,1),3,40,w);glow((0,6.4,3.4),(0,0,3),8,5,(1,.6,.25),(.3,.1,.02),.5)
else:world(.004);glow((.9,5.6,1.5),(.4,0,1.5),7.4,6.2,(1,.60,.20),(.5,.12,.01),4.2,2.3);area((-4.4,-.8,2.6),(0,0,1.3),.8,230,w,5);area((3.6,2.0,2.6),(0,0,1.4),.4,170,(1,.82,.55),5);area((0,-7,2.6),(0,0,1.1),2,34,w)
z=float(sys.argv[6]) if len(sys.argv)>6 else 2.0
cam((0,-11.5,2.0),(0,0,z),62,4.5,(0,-1,1.2))

for o in bpy.data.objects:
    if o.type=='LIGHT':o.visible_transmission=False
render(out);print('sec',time.time()-t0)
