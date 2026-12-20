# the real covers of our keyword guides, fanned on a dark floor (matte, soft wide light, no streaks)
from bl import *
W,H,SPP=[int(x) for x in sys.argv[1:4]];out=sys.argv[4];reset(W,H,SPP);world(.015)
def page(img):
    m=bpy.data.materials.new('p');m.use_nodes=True;n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(img));t.extension='EXTEND'
    n.links.new(t.outputs[0],b.inputs['Base Color']);n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.85;b.inputs['Roughness'].default_value=.75;return m
gold=mat('gold',(.78,.52,.16),.45,.9)
PW,PH=2.0,2.5
order=[4,2,1,3,5]   # left→right; the newest guide (paper) sits in the middle, in front
for k,i in enumerate(range(-2,3)):
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
    f=mesh('pg',[(-PW/2,0,0),(PW/2,0,0),(PW/2,0,PH),(-PW/2,0,PH)],[(0,1,2,3)],page(f'pg/p{order[k]}-1.png'));u=f.data.uv_layers.new()
    for j,l in enumerate(f.data.loops):u.data[j].uv=[(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
    bk=box((0,.03,PH/2),(PW+.05,.04,PH+.05),gold,.008)
    for o in(f,bk):o.parent=e
    e.location=(i*1.13,abs(i)*.72+(.0 if i else -.2),.03);e.rotation_euler=(math.radians(-5),0,math.radians(-i*16))
fl=mat('fl',(.012,.011,.010),.28,coat=.25);mesh('fl',[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],fl)
mesh('w',[(-30,9,-1),(30,9,-1),(30,9,30),(-30,9,30)],[(0,1,2,3)],mat('w',(.02,.018,.016),.9))
glow((0,8.6,2.2),(0,-12,2.2),15,9,(1,.6,.2),(0,0,0),3.2,2.0)
area((-6,-7,7),(0,0,1.2),6,520,(1,.93,.82),7);area((6,-5,5),(0,0,1.3),5,260,(1,.8,.55),6);area((0,6,4.5),(0,0,1.6),4,300,(1,.62,.28))
cam((0,-13.5,2.9),(0,0,1.25),52,7,(0,-.2,1.3))
render(out)
