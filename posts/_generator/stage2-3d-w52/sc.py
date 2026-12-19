# scenes for the 20–26 Dec carousels. args: W H SPP mode out
from bl import *
W,H,SPP=[int(x) for x in sys.argv[1:4]];mode=sys.argv[4];out=sys.argv[5]
reset(W,H,SPP);world(.003)
TX=os.path.abspath('tex')+'/'
def imat(nm,img,rough=.6,coat=0,proj=None,scale=1.0):
    m=mat(nm,(1,1,1),rough,coat=coat);n=m.node_tree;im=n.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(TX+img)
    if proj:
        tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,scale,scale);n.links.new(tc.outputs['Object'],mp.inputs[0]);n.links.new(mp.outputs[0],im.inputs[0]);im.projection='BOX';im.projection_blend=.05;im.extension='REPEAT'
    n.links.new(im.outputs[0],bs(m).inputs['Base Color']);return m
def kr(nm,c=(.46,.27,.13)):
    m=mat(nm,c,.85);n=m.node_tree;t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=150;t.inputs['Detail'].default_value=12;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(c[0]*.86,c[1]*.85,c[2]*.82,1);r.color_ramp.elements[1].color=(c[0]*1.1,c[1]*1.1,c[2]*1.1,1);n.links.new(t.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],bs(m).inputs['Base Color'])
    b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.01;n.links.new(t.outputs[0],b.inputs['Height']);n.links.new(b.outputs[0],bs(m).inputs['Normal']);return m
