# Carousel T «لوقوك نيون؟» — neon sign scenes (fictional café «سَهَر»: a cup + a crescent)
# usage: python3 neon.py W H SPP MODE OUT     MODE: on | fill | blob | day
import sys,math
import numpy as np
from bl import *
W,H,SPP,MODE,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
s=reset(W,H,SPP);s.cycles.max_bounces=8
V=Vector
AMBER=(1.0,.56,.16)
def sweep(pts,r,m,n=20):
    P=[V(p) for p in pts];v=[];f=[];up=V((0,-1,0))
    T=[(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized() for i in range(len(P))]
    for p,t in zip(P,T):
        x=up.cross(t).normalized();y=t.cross(x)
        for k in range(n):a=2*math.pi*k/n;v.append(tuple(p+x*math.cos(a)*r+y*math.sin(a)*r))
    for i in range(len(P)-1):
        for k in range(n):j=(k+1)%n;f.append((i*n+k,i*n+j,(i+1)*n+j,(i+1)*n+k))
    # round caps
    return mesh('tube',v,f,m,smooth=True)
# ---- the mark, 2D (x,z) polylines, about 2.6 wide
def cup():
    pts=[]
    for i in range(41):  # U shape, open top
        t=i/40;a=math.pi*(1+t)
        x=.86*math.cos(a);z=.20+.98*math.sin(a) if True else 0
        pts.append((x,max(z,-1.0)))
    L=[(-.92,1.0)]+[(x,z) for x,z in pts]+[(.92,1.0)]
    # smooth the joins: resample
    return L
def handle():
    return [(.80+.42*math.sin(math.pi*t),.62-.80*t) for t in np.linspace(.0,1,30)]
def saucer():
    return [(x,-1.02-.06*(1-(x/1.35)**2)) for x in np.linspace(-1.35,1.35,30)]
def crescent(cx=.05,cz=1.95,R=.48,off=.20,a0=.55,a1=5.73):
    o=[(cx+R*math.cos(a),cz+R*math.sin(a)) for a in np.linspace(a0,a1,60)]
    # inner arc of the crescent: circle shifted right, back from a1 to a0
    p1=V((o[-1][0],0,o[-1][1]));p0=V((o[0][0],0,o[0][1]))
    c2=(cx+off,cz+.05);r2=math.hypot(p0.x-c2[0],p0.z-c2[1])
    b0=math.atan2(p1.z-c2[1],p1.x-c2[0]);b1=math.atan2(p0.z-c2[1],p0.x-c2[0])
    if b1<b0:b1+=2*math.pi
    # go the short way through the left side
    i=[(c2[0]+r2*math.cos(b),c2[1]+r2*math.sin(b)) for b in np.linspace(b0+2*math.pi,b1,40)] if False else [(c2[0]+r2*math.cos(b),c2[1]+r2*math.sin(b)) for b in np.linspace(b0,b0-((b0-b1)%(2*math.pi)),40)]
    return o+i[1:]+[o[0]]
def zig(x0,n=3,gap=.085):
    out=[]
    for k in range(n):
        xs=x0+(k-(n-1)/2)*gap
        out.append([(xs+.05*math.sin(z*14+k),z) for z in np.linspace(1.12,2.2,50)])
    return out
def resample(L,step=.03):
    P=np.array(L,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(2,int(d[-1]/step));t=np.linspace(0,d[-1],n)
    return list(zip(np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])))
def to3(L,o,sc=1,y=0):return [(o[0]+x*sc,o[1]+y,o[2]+z*sc) for x,z in resample(L)]
def M_neon(on=True):
    if on:
        m=bpy.data.materials.new('core');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*AMBER,1);e.inputs[1].default_value=6.5;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
    return mat('coat',(.72,.71,.69),.55)
G=mat('glass',(1,1,1),.04,trans=1,ior=1.47)
def sign(o,sc=1,on=True,parts=('cup','handle','saucer','crescent'),extra=None,y=-.16):
    core=M_neon(on);lines=[]
    for p in parts:lines.append({'cup':cup,'handle':handle,'saucer':saucer,'crescent':crescent}[p]())
    if extra:lines+=extra
    for L in lines:
        pts=to3(L,o,sc,y);sweep(pts,.024*sc,core,14);sweep(pts,.040*sc,G,18)
        # standoffs at both ends
        for q in (pts[0],pts[-1]):
            bpy.ops.mesh.primitive_cylinder_add(radius=.016*sc,depth=abs(y),location=(q[0],q[1]-y/2,q[2]),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat('clip',(.6,.6,.62),.3,metal=1))
