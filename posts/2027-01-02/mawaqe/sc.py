import sys,json,re,math,random
from bl import *
SPP=int(os.environ.get('SPP','80'));SCL=float(os.environ.get('SCL','1'))
def img(path,rough=.6,worn=0):
    m=mat('i_'+os.path.basename(path),rough=rough);t=m.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(os.path.abspath(path));n.interpolation='Cubic'
    b=bs(m)
    if worn:
        ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=7;ns.inputs['Detail'].default_value=9;rp=t.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.36;rp.color_ramp.elements[0].color=(.62,.55,.44,1);rp.color_ramp.elements[1].position=.62;rp.color_ramp.elements[1].color=(1,1,1,1)
        tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],ns.inputs['Vector']);t.links.new(ns.outputs[0],rp.inputs[0]);mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=worn
        t.links.new(n.outputs[0],mx.inputs[6]);t.links.new(rp.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color'])
    else:t.links.new(n.outputs[0],b.inputs['Base Color'])
    return m
def bump(m,scale=60,st=.15,dist=.01,detail=6,stretch=None,rough=None):
    t=m.node_tree;ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=detail;tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping')
    if stretch:mp.inputs['Scale'].default_value=stretch
    t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],ns.inputs['Vector']);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=dist;t.links.new(ns.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],bs(m).inputs['Normal'])
    if rough:
        r=t.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=rough[0];r.inputs[4].default_value=rough[1];t.links.new(ns.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],bs(m).inputs['Roughness'])
    return m
def sheet(mt,w,h,loc,rz=0,thick=.006,curl=0,tilt=(0,0),seg=24):
    v=[];f=[];u=[]
    for j in range(seg+1):
        for i in range(seg+1):
            x,y=i/seg-.5,j/seg-.5;z=curl*((x*2)**4*.6+(y*2)**4*.6+(x*y*4)**2*.9)+.004*math.sin(i*.7+j*.4)*(curl>0);v.append((x*w,y*h,z));u.append((i/seg,j/seg))
    for j in range(seg):
        for i in range(seg):a=j*(seg+1)+i;f.append((a,a+1,a+seg+2,a+seg+1))
    o=mesh('sheet',v,f,mt,smooth=True);L=o.data.uv_layers.new()
    for p in o.data.polygons:
        for li in p.loop_indices:L.data[li].uv=u[o.data.loops[li].vertex_index]
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=thick;s.offset=1;o.location=loc;o.rotation_euler=(tilt[0],tilt[1],rz);return o
GRN=(.012,.060,.045)
def mats():
    g=bump(mat('green',GRN,rough=.34,coat=.25),9,.10,.02,8,rough=(.26,.48));br=bump(mat('brass',(.83,.56,.22),rough=.27,metal=1),30,.05,.004,rough=(.20,.40));dk=mat('dark',(.006,.014,.011),rough=.8);felt=bump(mat('felt',(.55,.43,.27),rough=.95),160,.5,.01);inn=bump(mat('inn',(.020,.085,.062),rough=.55),40,.15,.01)
    return g,br,dk,felt,inn