def plane(nm,w,h,m,loc=(0,0,0),rot=(0,0,0),flip=False):
    o=mesh(nm,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m);u=o.data.uv_layers.new()
    for l in o.data.loops:u.data[l.index].uv=[(1,0),(0,0),(0,1),(1,1)][l.vertex_index] if flip else [(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
    o.location=loc;o.rotation_euler=rot;return o
def room(base=(.012,.011,.01)):
    mesh('fl',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[(0,1,2,3)],mat('fl',base,.35,coat=.15));mesh('w',[(-40,7,-1),(40,7,-1),(40,7,40),(-40,7,40)],[(0,1,2,3)],mat('wall',base,.95))
w=(1,.93,.82)
def bag(kind,x=0,rz=0):
    body={'coat':mat('bc',(.92,.91,.89),.3,coat=.9),'unc':mat('bu',(.86,.81,.72),.9),'kraft':kr('bk')}[kind]
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
    a=box((0,0,1.04),(1.6,.9,2.08),body,.03);t=box((0,0,2.2),(1.5,.32,.3),body,.05);s=box((0,0,2.36),(1.55,.06,.06),mat('tie',(.7,.68,.64),.3,1),.02)
    f=plane('lab',1.6,2.08,imat('lab'+kind,'bag_'+kind+'.png',{'coat':.22,'unc':.9,'kraft':.88}[kind],coat={'coat':1,'unc':0,'kraft':0}[kind]),(0,-.452,1.04))
    for o in(a,t,s,f):o.parent=e
    e.location=(x,0,0);e.rotation_euler=(0,0,math.radians(rz));return e
if mode=='bags':
    room();bag('coat',-1.95,8);bag('unc',0,0);bag('kraft',1.95,-8)
    area((-5,-6,6),(0,0,1.2),3,900,w,5);area((6,3,3.5),(0,0,1.4),1,380,(1,.68,.34),5);glow((0,6.8,2.2),(0,0,2),11,6,(1,.62,.25),(.3,.1,.02),1.6,2)
    cam((0,-12.5,3.2),(0,0,1.25),50,8,(0,-.5,1.2))
elif mode in('coat','unc','kraft'):
    room();bag(mode,0,-18)
    if mode=='coat':area((-3.2,-4.5,3.2),(0,0,1.2),.9,240,w,5);area((4,-2,2.5),(0,0,1.2),2.5,50,w);glow((0,6.8,2.2),(0,0,2),9,6,(1,.62,.25),(.3,.1,.02),1.2,2)
    else:area((-5,-5,5),(0,0,1.2),3,620,w,5);area((5,2.5,3.4),(0,0,1.4),.8,300,(1,.68,.34),5);glow((0,6.8,2.2),(0,0,2),9,6,(1,.62,.25),(.3,.1,.02),1.2,2)
    cam((0,-8.6,2.6),(0,0,1.15),55,6,(0,-.5,1.3))
elif mode=='card':
    room();c=box((0,0,.03),(3.0,2.14,.04),mat('cd',(.95,.9,.83),.7),.005);p=plane('cp',3.0,2.14,imat('cp','card.png',.7),(0,0,.052),(math.radians(90),0,0),True)
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);c.parent=e;p.parent=e;e.rotation_euler=(0,0,math.radians(-8))
    area((-3,-3,5),(0,0,0),2.5,500,w,4);area((4,2,3),(0,0,0),1,120,(1,.7,.4),4);cam((0,-3.4,7.2),(0,0,0),50,4,(0,0,0))
elif mode=='sheets':
    room()
    for y,img,rz in((1.75,'grid.png',3),(-1.75,'offset.png',-2)):
        o=plane('s'+img,3.1,3.1,imat('s'+img,img,.8),(0,y,.01),(math.radians(90),0,math.radians(rz)),True)
    area((-3,-3,6),(0,0,0),3,700,w,4);area((5,3,3),(0,0,0),1,140,(1,.7,.4),4);cam((0,-.01,13.2),(0,0,0),50)
elif mode in('box','boxbag'):
    room();pm=imat('pb','offset.png',.55,proj=True,scale=.55);rib=mat('rib',(.93,.88,.8),.45,sheen=.5)
    bx=-1.1 if mode=='boxbag' else 0
    b=box((bx,0,.85),(2.2,2.2,1.7),pm,.02);l=box((bx,0,1.72),(2.3,2.3,.32),pm,.02)
    box((bx,0,.87),(2.32,.16,1.78),rib,.01);box((bx,0,.87),(.16,2.32,1.78),rib,.01)
    for o in bpy.data.objects:
        if o.name.startswith('box') and o.data.materials and o.data.materials[0]==pm:o.rotation_euler=(0,0,0)
    if mode=='boxbag':
        sm=imat('ps','offset.png',.75,proj=True,scale=1.3)
        g=box((1.5,.3,1.3),(1.5,.8,2.6),sm,.02)
        for s in(-.4,.4):lathe([(.03,0),(.03,.01)],None) if False else None
        h=bpy.data.curves.new('h','CURVE');h.dimensions='3D';h.bevel_depth=.025;sp=h.splines.new('BEZIER');sp.bezier_points.add(2)
        for i,(x,z) in enumerate(((1.1,2.55),(1.5,3.15),(1.9,2.55))):pt=sp.bezier_points[i];pt.co=(x,-.1,z);pt.handle_left_type=pt.handle_right_type='AUTO'
        ho=bpy.data.objects.new('h',h);bpy.context.collection.objects.link(ho);h.materials.append(rib)
        cam((0,-11,4.2),(0,0,1.3),50,7,(0,-.4,1.3))
    else:cam((0,-10,4.6),(0,0,1.0),55,7,(0,-1,1.1))
    for o in bpy.data.objects:
        if o.type=='MESH' and o.name.startswith('box'):pass
    area((-5,-5,6),(0,0,1.2),3,800,w,5);area((5,2.5,3.4),(0,0,1.4),.8,320,(1,.68,.34),5);glow((0,6.8,2.2),(0,0,2),11,6,(1,.55,.3),(.3,.08,.04),1.4,2)
elif mode.startswith('can'):
    room();al=mat('al',(.85,.86,.88),.22,1)
    lathe([(0,0),(.82,0),(.92,.06),(.99,.22),(1,.3),(1,2.55),(.95,2.72),(.84,2.82),(.84,2.86),(.78,2.86),(.76,2.8),(0,2.8)],al)
    lm=imat('lab','can_bad.png' if mode in('can_bad','can_side') else 'can_good.png',.35,coat=.8);N=128;v=[];f=[];uv=[]
    for i in range(N+1):
        a=-math.pi/2+(i/N-.5)*2*math.pi
        for k,z in enumerate((.32,2.53)):v.append((1.004*math.cos(a),1.004*math.sin(a),z));uv.append((i/N,k))
    for i in range(N):f.append((2*i,2*i+2,2*i+3,2*i+1))
    o=mesh('label',v,f,lm,smooth=True);u=o.data.uv_layers.new()
    for l in o.data.loops:u.data[l.index].uv=uv[l.vertex_index]
    rz={'can_back':180,'can_good':-8,'can_bad':0,'can_side':38}[mode]
    for ob in bpy.data.objects:
        if ob.type=='MESH' and ob.name in('lathe','label'):ob.rotation_euler=(0,0,math.radians(rz))
    area((-4.4,-3,3.4),(0,0,1.4),.9,360,w,5);area((4,-1.5,3),(0,0,1.4),.6,200,(1,.8,.6),5);area((0,-7,2.5),(0,0,1.3),3,40,w);glow((0,6.4,1.8),(0,0,1.6),8,6,(1,.62,.25),(.3,.1,.02),1.6,2)
    cam((0,-9.2,2.3),(0,0,1.45),58,5,(0,-1,1.4))
for o in bpy.data.objects:
    if o.type=='LIGHT':o.visible_transmission=False
render(out)
