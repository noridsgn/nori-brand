# candle renders for the «شمعة» poster. mode: dark (cliche AI look) | brand (terracotta, empty space on top)
from bl import *
import time
W,H,SPP=[int(x) for x in sys.argv[1:4]];mode=sys.argv[4];out=sys.argv[5];t0=time.time()
reset(W,H,SPP)
wax=mat('wax',(.93,.80,.58) if mode=='dark' else (.95,.87,.74),.45)
b=bs(wax).inputs;b['Subsurface Weight'].default_value=.6;b['Subsurface Radius'].default_value=(.9,.35,.12);b['Subsurface Scale'].default_value=.35
if mode=='dark':
    nt=wax.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);pw=nt.nodes.new('ShaderNodeMath');pw.operation='POWER';nt.links.new(sp.outputs[2],pw.inputs[0]);pw.inputs[1].default_value=1.7;nt.links.new(pw.outputs[0],b['Emission Strength']);b['Emission Color'].default_value=(1,.42,.10,1)
R=1.0;HT=1.75;obj=sys.argv[6] if len(sys.argv)>6 else 'candle'
def rnd(r,h,k=.1,n=8):
    p=[(0,0),(r-k,0)]+[(r-k+k*math.sin(math.pi/2*i/n),k-k*math.cos(math.pi/2*i/n)) for i in range(1,n+1)]
    return p+[(r-k+k*math.cos(math.pi/2*i/n),h-k+k*math.sin(math.pi/2*i/n)) for i in range(0,n+1)]
if obj=='candle':
    if mode=='dark':
        g=mat('g',(1,.88,.68),.02,trans=1,ior=1.45);o=rnd(R,HT+.35,.12);ins=[(max(0,r-.06),max(.08,z)) for r,z in rnd(R,HT+.35,.04)]
        prof=rnd(R,HT+.4,.14)[:10]+[(R,HT+.36),(R-.03,HT+.4),(R-.07,HT+.36)]+[(R-.07,.2),(R-.16,.1),(0,.1)]
        lathe(prof,g);wh=HT+.02;wr=R-.075;z0=.11
    else:
        c=mat('cer',(.90,.80,.66),.55);bs(c).inputs['Coat Weight'].default_value=.12
        prof=[(0,0),(.78,0)]
        for i in range(1,25):
            t=i/24;prof.append((.78+.26*math.sin(math.pi*.62*t),HT*t+.0))
        rr=prof[-1][0];prof+=[(rr-.03,HT+.035),(rr-.08,HT+.02),(rr-.1,HT-.1),(rr-.1,.5),(0,.5)]
        lathe(prof,c);wh=HT-.32;wr=rr-.11;z0=.55
    # wax body with a melted pool
    wp=[(0,z0),(wr-.01,z0),(wr,wh+.02),(wr-.05,wh+.01),(wr*.7,wh-.01),(wr*.45,wh-.05),(0,wh-.06)]
    lathe(wp,wax);pool=mat('pool',(1,.9,.7),.03,trans=.8,ior=1.44);lathe([(0,wh-.035),(wr*.55,wh-.035),(wr*.56,wh-.045),(0,wh-.05)],pool)
    wk=mat('wk',(.02,.015,.01),.9);lathe([(0,wh-.06),(.028,wh-.06),(.024,wh+.2),(0,wh+.21)],wk,16)
    # flame
    fm=bpy.data.materials.new('fl');fm.use_nodes=True;n=fm.node_tree;n.nodes.clear();L=n.links.new
    tc=n.nodes.new('ShaderNodeTexCoord');sx=n.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sx.inputs[0]);rp=n.nodes.new('ShaderNodeValToRGB');L(sx.outputs[2],rp.inputs[0])
    e=rp.color_ramp.elements;e[0].color=(.35,.16,.05,1);e[1].color=(1,.45,.1,1);x=e.new(.25);x.color=(1,.62,.24,1);x=e.new(.6);x.color=(1,.80,.45,1)
    em=n.nodes.new('ShaderNodeEmission');L(rp.outputs[0],em.inputs[0]);em.inputs[1].default_value=4.2 if mode=='dark' else 4.5;o=n.nodes.new('ShaderNodeOutputMaterial');L(em.outputs[0],o.inputs[0])
    fh=.95 if mode=='dark' else .8;fp=[(0,0)]+[(.15*math.sin(math.pi*min(1,(i/24)**.62))*(1-.25*i/24),fh*i/24) for i in range(1,24)]+[(0,fh)]
    f=lathe(fp,fm,32);f.location=(0,0,wh+.1)
    pl=bpy.data.lights.new('p','POINT');pl.energy=230 if mode=='dark' else 22;pl.color=(1,.6,.26);pl.shadow_soft_size=.12;po=bpy.data.objects.new('p',pl);bpy.context.collection.objects.link(po);po.location=(0,0,wh+.55)