def front(cx,cz,y,w,h,g,br,num,scale=1):
    """drawer face at plane y (faces -Y)"""
    o=[box((cx,y+.03,cz),(w,.06,h),g,bevel=.014)]
    o.append(box((cx,y-.004,cz),(w-.10,.012,h-.10),g,bevel=.005))
    lw,lh=.40*scale,.24*scale;z=cz+h*.13
    for (a,b,c,d) in((0,lh/2+.012,lw+.05,.024),(0,-lh/2-.012,lw+.05,.024),(lw/2+.012,0,.024,lh),(-lw/2-.012,0,.024,lh)):o.append(box((cx+a,y-.018,z+b),(c,.022,d),br,bevel=.006))
    for s in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.011,location=(cx+s*(lw/2+.012),y-.030,z+lh/2+.012));q=bpy.context.object;q.data.materials.append(br);o.append(q)
    c=mesh('card',[(-lw/2,0,-lh/2),(lw/2,0,-lh/2),(lw/2,0,lh/2),(-lw/2,0,lh/2)],[(0,1,2,3)],img(num,.75));L=c.data.uv_layers.new()
    for i,l in enumerate(c.data.loops):L.data[i].uv=[(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
    c.location=(cx,y-.013,z);o.append(c)
    # cup pull
    n=28;v=[];f=[];R=.105*scale;zz=cz-h*.20
    for i in range(n+1):
        a=math.pi*i/n
        for j in range(9):
            b=math.pi/2*j/8;v.append((cx+R*1.25*math.cos(a)*math.cos(b)*1.0,y-.012-R*.62*math.sin(b)*math.sin(a)**.5,zz+R*.78*math.sin(a)*math.cos(b)))
    for i in range(n):
        for j in range(8):a=i*9+j;f.append((a,a+1,a+10,a+9))
    p=mesh('pull',v,f,br,smooth=True);s=p.modifiers.new('s','SOLIDIFY');s.thickness=.010;o.append(p);o.append(box((cx,y-.014,zz-.004),(R*2.7,.014,.016),br,bevel=.004));return o
def cabinet(opens,nums=True,cols=3,rows=5,w=1.0,h=.62):
    g,br,dk,felt,inn=mats();W_,H_=cols*w,rows*h
    box((0,.75,H_/2),(W_+.16,1.3,H_+.16),dk,bevel=.02)
    for i in range(cols+1):box((-W_/2+i*w,.06,H_/2),(.05,.10,H_+.05),g,bevel=.012)
    for j in range(rows+1):box((0,.06,j*h),(W_+.05,.10,.05),g,bevel=.012)
    box((0,.5,H_+.09),(W_+.34,1.25,.09),g,bevel=.025);box((0,.5,-.10),(W_+.24,1.2,.14),g,bevel=.02)
    for s in(-1,1):box((s*(W_/2+.07),.5,H_/2),(.10,1.2,H_+.10),g,bevel=.02)
    k=0
    for j in range(rows):
        for i in range(cols):
            k+=1;cx=W_/2-w*(i+.5);cz=H_-h*(j+.5);d=opens.get(k,0);front(cx,cz,-.0-d,w-.07,h-.07,g,br,f'tex/n{k}.png',1.0)
            if d:
                zb=cz-h/2+.06;box((cx,-d/2+.06,zb),(w-.12,d,.02),inn,bevel=.004)
                for s in(-1,1):box((cx+s*(w/2-.07),-d/2+.06,cz-.05),(.022,d,h-.20),inn,bevel=.004)
                l=bpy.data.lights.new('p','AREA');l.energy=14*d;l.color=(1,.66,.28);l.size=.5;q=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(q);q.location=(cx,.10,cz-.10);q.rotation_euler=(math.radians(100),0,math.pi);q.visible_camera=False
    return W_,H_,g,br
def room():
    wall=bump(mat('wall',(.022,.070,.054),rough=.9),3.5,.35,.06,10);mesh('w',[(-9,1.25,-2),(9,1.25,-2),(9,1.25,9),(-9,1.25,9)],[(0,1,2,3)],wall)
    fl=bump(mat('fl',(.05,.035,.022),rough=.4),2,.1,.01,8,stretch=(1,14,1));mesh('f',[(-9,1.3,-.17),(-9,-9,-.17),(9,-9,-.17),(9,1.3,-.17)],[(0,1,2,3)],fl)
def fill(k,d,names,hh0,rnd):
    j,i=divmod(k-1,3);cx=1.5-1.0*(i+.5);cz=3.1-.62*(j+.5)
    for n,nm in enumerate(names):
        hh=hh0*rnd.uniform(.94,1.08);ww=hh*(.75 if nm=='c1' else 1.18 if nm=='die' else 1 if nm[0]=='m' else .7)
        s=sheet(img(f'tex/{nm}.png',.6,.35),ww,hh,(cx+rnd.uniform(-.17,.17),-d+.10+n*(d-.12)/len(names),cz-.24+hh/2),thick=.008);s.rotation_euler=(math.pi/2-rnd.uniform(.02,.13),rnd.uniform(-.09,.09),0)
def lights(k=1):
    area((-2.8,-4.2,5.6),(0,0,1.5),1.0,620*k,(1,.80,.55));area((3.8,-4.5,2.6),(0,0,1.4),2.4,70*k,(.55,.78,1));area((0,-6.2,3.2),(0,0,1.5),3.5,60*k,(1,.9,.75))
    l=bpy.data.lights.new('s','SPOT');l.energy=620*k;l.color=(1,.78,.48);l.spot_size=math.radians(70);l.spot_blend=.95;l.shadow_soft_size=.3;q=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(q);q.location=(-.9,-1.9,6.6);q.rotation_euler=(Vector((.1,1.0,3.7))-Vector(q.location)).to_track_quat('-Z','Y').to_euler();world(.02,(.5,.8,.8))
def scene_cover(o):
    reset(int(1080*SCL),int(1440*SCL),SPP);cabinet({8:.86});rnd=random.Random(8);fill(8,.86,['c1','c3','c5','c2','c4'],.78,rnd);room();lights()
    cam((0,-10.2,4.3),(0,0,2.92),lens=60,fstop=4,focus=(0,-.6,1.5));render(o)
def scene_end(o):
    reset(int(1080*SCL),int(1440*SCL),SPP);D={1:.45,3:.30,5:.72,7:.55,9:.38,11:.66,12:.28,13:.34,15:.58};cabinet(D);rnd=random.Random(3);P=['c1','c2','c3','c4','c5','c6','die','m3','m7','m8','m0']
    for k,d in D.items():
        rnd.shuffle(P);fill(k,d,P[:max(2,int(d*6))],.62,rnd)
    room();lights();cam((-3.1,-9.7,3.9),(.02,-.1,2.08),lens=56,fstop=5,focus=(0,-.5,1.5));render(o)
def tray():
    g,br,dk,felt,inn=mats();w,d=3.3,3.5;dsk0=bump(mat('dsk0',(.010,.040,.030),rough=.85),30,.2,.01)
    mesh('b',[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)],[(0,1,2,3)],felt)
    for s in(-1,1):box((s*(w/2+.03),0,.26),(.07,d+.12,.56),g,bevel=.015)
    box((0,d/2+.03,.26),(w,.07,.56),g,bevel=.015);box((0,-d/2-.04,.20),(w+.14,.10,.70),g,bevel=.02)
    box((0,-d/2-1.5,-.5),(9,2.9,.06),dk,bevel=0);box((0,d/2+1.6,.1),(9,3,.1),dsk0,bevel=.02)
    dsk=bump(mat('dsk',(.010,.040,.030),rough=.85),30,.2,.01)
    for s in(-1,1):box((s*(w/2+1.6),0,.1),(3,d+4,.1),dsk,bevel=.02)
    area((-3.2,2.6,4.6),(0,0,0),1.0,560,(1,.84,.62));area((3.5,-2,4.5),(0,0,0),3,70,(.6,.78,1));world(.03,(.6,.8,.8));cam((0,-3.9,8.6),(0,-.66,0),lens=57,fstop=5.6,focus=(0,.1,.1))
    return g,br,felt
def scene_box(o):
    reset(int(1080*SCL),int(1440*SCL),SPP);g,br,felt=tray()
    cut=json.load(open('tex/cut.json'));x=y=0;pts=[]
    for c,a in re.findall(r'([MLHVZ])([^MLHVZ]*)',cut):
        n=[float(q) for q in re.findall(r'-?\d+\.?\d*',a)]
        if c in 'ML':x,y=n
        elif c=='H':x=n[0]
        elif c=='V':y=n[0]
        else:continue
        pts.append((x,y))
    if pts[0]==pts[-1]:pts.pop()
    K=2.62/3150;P=[((a-1575)*K,(1320-b)*K) for a,b in pts];n=len(P);th=.022
    dm=img('tex/die.png',.7);o2=mesh('die',[(a,b,0) for a,b in P],[tuple(range(n))[::-1]],dm);o2.data.uv_layers.new()
    bpy.context.view_layer.objects.active=o2
    for i,l in enumerate(o2.data.loops):a,b=pts[l.vertex_index];o2.data.uv_layers[0].data[i].uv=(a/3150,1-b/2640)
    if o2.data.polygons[0].normal.z<0:o2.data.flip_normals()
    s=o2.modifiers.new('s','SOLIDIFY');s.thickness=th;s.offset=-1;o2.location=(-.10,.62,.05);o2.rotation_euler=(0,0,.05)
    # folded boxes
    blue=mat('blue',(.018,.060,.56),rough=.42,coat=.15);org=mat('org',(1,.16,.03),rough=.45);cr=mat('cr',(.90,.80,.64),rough=.6)
    def bx(c,s,rz,m,face=None,rx=0):
        q=box((0,0,0),s,m,bevel=.012);e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);q.parent=e;L=[q]
        if face:
            f=sheet(face,s[0]*.985,s[1]*.985,(0,0,s[2]/2+.001),thick=.001,seg=2);f.parent=e
        for yy in(-.5,.5):
            pass
        e.location=c;e.rotation_euler=(rx,0,rz);return e
    bx((-.78,-.98,.24),(.84,1.10,.44),.22,blue,img('tex/b1.png',.45));bx((.62,-1.02,.20),(.80,1.08,.36),-.16,org,img('tex/b2.png',.5))
    # steel ruler
    st=bump(mat('steel',(.72,.72,.70),rough=.28,metal=1),40,.06,.003,stretch=(1,30,1));r=box((0,0,0),(.16,2.0,.014),st,bevel=.004);tk=mat('tk',(.02,.02,.02),rough=.6)
    for i in range(41):
        t=box((-.08+(.035 if i%5 else .055)/2+.004,-.96+i*.048,.0085),(.035 if i%5 else .055,.005,.002),tk,bevel=0);t.parent=r
    r.location=(1.46,-.3,.06);r.rotation_euler=(0,0,-.05);render(o)
