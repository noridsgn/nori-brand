# Carousel S «الذهبي طلع أصفر؟» — gold medallion scenes (fictional jeweller «عقيق»)
# usage: python3 gold.py W H SPP MODE OUT     MODE: hook | close | white | rough
import sys,math
from bl import *
W,H,SPP,MODE,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
s=reset(W,H,SPP)
V=Vector
def arcpts(cx,cz,r,a0,a1,n=6):return [(cx+r*math.cos(a0+(a1-a0)*i/n),cz+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
# medallion profile (r,z), z = thickness axis, rounded corners
P=[(0,.075)]+[(.60,.075)]+arcpts(.60,.095,.02,-math.pi/2,0,3)[1:]+[(.62,.13)]+arcpts(.66,.13,.04,math.pi,math.pi/2,4)[1:]+[(.93,.17)]+arcpts(.93,.13,.04,math.pi/2,0,5)[1:]+[(.97,-.09)]+arcpts(.93,-.09,.04,0,-math.pi/2,5)[1:]+[(0,-.13)]
def M_gold(r=.13):
    m=mat('gold',(1.0,.66,.26),r,metal=1);return m
def M_yellow():
    return mat('yel',(1.0,.80,.04),.72)
def star(m,z=.075,ro=.47,ri=.27,h=.07,n=8):
    v=[(0,0,z+h)];k=2*n
    for i in range(k):
        a=math.pi/2+math.pi*i/n;r=ro if i%2==0 else ri;v.append((r*math.cos(a),r*math.sin(a),z+h))
    for i in range(k):
        a=math.pi/2+math.pi*i/n;r=ro if i%2==0 else ri;v.append((r*math.cos(a),r*math.sin(a),z-.01))
    f=[(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+i,1+k+i,1+k+(i+1)%k,1+(i+1)%k) for i in range(k)]
    o=mesh('star',v,f,m,bevel=.018,seg=4);return o
def medal(loc,rot_z=0,mA=None,mB=None,scale=1,tilt=8):
    """standing medallion facing -Y. mB: second material for the right half (x>0)"""
    pre=set(bpy.data.objects)
    a=lathe(P,mA,n=160);b=star(mA)
    if mB:
        for o in (a,b):
            o.data.materials.append(mB)
            for p in o.data.polygons:
                if p.center.x>0:p.material_index=1
    # ring of small beads between field and rim
    for i in range(40):
        q=2*math.pi*i/40;bpy.ops.mesh.primitive_uv_sphere_add(radius=.018,location=(.70*math.cos(q),.70*math.sin(q),.075+.01),segments=16,ring_count=8)
        o=bpy.context.object;o.data.materials.append(mA)
        if mB:
            o.data.materials.append(mB)
            if math.cos(q)>0:
                for p in o.data.polygons:p.material_index=1
        for p in o.data.polygons:p.use_smooth=True
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-pre-{e}:o.parent=e
    e.location=loc;e.scale=(scale,)*3;e.rotation_euler=(math.radians(90-tilt),0,math.radians(rot_z));return e
def studio(dark=(.0045,.0042,.004),k=1.0):
    backdrop(col=dark,floor=0,depth=6,rough=.75,rad=2.5) if 'backdrop' in globals() else None
def backdrop(col,floor=0,depth=6,rough=.75,rad=2.5):
    m=mat('bk',col,rough);v=[];f=[];pr=[(-14,floor)]+[(depth-rad+rad*math.sin(a),floor+rad-rad*math.cos(a)) for a in [i*math.pi/2/20 for i in range(21)]]+[(depth,floor+20)]
    for x in(-26,26):
        for y,z in pr:v.append((x,y,z))
    n=len(pr)
    for i in range(n-1):f.append((i,n+i,n+i+1,i+1))
    return mesh('bk',v,f,m,smooth=True)
def lights(k=1.0):
    # big soft key from top-left, gold-friendly warm; a strip on the right; a gradient card behind the camera (what the faces reflect)
    area((-4,-5,6),(0,0,1.2),4.5,520*k,(1,.93,.84))
    area((4.5,-2.5,2.6),(0,0,1.2),.6,260*k,(1,.95,.9),sy=5)
    glow((-1.5,-12,5.5),(0,0,1.0),9,7,(1,.93,.82),(.0,.0,.0),4.6*k,pw=1.7)
    area((0,6,4),(0,0,1.4),5,160*k,(1,.85,.7))
GOLD=M_gold()
if MODE=='hook':
    backdrop((.0045,.0042,.004));medal((0,0,1.25),0,M_yellow(),GOLD,1.22,6);lights(1.0)
    c=cam((0,-10.5,1.55),(0,0,1.55),78);c.data.shift_y=.03
if MODE=='close':
    backdrop((.0045,.0042,.004));medal((0,0,1.20),-14,GOLD,None,1.0,10);lights(1.0)
    c=cam((-.9,-5.2,1.9),(0,0,1.12),70,fstop=2.6,focus=(0,-.2,1.25));c.data.shift_y=-.06
if MODE=='white':
    # left medallion on a white card, right one on black velvet; same light
    backdrop((.0045,.0042,.004))
    wm=mat('paper',(.86,.85,.82),.85);box((-2.6,-1.0,.01),(5.2,8,.02),wm,.004,2);box((-2.6,1.9,2.5),(5.2,.02,5.0),wm,.004,2)
    medal((-1.25,.15,.98),8,GOLD,None,.86,8);medal((1.25,.15,.98),-8,GOLD,None,.86,8);lights(1.0)
    c=cam((0,-11,1.25),(0,0,1.15),62);c.data.shift_y=.09
if MODE=='rough':
    backdrop((.0045,.0042,.004))
    SAT=M_gold(.46)
    medal((-1.22,.25,1.0),10,SAT,None,.86,8);medal((1.22,.25,1.0),-10,GOLD,None,.86,8);lights(1.0)
    area((-1.2,-6,3.2),(-1.2,0,1.0),.35,60,(1,1,1),sy=2.2);area((1.2,-6,3.2),(1.2,0,1.0),.35,60,(1,1,1),sy=2.2)
    c=cam((0,-11,1.25),(0,0,1.15),62);c.data.shift_y=.09
render(OUT)