def wall(col=(.020,.019,.021),rough=.9):
    m=mat('wall',col,rough);t=m.node_tree;N=t.nodes;L=t.links.new;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=8;L(tc.outputs['Object'],n.inputs['Vector'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.25;b.inputs['Distance'].default_value=.02;L(n.outputs[0],b.inputs['Height']);L(b.outputs[0],bs(m).inputs['Normal'])
    return box((0,.05,2),(30,.1,30),m,0,1)
def painted(o,sc,img):
    """flat painted version of the mark on the wall (vinyl), from a mask image"""
    m=bpy.data.materials.new('paint');m.use_nodes=True;t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*AMBER,1);b.inputs['Roughness'].default_value=.6
    i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(img));t.links.new(i.outputs['Alpha'] if False else i.outputs['Color'],b.inputs['Alpha'])
    w,h=3.2*sc,3.6*sc;q=mesh('p',[(o[0]-w/2,-.002,o[2]-1.3*sc),(o[0]+w/2,-.002,o[2]-1.3*sc),(o[0]+w/2,-.002,o[2]+2.3*sc),(o[0]-w/2,-.002,o[2]+2.3*sc)],[(0,1,2,3)],m);u=q.data.uv_layers.new()
    for k,l in enumerate(q.data.loops):u.data[k].uv=[(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
def mask(path,px=640):
    import cv2
    w,h=px,int(px*3.6/3.2);im=np.zeros((h,w),np.uint8);X=lambda x:int((x+1.6)/3.2*w);Z=lambda z:int((2.3-z)/3.6*h)
    c=cup();poly=np.array([(X(x),Z(z)) for x,z in c],np.int32);cv2.fillPoly(im,[poly],255)
    cv2.polylines(im,[np.array([(X(x),Z(z)) for x,z in handle()],np.int32)],False,255,int(w*.05),cv2.LINE_AA)
    cv2.polylines(im,[np.array([(X(x),Z(z)) for x,z in saucer()],np.int32)],False,255,int(w*.04),cv2.LINE_AA)
    cv2.fillPoly(im,[np.array([(X(x),Z(z)) for x,z in crescent()],np.int32)],255)
    cv2.imwrite(path,cv2.merge([im,im,im]))
if MODE=='on':
    wall();sign((0,0,1.55),1.0)
    area((0,-6,6),(0,0,1.5),3,18,(.8,.85,1))
    c=cam((0,-11,3.07),(0,0,3.07),56)
if MODE=='fill':
    wall();mask('mask_fill.png');painted((-1.5,0,1.5),.64,'mask_fill.png');sign((1.5,0,1.5),.64)
    area((0,-6,7),(0,0,1.5),5,160,(1,.95,.9))
    c=cam((0,-13,1.9),(0,0,1.9),50)
if MODE=='blob':
    wall()
    sign((-1.5,0,1.35),.64,parts=('cup','handle','saucer'),extra=zig(.05,3,.075))
    sign((1.5,0,1.35),.64)
    area((0,-6,6),(0,0,1.5),3,14,(.8,.85,1))
    c=cam((0,-13,1.95),(0,0,1.95),50)
if MODE=='day':
    wall((.62,.60,.57),.85)
    sign((-1.5,0,1.45),.64,on=False)
    bm=mat('board',(.006,.006,.007),.15,coat=.6);box((1.5,-.06,1.80),(2.35,.04,2.8),bm,.10,6)
    sign((1.5,0,1.45),.64,on=False,y=-.22)
    sun=bpy.data.lights.new('sun','SUN');sun.energy=3.2;sun.angle=.25;so=bpy.data.objects.new('sun',sun);bpy.context.collection.objects.link(so);so.rotation_euler=(math.radians(55),0,math.radians(-35))
    area((0,-8,3),(0,0,2),8,500,(1,.98,.95));world(.18,(.9,.93,1))
    c=cam((0,-13,1.95),(0,0,1.95),50)
render(OUT)
