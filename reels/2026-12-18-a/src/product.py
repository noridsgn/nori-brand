# product photo for the fictional stationery brand «ورقتين»: the SAME notebook, two grounds.
# python3 product.py W H SPP grey|blue out.png
from bl import *
import time
W,H,SPP=[int(x) for x in sys.argv[1:4]];mode,out=sys.argv[4:6];CV=len(sys.argv)>6;t0=time.time()
reset(W,H,SPP)
BLUE=(.012,.045,.50)
g=(.42,.405,.385) if mode=='grey' else (.010,.050,.50)
gm=mat('ground',g,.82)
nt=gm.node_tree;nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=900;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.06;nt.links.new(nz.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],bs(gm).inputs['Normal'])
mesh('fl',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[(0,1,2,3)],gm)
def coverMat():
    m=mat('cover',(.83,.79,.71),.62);nt=m.node_tree;b=bs(m)
    v=nt.nodes.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=420;v.inputs['Detail'].default_value=6;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;nt.links.new(v.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal']);return m
def book(x,y,z,rot,logo=True):
    r=bpy.data.objects.new('book',None);bpy.context.collection.objects.link(r);P=[]
    c=coverMat();pg=mat('pages',(.86,.82,.73),.8);el=mat('el',BLUE,.55)
    P.append(box((0,0,.05),(3,4.2,.08),c,.03,4));P.append(box((0.03,0,.24),(2.88,4.06,.32),pg,.015,2));P.append(box((0,0,.43),(3,4.2,.08),c,.03,4));P.append(box((1.46,0,.24),(.08,4.2,.44),c,.035,4))
    P.append(box((-1.18,0,.24),(.13,4.23,.50),el,.02,3))
    P.append(box((.55,-2.25,.2),(.16,.7,.015),el,.004,2))     # ribbon
    if logo:
        m=bpy.data.materials.new('logo');m.use_nodes=True;n=m.node_tree;b=next(q for q in n.nodes if q.type=='BSDF_PRINCIPLED');im=n.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.abspath('img/logo.png'));b.inputs['Roughness'].default_value=.35;n.links.new(im.outputs[0],b.inputs['Base Color']);n.links.new(im.outputs[1],b.inputs['Alpha'])
        s=.95;q=mesh('lg',[(-s,-s,.4745),(s,-s,.4745),(s,s,.4745),(-s,s,.4745)],[(0,1,2,3)],m);u=q.data.uv_layers.new()
        for i,l in enumerate(q.data.loops):u.data[i].uv=[(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
        q.location=(.12,.1,0);P.append(q)
    for p in P:p.parent=r
    r.location=(x,y,z);r.rotation_euler=(0,0,math.radians(rot));return r
book(0,0,0,0 if CV else 12)
# pencil: hexagonal, blue, sharpened
def pencil(x,y,rot):
    r=bpy.data.objects.new('pen',None);bpy.context.collection.objects.link(r)
    P=[lathe([(0,0),(.105,0),(.105,3.2),(.1,3.22)],mat('pb',BLUE,.28,coat=.6),6),lathe([(.1,3.2),(.035,3.58)],mat('wd',(.66,.42,.22),.7),48),lathe([(.036,3.575),(0,3.7)],mat('gr',(.03,.03,.035),.4),24),lathe([(.112,-.02),(.112,-.3),(.108,-.3)],mat('fe',(.85,.8,.7),.25,1),48),lathe([(.1,-.28),(.1,-.52),(.07,-.56),(0,-.56)],mat('er',(.80,.76,.68),.8),48)]
    for q in P[:1]:
        for f in q.data.polygons:f.use_smooth=False
    for p in P:p.parent=r
    r.rotation_euler=(math.radians(90),0,math.radians(rot));r.location=(x,y,.105);return r
pencil(2.55,-1.55,180 if CV else 168)
world(.42,(.92,.95,1));sun=bpy.data.lights.new('s','SUN');sun.energy=3.7;sun.angle=.03;sun.color=(1,.94,.84);so=bpy.data.objects.new('s',sun);bpy.context.collection.objects.link(so);so.rotation_euler=(Vector((0,0,0))-Vector((-5,3.4,5.2))).to_track_quat('-Z','Y').to_euler()
bpy.context.scene.view_settings.view_transform='Standard';bpy.context.scene.view_settings.look='None';bpy.context.scene.view_settings.exposure=-.35
cam((.12,.36,13),(.12,.361,0),50) if CV else cam((.35,-4.6,17),(.35,1.55,0),50)
render(out);print('sec',time.time()-t0)
