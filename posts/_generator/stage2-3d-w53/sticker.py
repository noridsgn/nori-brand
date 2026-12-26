# Carousel U «ستيكرك ينقص غلط؟» — die-cut sticker scenes (fictional coffee cart «مُرّ»)
# usage: python3 sticker.py W H SPP MODE OUT     MODE: hook | join | spike | sheet
import sys,math
import numpy as np,cv2
from bl import *
W,H,SPP,MODE,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
s=reset(W,H,SPP)
PX=1680;SC=3.4/PX
def sticker(kind,loc,rz=0,scale=1.0,th=.012,lift=0):
    m=cv2.imread(f'cut_{kind}.png',0);cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    tm=bpy.data.materials.new('st_'+kind);tm.use_nodes=True;t=tm.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.25;b.inputs['Coat Roughness'].default_value=.35
    i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(f'tex_{kind}.png'));t.links.new(i.outputs[0],b.inputs['Base Color'])
    side=mat('edge',(.9,.9,.88),.6)
    objs=[]
    for c in cs:
        c=cv2.approxPolyDP(c,1.2,True)[:,0,:]
        if len(c)<3:continue
        n=len(c);top=[((x-PX/2)*SC,(PX/2-y)*SC,th) for x,y in c];bot=[(x,y,0) for x,y,_ in top]
        v=top+bot;f=[tuple(range(n))[::-1] if False else tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]
        d=bpy.data.meshes.new('st');d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new('st',d);bpy.context.collection.objects.link(o)
        d.materials.append(tm);d.materials.append(side)
        for k,p in enumerate(d.polygons):p.material_index=0 if k<2 else 1
        u=d.uv_layers.new()
        for l in d.loops:
            x,y,z=v[l.vertex_index];u.data[l.index].uv=(x/(PX*SC)+.5,y/(PX*SC)+.5)
        # make normals consistent (top face up)
        import bmesh
        bm=bmesh.new();bm.from_mesh(d);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(d);bm.free()
        o.location=loc;o.rotation_euler=(0,0,math.radians(rz));o.scale=(scale,scale,1);objs.append(o)
    return objs
def lid(col=(.075,.077,.085)):
    m=mat('alu',col,.38,metal=.85);t=m.node_tree;N=t.nodes;L=t.links.new;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=400;n.inputs['Detail'].default_value=2
    mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,40,1);L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],n.inputs['Vector'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.05;L(n.outputs[0],b.inputs['Height']);L(b.outputs[0],bs(m).inputs['Normal'])
    return box((0,0,-.1),(30,30,.2),m,0,1)
def table(col=(.020,.024,.022)):
    m=mat('felt',col,.9);t=m.node_tree;N=t.nodes;L=t.links.new;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=90;n.inputs['Detail'].default_value=10;L(tc.outputs['Object'],n.inputs['Vector'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.2;L(n.outputs[0],b.inputs['Height']);L(b.outputs[0],bs(m).inputs['Normal'])
    return box((0,0,-.1),(40,40,.2),m,0,1)
def light(k=1):
    area((-5,-4,7),(0,0,0),5,700*k,(1,.95,.9));area((6,3,5),(0,0,0),3,260*k,(.85,.9,1));area((0,-9,2.5),(0,0,0),6,120*k,(1,.95,.9))
if MODE=='hook':
    lid();sticker('spiky',(0,.2,0),-8,1.55);light()
    c=cam((0,-6.4,6.0),(0,.1,0),50);c.data.shift_y=.10
if MODE=='join':
    table();sticker('pieces',(-1.25,.1,0),6,1.0);sticker('good',(1.3,.1,0),-6,1.0);light()
    c=cam((0,-6.4,7.4),(0,.1,0),44);c.data.shift_y=.10
if MODE=='spike':
    lid();sticker('spiky',(-.95,-.5,0),10,1.05);sticker('good',(1.05,1.15,0),-12,1.05);light()
    c=cam((-.2,-6.2,5.2),(0,.25,0),50,fstop=5.6,focus=(-.6,-.3,0));c.data.shift_y=.12
if MODE=='sheet':
    table((.020,.022,.024))
    pm=mat('backing',(.80,.80,.78),.55);box((0,0,.003),(3.2,3.9,.006),pm,.003,2)
    sticker('good',(0,0,.006),0,.86,th=.006);light(.9)
    cd=bpy.data.cameras.new('c');cd.type='ORTHO';cd.ortho_scale=4.4;cd.sensor_fit='VERTICAL';co=bpy.data.objects.new('c',cd);bpy.context.collection.objects.link(co);co.location=(0,0,10);co.rotation_euler=(0,0,0);s.camera=co
    open(OUT+'.map','w').write(f'{cd.ortho_scale} {.86}')
render(OUT)