elif obj=='cup':
    c=mat('c',(.06,.035,.025),.25,coat=.8);P=[(0,0),(.5,0),(.55,.05),(.78,.5),(.9,1.0),(.95,1.45),(.91,1.45),(.85,1.0),(.6,.3),(0,.25)];o=lathe(P,c);o.modifiers.new('s','SUBSURF').render_levels=2;lathe([(0,1.25),(.9,1.25)],mat('cf',(.09,.03,.01),.08));lathe([(0,0),(1.5,.1),(1.52,.14),(0,.04)],c).location=(0,0,-.0)
    bpy.ops.mesh.primitive_torus_add(location=(1.0,0,.85),rotation=(math.pi/2,0,0),major_radius=.33,minor_radius=.075,major_segments=64,minor_segments=24);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(c)
elif obj=='perf':
    g=mat('g',(1,.80,.5),.0,trans=1,ior=1.45);box((0,0,.95),(1.5,.7,1.9),g,.1,6);box((0,0,.8),(1.26,.46,1.3),mat('lq',(1,.5,.12),.0,trans=1,ior=1.36,emit=(1,.4,.08),es=.12),.05,4);gd=mat('gd',(.83,.55,.16),.2,1);lathe([(0,1.9),(.22,1.9),(.22,2.08),(0,2.08)],gd);box((0,0,2.4),(.72,.5,.62),mat('cp',(.012,.012,.013),.2,coat=.8),.05,4)
elif obj=='box':
    k=mat('k',(.02,.018,.017),.45,coat=.3);gd=mat('gd',(.83,.55,.16),.2,1);q=[box((0,0,.8),(1.9,1.9,1.6),k,.03),box((0,0,1.5),(2.0,2.0,.5),k,.03),box((0,0,.88),(.22,1.93,1.78),gd,.01),box((0,0,1.5),(.22,2.03,.53),gd,.01)]
    for a in(-1,1):
        bpy.ops.mesh.primitive_torus_add(location=(a*.3,-.1,1.95),rotation=(math.pi/2,a*.5,0),major_radius=.26,minor_radius=.07);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(gd)
if mode=='dark':
    wd=mat('wd',(.035,.018,.009),.28,coat=.3);mesh('fl',[(-30,-30,0),(30,-30,0),(30,9,0),(-30,9,0)],[(0,1,2,3)],wd)
    import random;random.seed(5)
    for i in range(20):
        bm=mat('bk%d'%i,emit=(1,random.uniform(.45,.7),.2),es=random.uniform(1,4));x=random.uniform(-5.2,5.2);z=random.uniform(.5,7.5)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.06,.17),location=(x,9+random.uniform(0,3),z));bpy.context.object.data.materials.append(bm)
    glow((0,12.5,2.2),(0,0,2.2),13,11,(.75,.36,.1),(.10,.035,.008),.55,1.5)
    world(.01,(1,.7,.4));area((-4,-3,3),(0,0,1),1,240,(1,.8,.55),4);area((4,2,3),(0,0,1.2),.6,120,(1,.65,.3),4)
    cam((0,-11.5,2.5),(0,0,1.95),62,2.2,(0,-1,1.2))
else:
    T=(.40,.085,.040);tm=mat('tm',T,.85);tm2=mat('tm2',(.46,.105,.05),.8)
    mesh('fl',[(-30,-30,-.6),(30,-30,-.6),(30,2.3,-.6),(-30,2.3,-.6)],[(0,1,2,3)],tm);mesh('w',[(-30,2.3,-1),(30,2.3,-1),(30,2.3,30),(-30,2.3,30)],[(0,1,2,3)],tm)
    lathe(rnd(1.75,.6,.06)+[(0,.6)],tm2,160).location=(0,0,-.6)
    # two matches-like cream spheres keep the base alive
    cr=mat('cr',(.9,.8,.66),.6)
    for x,y,r in((1.72,-1.35,.2),):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=64,ring_count=32,location=(x*.8,y*.75,r));bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(cr)
    world(.28,(1,.82,.7));sun=bpy.data.lights.new('s','SUN');sun.energy=3.6;sun.angle=.02;sun.color=(1,.88,.72);so=bpy.data.objects.new('s',sun);bpy.context.collection.objects.link(so);so.rotation_euler=(Vector((0,0,0))-Vector((-5,-5.6,3.6))).to_track_quat('-Z','Y').to_euler()
    # window frame shadow
    k=mat('k',(0,0,0),1)
    d=Vector((-5,-4.6,5.2)).normalized()
    cam((0,-13,3.3),(0,0,2.75),66,8,(0,-1,1.2))
for q in bpy.data.objects:
    if q.type=='LIGHT':q.visible_transmission=False
render(out);print('sec',time.time()-t0)
