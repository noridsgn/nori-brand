# مبخرة: hero for the blend-modes carousel
from bl import *
import random,time
W,H,SPP=[int(x) for x in sys.argv[1:4]];out=sys.argv[4];t0=time.time()
reset(W,H,SPP)
body=mat('lacquer',(.16,.008,.014),.5,coat=.12)
bs(body).inputs['Specular IOR Level'].default_value=.12;bs(body).inputs['Coat Weight'].default_value=0;bs(body).inputs['Base Color'].default_value=(.26,.008,.016,1)
gold=mat('gold',(.83,.55,.16),.2,1)
def frustum(z0,h0,z1,h1,m,bev=.02):
    v=[(-h0,-h0,z0),(h0,-h0,z0),(h0,h0,z0),(-h0,h0,z0),(-h1,-h1,z1),(h1,-h1,z1),(h1,h1,z1),(-h1,h1,z1)]
    return mesh('f',v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,bevel=bev)
frustum(0,.98,.12,.98,gold);frustum(.12,.92,1.25,.36,body);frustum(1.25,.42,1.36,.42,gold);frustum(1.36,.34,1.62,.34,body);frustum(1.62,.42,1.72,.42,gold);frustum(1.72,.38,2.55,.86,body)
# gold rim (hollow) + bowl
for s,c in(((1.84,.14,.12),(0,-.85,2.61)),((1.84,.14,.12),(0,.85,2.61)),((.14,1.84,.12),(-.85,0,2.61)),((.14,1.84,.12),(.85,0,2.61))):box(c,s,gold,.025)
for x in(-1,1):
    for y in(-1,1):
        lathe([(0,0),(.05,0),(.05,.04),(.03,.06),(.075,.11),(.085,.16),(.06,.22),(.02,.28),(.0,.36)],gold,48).location=(x*.85,y*.85,2.66)
# inlaid gold diamonds on the faces
def inlay(face,z,hw,size):
    k=(.36-.92)/(1.25-.12);off=.92+(z-.12)*k
    if z>1.7:off=.38+(z-1.72)*(.86-.38)/(2.55-1.72)
    pts=[(0,-size),(size*.62,0),(0,size),(-size*.62,0)]
    sl=k if z<1.7 else (.86-.38)/(2.55-1.72);v=[]
    for d in(.012,-.02):
        for a,b in pts:
            o=off+b*sl+d;v.append((a,-o,z+b) if face==0 else (o,a,z+b))
    mesh('i',v,[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],gold,bevel=.006)
for f in(0,1):
    inlay(f,.56,0,.23);inlay(f,2.14,0,.2)
# charcoal + embers
random.seed(4)
ash=mat('ash',(.03,.028,.027),.95);em=mat('em',(.1,.02,.0),.8,emit=(1,.22,.03),es=5)
box((0,0,2.5),(1.5,1.5,.1),ash,.01)
for i in range(26):
    a=random.random()*6.28;r=.55*math.sqrt(random.random());s=.17+.12*random.random()
    o=box((0,0,0),(s*1.2,s,s*.8),em if i%3==0 else ash,.03);o.location=(r*math.cos(a),r*math.sin(a),2.6+.12*random.random());o.rotation_euler=[random.random()*3 for _ in range(3)]
# floor: dark polished stone, backdrop
fl=mat('floor',(.012,.011,.011),.16,coat=.3);mesh('fl',[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],fl)
for o in bpy.data.objects:
    if o.type=='MESH' and o.name[:2]!='fl':pass
wall=mat('wall',(.02,.018,.016),.9);mesh('w',[(-30,9,-1),(30,9,-1),(30,9,30),(-30,9,30)],[(0,1,2,3)],wall)
area((-7,-.5,2.6),(0,0,1.4),1.2,430,(1,.86,.66),6);area((5.5,3.6,3.4),(0,0,1.5),1,330,(1,.62,.28),5);area((0,6,3.2),(0,9,3.4),3.4,820,(1,.6,.25));area((1.5,-7,1.2),(0,0,1),3,40,(.8,.85,1))
pl=bpy.data.lights.new('p','POINT');pl.energy=40;pl.color=(1,.35,.08);pl.shadow_soft_size=.3;po=bpy.data.objects.new('p',pl);bpy.context.collection.objects.link(po);po.location=(0,0,3)
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.name.split('.')[0] in('f','box','lathe','i'):o.rotation_mode='XYZ'
e=bpy.data.objects.new('root',None);bpy.context.collection.objects.link(e)
for o in bpy.data.objects:
    if o.type=='MESH' and o.name.split('.')[0] in('f','box','lathe','i'):o.parent=e
e.rotation_euler=(0,0,math.radians(-32))
cam((0,-12.5,3.3),(0,0,2.55),62,4,(0,-1,1.5))

if len(sys.argv)>5:
    s=bpy.context.scene;s.view_settings.view_transform='Raw';s.view_settings.look='None';s.cycles.use_denoising=False
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    for m in bpy.data.materials:
        b=bs(m);k=1 if m is body else 0
        for q in('Base Color',):b.inputs[q].default_value=(0,0,0,1)
        b.inputs['Metallic'].default_value=0;b.inputs['Specular IOR Level'].default_value=0;b.inputs['Coat Weight'].default_value=0;b.inputs['Emission Color'].default_value=(k,k,k,1);b.inputs['Emission Strength'].default_value=k
render(out);print('sec',time.time()-t0)
