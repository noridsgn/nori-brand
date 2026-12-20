# real glass for the «العدسة» cover: a path-traced solid lens standing in front of the poster wall.
# python3 glass.py wall.png out.png [thickness] [gap]   (1 unit = lens radius = 300 px)
from bl import *
import cv2,numpy as np
src,out=sys.argv[1:3];TH=float(sys.argv[3]) if len(sys.argv)>3 else .46;GAP=float(sys.argv[4]) if len(sys.argv)>4 else .62
SPP=int(sys.argv[5]) if len(sys.argv)>5 else 48;PX=int(sys.argv[6]) if len(sys.argv)>6 else 700
def go(ior,p):
    s=reset(PX,PX,SPP);s.view_settings.view_transform='Standard';s.view_settings.look='None';s.cycles.transmission_bounces=12;s.cycles.use_denoising=True;s.cycles.sample_clamp_indirect=0
    g=mat('g',(1,1,1),0,trans=1,ior=ior)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=160,radius=1);o=bpy.context.object;bpy.ops.object.shade_smooth();o.scale=(1,TH,1);o.data.materials.append(g)
    m=bpy.data.materials.new('w');m.use_nodes=True;n=m.node_tree;n.nodes.clear();im=n.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.abspath(src));im.extension='MIRROR';e=n.nodes.new('ShaderNodeEmission');q=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(im.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],q.inputs[0])
    w,h=1080/300,1920/300;z=(1020-960)/300;y=GAP
    K=9;a=mesh('wall',[(-K*w/2,y,z-K*h/2),(K*w/2,y,z-K*h/2),(K*w/2,y,z+K*h/2),(-K*w/2,y,z+K*h/2)],[(0,1,2,3)],m);u=a.data.uv_layers.new()
    for i,l in enumerate(a.data.loops):u.data[i].uv=[(.5+K*(p-.5),.5+K*(q-.5)) for p,q in((0,0),(1,0),(1,1),(0,1))][l.vertex_index]
    # studio: one tall window top-left, a thin strip right, a gold kicker from below
    area((-3.4,-2.6,3.6),(0,0,0),1.2,34,(1,.96,.9),2.8);area((4.4,-1.2,.6),(0,0,0),.22,14,(1,.95,.88),4);area((.6,-1.6,-4.2),(0,0,0),2.2,11,(1,.72,.32),.3)
    for l in bpy.data.objects:
        if l.type=='LIGHT':l.data.shape='ELLIPSE';l.visible_transmission=False;l.visible_diffuse=False
    for l in bpy.data.objects:
        if l.type=='LIGHT':l.data.shape='ELLIPSE';l.visible_transmission=False;l.visible_diffuse=False
    c=cam((0,-10,0),(0,0,0));c.data.type='ORTHO';c.data.ortho_scale=700/300
    render(p)
for k,i in(('r',1.495),('g',1.505),('b',1.518)):go(i,f'/tmp/g_{k}.png')
R,G,B=[cv2.imread(f'/tmp/g_{k}.png') for k in'rgb'];cv2.imwrite(out,np.dstack([B[...,0],G[...,1],R[...,2]]))
