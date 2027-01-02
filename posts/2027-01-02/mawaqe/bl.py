import bpy,math,sys,os
from mathutils import Vector
def reset(w=1080,h=1440,spp=96):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    c.use_denoising=True
    try:c.denoiser='OPENIMAGEDENOISE'
    except Exception as e:print(e)
    c.max_bounces=10;c.transmission_bounces=10;c.glossy_bounces=5;c.diffuse_bounces=3;c.caustics_refractive=False;c.caustics_reflective=False;c.sample_clamp_indirect=6
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.image_settings.file_format='PNG'
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;world(.0)
    return s
def world(v,col=(1,1,1)):
    n=bpy.context.scene.world.node_tree.nodes.get('Background')
    if not n:
        t=bpy.context.scene.world.node_tree;n=t.nodes.new('ShaderNodeBackground');o=t.nodes.new('ShaderNodeOutputWorld');t.links.new(n.outputs[0],o.inputs[0]);n.name='Background'
    n.inputs[0].default_value=(*col,1);n.inputs[1].default_value=v
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,trans=0,ior=1.5,coat=0,emit=None,es=0,sheen=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    I=b.inputs;I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Transmission Weight'].default_value=trans;I['IOR'].default_value=ior;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.05
    if emit:I['Emission Color'].default_value=(*emit,1);I['Emission Strength'].default_value=es
    m['b']=b.name;return m
def bs(m):return m.node_tree.nodes[m['b']]
def area(loc,target,size,power,col=(1,1,1),sy=None,vis=True):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=col;l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
    return o
def cam(loc,target,lens=70,fstop=None,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=32;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if fstop:c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=(Vector(focus or target)-Vector(loc)).length
    return o
def mesh(name,v,f,m,smooth=False,bevel=0,seg=3,sub=0):
    d=bpy.data.meshes.new(name);d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o)
    if m:d.materials.append(m)
    if smooth:
        for p in d.polygons:p.use_smooth=True
    if bevel:
        b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=seg;b.limit_method='ANGLE';b.harden_normals=False
        for p in d.polygons:p.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
def box(c,s,m,bevel=.02,seg=3):
    x,y,z=[a/2 for a in s];v=[(c[0]+i*x,c[1]+j*y,c[2]+k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    return mesh('box',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,bevel=bevel,seg=seg)
def lathe(prof,m,n=96,close=False):
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in prof:v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(n):
        j=(i+1)%n
        for q in range(k if close else k-1):
            p=(q+1)%k;f.append((i*k+q,j*k+q,j*k+p,i*k+p))
    return mesh('lathe',v,f,m,smooth=True)
def render(p,spp=None):
    s=bpy.context.scene
    if spp:s.cycles.samples=spp
    s.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)

def glow(loc,target,w,h,c0,c1,power,pw=1.6,cam=True,r=.5):
    """soft radial glowing backdrop (emission gradient), refracted by glass in front of it"""
    m=bpy.data.materials.new('glow');m.use_nodes=True;n=m.node_tree;n.nodes.clear();L=n.links.new
    tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(-1,-1,0);mp.inputs['Scale'].default_value=(2,2,1);L(tc.outputs['UV'],mp.inputs[0])
    g=n.nodes.new('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';L(mp.outputs[0],g.inputs[0]);p=n.nodes.new('ShaderNodeMath');p.operation='POWER';L(g.outputs[1],p.inputs[0]);p.inputs[1].default_value=pw
    rp=n.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(*c1,1);rp.color_ramp.elements[1].color=(*c0,1);L(p.outputs[0],rp.inputs[0])
    e=n.nodes.new('ShaderNodeEmission');L(rp.outputs[0],e.inputs[0]);mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';L(p.outputs[0],mu.inputs[0]);mu.inputs[1].default_value=power;L(mu.outputs[0],e.inputs[1]);o=n.nodes.new('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0])
    q=mesh('glow',[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],m);u=q.data.uv_layers.new()
    for i,l in enumerate(q.data.loops):u.data[i].uv=[(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
    q.location=loc;q.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('Z','Y').to_euler();q.visible_camera=cam;return q