def scene_arch(o):
    reset(int(1080*SCL),int(1440*SCL),SPP);tray();rn=random.Random(5)
    L=[('c5',1.15,1.64,-.92,.98,.10,.03),('c3',1.15,1.64,.95,.95,-.09,.03),('c4',1.12,1.60,.02,1.00,.03,.07),('c6',1.15,1.64,-.98,-.62,-.12,.08),('c2',1.15,1.64,1.02,-.66,.13,.10),('c1',1.36,1.81,.04,-.52,-.035,.17)]
    for n,w,h,x,y,r,z in L:sheet(img(f'tex/{n}.png',.62,.6),w,h,(x,y,z),rz=r,thick=.010,curl=.030)
    render(o)
def scene_logo(o):
    reset(int(1080*SCL),int(1440*SCL),SPP);tray();rn=random.Random(2);k=0
    for j in range(4):
        for i in range(3):
            lift=k==7;sheet(img(f'tex/m{k}.png',.7),.79,.79,(-1.0+i*1.0+rn.uniform(-.02,.02),1.25-j*.835+rn.uniform(-.015,.015),.03 if not lift else .30),rz=rn.uniform(-.035,.035) if not lift else -.12,thick=.022,curl=.004,tilt=(0,0) if not lift else (.10,-.07));k+=1
    render(o)
if __name__=='__main__':
    for a in sys.argv[1:]:globals()['scene_'+a](f'r/{a}.png')
