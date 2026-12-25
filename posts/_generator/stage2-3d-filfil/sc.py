import sys,math,random
from bl import *
W,H,SPP,MODE,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
random.seed(4);s=reset(W,H,SPP);s.cycles.max_bounces=12;s.cycles.transparent_max_bounces=16
try:s.view_settings.look='AgX - Medium High Contrast'
except:pass
V=Vector
def sweep(pts,rad,m,n=40,sq=False,sub=0,cap=True):
    """tube along pts, radius rad[i]; sq=square section"""
    P=[V(p) for p in pts];v=[];f=[];up=V((0,1,.01)) 
    T=[(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized() for i in range(len(P))]
    x=T[0].cross(up);x=x.normalized() if x.length>1e-4 else V((1,0,0))
    if sq:n=4
    for i,(p,t) in enumerate(zip(P,T)):
        x=(x-t*x.dot(t)).normalized();y=t.cross(x);r=rad[i]
        for k in range(n):
            a=2*math.pi*k/n+(math.pi/4 if sq else 0);q=r(a) if callable(r) else r
            v.append(tuple(p+x*math.cos(a)*q+y*math.sin(a)*q))
    for i in range(len(P)-1):
        for k in range(n):j=(k+1)%n;f.append((i*n+k,i*n+j,(i+1)*n+j,(i+1)*n+k))
    if cap:f.append(tuple(range(n-1,-1,-1)));f.append(tuple((len(P)-1)*n+k for k in range(n)))
    return mesh('sw',v,f,m,smooth=not sq,bevel=.012 if sq else 0,sub=sub)
def noise_bump(m,scale,strength,dist=.02,detail=3,rough=None,stretch=None):
    t=m.node_tree;N=t.nodes;L=t.links.new;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');L(tc.outputs['Object'],mp.inputs[0])
    if stretch:mp.inputs['Scale'].default_value=stretch
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;L(mp.outputs[0],n.inputs['Vector'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=dist;L(n.outputs[0],b.inputs['Height']);L(b.outputs[0],bs(m).inputs['Normal'])
    if rough:
        r=N.new('ShaderNodeMapRange');r.inputs[3].default_value=rough[0];r.inputs[4].default_value=rough[1];L(n.outputs[0],r.inputs[0]);L(r.outputs[0],bs(m).inputs['Roughness'])
    return n
def M_chili():
    m=mat('ch',(.50,.006,.004),.30,coat=.5);i=bs(m).inputs;i['Coat Roughness'].default_value=.16;i['Subsurface Weight'].default_value=.12;i['Subsurface Radius'].default_value=(.3,.04,.02);i['Subsurface Scale'].default_value=.12
    noise_bump(m,5,.22,.03,3);return m
def M_green():
    m=mat('gr',(.075,.17,.025),.45);noise_bump(m,16,.25,.02);return m
def M_wood(c=(.72,.50,.27)):
    m=mat('wd',c,.62);t=m.node_tree;n=noise_bump(m,9,.35,.012,6,stretch=(6,6,.5));r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(c[0]*.66,c[1]*.58,c[2]*.5,1);r.color_ramp.elements[1].position=.7;r.color_ramp.elements[1].color=(*c,1);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],bs(m).inputs['Base Color']);return m
def chili(o,L=2.2,R=.36,bend=.35,m=None,g=None,side=1,calyx=True):
    """body grows up from o; returns tip"""
    N=44;P=[];Q=[]
    for i in range(N):
        t=i/(N-1);z=L*t;x=side*bend*(t**2.1)*L*.45-side*bend*.10*math.sin(t*math.pi)*L*.3;P.append((o[0]+x,o[1],o[2]+z))
        r=R*min(1,(t/.045)**.5 if t<.045 else 1)*(1-.12*math.exp(-((t-.13)/.05)**2))*(1-t**2.1)**.72*(1+.10*math.exp(-((t-.28)/.16)**2));r=max(r,.004)
        Q.append((lambda r,t:lambda a:r*(1+.045*math.cos(3*a+t*4)*(1-t)+.02*math.cos(5*a+1)))(r,t))
    b=sweep(P,Q,m,n=60)
    if calyx:
        K=60;v=[];f=[];J=9
        for j in range(J):
            u=j/(J-1)
            for k in range(K):
                a=2*math.pi*k/K;lobe=(.62+.38*abs(math.cos(2.5*a))**.7);rr=R*(.24+1.0*min(1,u*1.5)**.75);z=-.10*R+u*u*R*(.30+1.05*max(0,lobe-.62)/.38*.95);rr=min(rr,R*(1.05+.03*u))
                v.append((o[0]+rr*math.cos(a),o[1]+rr*math.sin(a),o[2]+z-.02))
        for j in range(J-1):
            for k in range(K):f.append((j*K+k,j*K+(k+1)%K,(j+1)*K+(k+1)%K,(j+1)*K+k))
        c=mesh('cal',v,f,g,smooth=True);sm=c.modifiers.new('s','SOLIDIFY');sm.thickness=.05*R;sm.offset=1
        sweep([(o[0],o[1],o[2]-.26*R*1.6),(o[0],o[1],o[2]-.2*R),(o[0],o[1],o[2]+.02)],[R*.14,R*.14,R*.14],g,n=28)
    return V(P[-1])
def backdrop(col=(.30,.006,.004),floor=0,depth=9,rough=.6,rad=3.2):
    m=mat('bk',col,rough);v=[];f=[];pr=[(-14,floor)]+[(depth-rad+rad*math.sin(a),floor+rad-rad*math.cos(a)) for a in [i*math.pi/2/20 for i in range(21)]]+[(depth,floor+20)]
    for x in(-26,26):
        for y,z in pr:v.append((x,y,z))
    n=len(pr)
    for i in range(n-1):f.append((i,n+i,n+i+1,i+1))
    return mesh('bk',v,f,m,smooth=True)
def img_mat(p,rough=.62):
    m=mat('im',rough=rough);t=m.node_tree;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(p));t.links.new(i.outputs[0],bs(m).inputs['Base Color']);return m
def flame(tip,h=1.55,w=.34):
    """3D flame shell: bright core, thin edge"""
    v=[];f=[];N=70;K=48
    for i in range(N):
        t=i/(N-1);r=w*(math.sin(math.pi*min(1,(t*1.02)**.55))**.9)*(1-t)**.35 if 0<t<1 else 0
        sx=.10*math.sin(t*3.6)*t*h*.55;sy=.03*math.sin(t*5)
        for k in range(K):
            a=2*math.pi*k/K;q=r*(1+.05*math.sin(2*a+t*6)*t);v.append((tip[0]+sx+q*math.cos(a),tip[1]+sy+q*math.sin(a),tip[2]-.62+t*h))
    for i in range(N-1):
        for k in range(K):f.append((i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k))
    m=bpy.data.materials.new('fl');m.use_nodes=True;t=m.node_tree;N_=t.nodes;N_.clear();L=t.links.new
    lw=N_.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;iv=N_.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L(lw.outputs['Facing'],iv.inputs[1])
    geo=N_.new('ShaderNodeNewGeometry');sp=N_.new('ShaderNodeSeparateXYZ');L(geo.outputs['Position'],sp.inputs[0]);mr=N_.new('ShaderNodeMapRange');mr.inputs[1].default_value=tip[2]-.62;mr.inputs[2].default_value=tip[2]-.62+h;L(sp.outputs[2],mr.inputs[0])
    # density: rises from blue base, fades at the tip
    dz=N_.new('ShaderNodeValToRGB');e=dz.color_ramp.elements;e[0].position=0;e[0].color=(.02,.02,.02,1);e[1].position=1;e[1].color=(.0,.0,.0,1)
    for p_,c_ in((.16,.10),(.34,.75),(.55,1),(.80,.72)):q=e.new(p_);q.color=(c_,)*3+(1,)
    L(mr.outputs[0],dz.inputs[0]);pw=N_.new('ShaderNodeMath');pw.operation='POWER';L(iv.outputs[0],pw.inputs[0]);pw.inputs[1].default_value=1.7
    al=N_.new('ShaderNodeMath');al.operation='MULTIPLY';L(pw.outputs[0],al.inputs[0]);L(dz.outputs[0],al.inputs[1])
    cr=N_.new('ShaderNodeValToRGB');c=cr.color_ramp.elements;c[0].position=0;c[0].color=(1,.07,.0,1);c[1].position=1;c[1].color=(1,.74,.20,1);q=c.new(.35);q.color=(1,.17,.004,1);q=c.new(.7);q.color=(1,.47,.05,1);L(al.outputs[0],cr.inputs[0])
    em=N_.new('ShaderNodeEmission');L(cr.outputs[0],em.inputs[0]);st=N_.new('ShaderNodeMath');st.operation='MULTIPLY';L(al.outputs[0],st.inputs[0]);st.inputs[1].default_value=6.5;L(st.outputs[0],em.inputs[1])
    tr=N_.new('ShaderNodeBsdfTransparent');ad=N_.new('ShaderNodeAddShader');L(tr.outputs[0],ad.inputs[0]);L(em.outputs[0],ad.inputs[1])
    # only front faces emit, so the shell is counted once
    mx=N_.new('ShaderNodeMixShader');L(geo.outputs['Backfacing'],mx.inputs[0]);L(ad.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);o=N_.new('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0])
    ob=mesh('flame',v,f,m,smooth=True);ob.visible_shadow=False;ob.visible_diffuse=False
    l=bpy.data.lights.new('p','POINT');l.energy=95;l.color=(1,.42,.10);l.shadow_soft_size=.28;lo=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(lo);lo.location=(tip[0],tip[1]-.25,tip[2]+.55)
def soft(k=1,warm=(1,.90,.80)):
    area((-6,-6,8),(0,0,1.5),6,900*k,warm);area((7,-3,5),(0,0,2),4,420*k,(1,.75,.6),sy=7)
if MODE=='match':
    backdrop(floor=-5);ch,gr=M_chili(),M_green();tip=chili((0,0,2.55),2.25,.40,.34,ch,gr)
    sweep([(0,0,-6),(0,0,2.53)],[.155,.155],M_wood(),sq=True)
    soft(1.05);l=bpy.data.lights.new('p','POINT');l.energy=120;l.color=(1,.40,.08);l.shadow_soft_size=.3;lo=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(lo);lo.location=(tip[0]+.05,tip[1]-.45,tip[2]+.75);area((0,-9,1),(0,0,2),5,160,(1,.7,.55));c=cam((.12,-13,3.1),(.12,0,3.1),60);c.data.shift_y=.285
    from bpy_extras.object_utils import world_to_camera_view as wc;bpy.context.view_layer.update();q=wc(s,c,tip);q2=wc(s,c,tip+V((0,0,1)));print('TIP',q.x*W,(1-q.y)*H,(q2.y-q.y)*H)
if MODE=='ext':
    backdrop()
    red=mat('sauce',(.42,.006,.003),.33,coat=.25);bs(red).inputs['Coat Roughness'].default_value=.25;noise_bump(red,3,.05,.02)
    gl=mat('gl',(1,1,1),.02,trans=1,ior=1.46);bk=mat('bl',(.012,.012,.013),.42);noise_bump(bk,60,.05,.01);st=mat('st',(.72,.70,.68),.28,metal=1);br=mat('br',(.86,.60,.24),.25,metal=1)
    R=1.0;pr=[(0,.05),(.90,.05),(.98,.10),(R,.22),(R,3.45)]+[(R*math.cos(a)*.0+ (.30+(R-.30)*math.cos(a)),3.45+.72*math.sin(a)) for a in [i*math.pi/2/14 for i in range(1,15)]]+[(.30,4.42)]
    body=[(max(0,r-.0),z) for r,z in pr if z<4.05];body.append((0,body[-1][1]));lathe(body,red,n=128)
    sh=[(r+.055 if r>0 else 0,z-(.04 if z<.2 else 0)) for r,z in pr];lathe(sh+[(r-.03 if r>.03 else 0,z) for r,z in reversed(pr)][:0]+[(.27,4.42)],gl,n=128) if False else None
    m=bs(red).inputs;m['Coat Weight'].default_value=1;m['Coat Roughness'].default_value=.12
    # label (front half), matte
    lm=img_mat('label.png',.75);K=72;a0,a1=math.radians(-180),math.radians(0);v=[];f=[];zz=(1.02,2.98);r=R+.012
    v=[(r*math.cos(a0+(a1-a0)*i/K),r*math.sin(a0+(a1-a0)*i/K),z) for z in zz for i in range(K+1)];f=[(i,i+1,K+2+i,K+1+i) for i in range(K)]
    o=mesh('lab',v,f,lm,smooth=True);u=o.data.uv_layers.new()
    for l in o.data.loops:i=l.vertex_index;u.data[l.index].uv=((i%(K+1))/K,0 if i<=K else 1)
    lathe([(0,4.05),(.36,4.05),(.36,4.30),(.31,4.34),(.31,4.62),(0,4.62)],br,n=64)
    # valve block, levers, pin, gauge
    box((0,0,4.86),(.62,.46,.52),bk,.07,5)
    sweep([(-.10,0,5.06),(.25,0,5.10),(.75,0,5.03),(1.35,0,4.78)],[.10,.11,.10,.085],bk,n=4,sub=2);
    def bar(pts,w,h,m_):
        P=[V(p) for p in pts];v=[];f=[]
        for i,p in enumerate(P):
            t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();n=V((-t.z,0,t.x))
            for sx,sy in((1,1),(1,-1),(-1,-1),(-1,1)):v.append(tuple(p+n*h*sx+V((0,w*sy,0))))
        for i in range(len(P)-1):
            for k in range(4):f.append((i*4+k,i*4+(k+1)%4,i*4+4+(k+1)%4,i*4+4+k))
        f.append((3,2,1,0));f.append(tuple((len(P)-1)*4+k for k in range(4)));return mesh('bar',v,f,m_,bevel=.03,seg=4)
    bar([(-.42,0,5.32),(-.1,0,5.40),(.5,0,5.42),(1.1,0,5.52),(1.62,0,5.74)],.15,.045,red2:=mat('lv',(.48,.008,.005),.35,coat=.4))
    bar([(-.05,0,5.02),(.45,0,5.02),(1.0,0,4.92),(1.5,0,4.70)],.15,.045,bk)
    box((-.2,0,5.2),(.18,.2,.34),bk,.03,4)
    g=lathe([(0,0),(.24,0),(.24,.10),(.20,.13),(0,.13)],br,n=64);g.rotation_euler=(math.pi/2,0,0);g.location=(0,-.22,4.86)
    gm=mat('gf',(.93,.90,.84),.6);d=lathe([(0,.135),(.185,.135)],gm,n=48);d.rotation_euler=(math.pi/2,0,0);d.location=(0,-.22,4.86)
    ar=mat('ar',(.55,.01,.005),.5);ne=box((.035,-.362,4.90),(.17,.006,.022),ar,0);ne.rotation_euler=(0,math.radians(-50),0);ne.location=(0,0,0)
    ne2=ne;import mathutils
    bpy.data.objects.remove(ne);nn=mesh('nd',[(-.02,0,-.02),(.02,0,-.02),(.105,0,.115),(.10,0,.12)],[(0,1,2,3)],ar);nn.location=(0,-.365,4.86)
    ring=[(-.55+.15*math.cos(a),-.05,5.12+.15*math.sin(a)) for a in [i*2*math.pi/40 for i in range(41)]];sweep(ring,[.018]*41,st,n=12,cap=False);sweep([(-.42,-.05,5.16),(-.1,-.05,5.18)],[.02,.02],st,n=12)
    # hose hugging the right side, ending in a nozzle
    ho=mat('ho',(.014,.014,.015),.5);C=[(-.28,0,4.80),(-.62,-.02,4.86),(-1.02,-.06,4.72),(-1.32,-.10,4.25),(-1.40,-.14,3.5),(-1.38,-.18,2.6),(-1.34,-.22,1.95)]
    def cr(P,n=14):
        o=[];P=[V(P[0])*2-V(P[1])]+[V(p) for p in P]+[V(P[-1])*2-V(P[-2])]
        for i in range(1,len(P)-2):
            for k in range(n):t=k/n;a,b,c,d=P[i-1:i+3];o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
        o.append(tuple(P[-2]));return o
    hp=cr(C);sweep(hp,[.105]*len(hp),ho,n=28);e=hp[-1];sweep([(e[0],e[1],e[2]+.12),(e[0]+.01,e[1],e[2]-.10)],[.135,.135],br,n=36);sweep([(e[0]+.01,e[1],e[2]-.1),(e[0]+.03,e[1]-.01,e[2]-.55),(e[0]+.05,e[1]-.02,e[2]-.95)],[.115,.14,.21],bk,n=36)
    dr=red;tipz=e[2]-.95
    P=[(e[0]+.05,e[1]-.02,tipz-.05-.50*t) for t in [i/20 for i in range(21)]];rd_=[max(.002,.125*math.sin(math.pi*min(1,t**1.8))**.8) if t>0 else .02 for t in [i/20 for i in range(21)]];sweep(P,rd_,dr,n=28)
    soft(.9);area((-3,-8,4),(0,0,2.5),7,420,(1,.88,.78));c=cam((-.1,-15.5,3.7),(.06,0,2.62),55);c.data.shift_y=.045
if MODE=='spoon':
    backdrop();me=mat('me',(.86,.84,.82),.14,metal=1);sa=mat('sa',(.46,.007,.003),.14,coat=.7);noise_bump(sa,2.4,.15,.04,2)
    C0=V((-.75,0,3.05));A,B_,D=1.22,.80,.50
    def bowl(c,a,b,d,th,m):
        v=[];f=[];N,K=22,96
        for s_ in(0,1):
            q=th*s_
            for i in range(N+1):
                u=i/N*math.pi/2
                for k in range(K):
                    ph=2*math.pi*k/K;egg=1+.10*math.cos(ph);v.append((c[0]+(a-q)*math.sin(u)*math.cos(ph)*egg,c[1]+(b-q)*math.sin(u)*math.sin(ph)*egg,c[2]-(d-q)*math.cos(u)))
        for s_ in(0,1):
            o=s_*(N+1)*K
            for i in range(N):
                for k in range(K):
                    k2=(k+1)%K;g=(o+i*K+k,o+i*K+k2,o+(i+1)*K+k2,o+(i+1)*K+k);f.append(g if s_ else g[::-1])
        o1,o2=N*K,(N+1)*K+N*K
        for k in range(K):k2=(k+1)%K;f.append((o1+k,o1+k2,o2+k2,o2+k))
        return mesh('bowl',v,f,m,smooth=True)
    b=bowl(C0,A,B_,D,.075,me)
    def cr(P,n=16):
        o=[];P=[V(P[0])*2-V(P[1])]+[V(p) for p in P]+[V(P[-1])*2-V(P[-2])]
        for i in range(1,len(P)-2):
            for k in range(n):t=k/n;a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        o.append(P[-2]);return o
    P=cr([(.42,0,3.0),(.80,0,3.03),(1.30,.05,3.22),(2.0,.15,3.62),(2.8,.28,3.98),(3.55,.40,4.10),(4.6,.55,4.02)]);n=len(P);v=[];f=[]
    for i,p in enumerate(P):
        t=i/(n-1);w=.13+.17*t**1.3+.06*math.exp(-(t/.05)**2);h=.062;T=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();x=T.cross(V((0,0,1))).normalized();y=x.cross(T)
        for k in range(28):a=2*math.pi*k/28;v.append(tuple(p+x*w*math.copysign(abs(math.cos(a))**.8,math.cos(a))+y*h*math.copysign(abs(math.sin(a))**.8,math.sin(a))))
    for i in range(n-1):
        for k in range(28):f.append((i*28+k,i*28+(k+1)%28,(i+1)*28+(k+1)%28,(i+1)*28+k))
    f.append(tuple(range(27,-1,-1)));f.append(tuple((n-1)*28+k for k in range(28)));hd=mesh('hd',v,f,me,smooth=True)
    def blob(c,r):
        v=[];f=[];A_,K=24,40
        for i in range(A_+1):
            th=math.pi*i/A_
            for k in range(K):ph=2*math.pi*k/K;v.append((c[0]+r[0]*math.sin(th)*math.cos(ph),c[1]+r[1]*math.sin(th)*math.sin(ph),c[2]+r[2]*math.cos(th)))
        for i in range(A_):
            for k in range(K):f.append((i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k))
        return mesh('bl',v,f,me,smooth=True)
    def drip(x,y,z0,L,r):
        P=[(x,y,z0-L*i/40) for i in range(41)];R_=[]
        for i in range(41):
            t=i/40;R_.append(max(.006,r*(1.9*math.exp(-(t/.10)**2)+.42+.10*t)+ (r*.75*math.exp(-((t-.90)/.075)**2)))*(1 if t<.93 else max(.05,1-((t-.93)/.07)**2)**.5))
        return sweep(P,R_,me,n=28)
    ob=[b,hd]
    for x,y,L,r in((-1.62,-.28,.95,.085),(-1.28,-.50,1.55,.11),(-.86,-.56,.72,.085),(-.50,-.55,2.95,.125),(-.10,-.44,1.15,.10),(.24,-.24,.62,.075)):ob.append(drip(x,y,2.80+.12*abs(x+.7),L,r))
    ob+=[blob((-.50,-.55,.02),(1.05,.62,.12)),blob((.35,-.75,.02),(.52,.33,.085)),blob((-1.35,-.85,.02),(.48,.30,.085)),blob((-.50,-.55,.10),(.30,.26,.16))]
    bpy.ops.object.select_all(action='DESELECT')
    for o in ob:o.select_set(True)
    bpy.context.view_layer.objects.active=b;bpy.ops.object.join();rm=b.modifiers.new('r','REMESH');rm.mode='VOXEL';rm.voxel_size=.017;rm.use_smooth_shade=True;sm=b.modifiers.new('s','SMOOTH');sm.iterations=14;sm.factor=.6
    blob((-1.28,-.50,.62),(.07,.07,.11));blob((-1.28,-.50,.03),(.20,.14,.05));blob((1.12,-1.02,.02),(.15,.11,.05))
    v=[];f=[];N,K=14,96
    for i in range(N+1):
        q=i/N
        for k in range(K):ph=2*math.pi*k/K;egg=1+.10*math.cos(ph);v.append((C0.x+(A-.07)*.965*q*math.cos(ph)*egg,(B_-.07)*.965*q*math.sin(ph)*egg,C0.z-.075+.05*(1-q**6)+.012*math.sin(5*q+ph)))
    for i in range(N):
        for k in range(K):f.append((i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k))
    mesh('sauce',v,f,sa,smooth=True)
    area((-6,-6,8),(0,0,2),6,900,(1,.93,.86));area((7,-2,6),(0,0,2.5),4,520,(1,.8,.66),sy=7);area((0,-10,3),(0,0,2),6,260,(1,.93,.86));area((0,4,9),(0,0,3),5,300,(1,.9,.8));c=cam((-.2,-14.2,6.9),(.10,0,2.05),58);c.data.shift_y=.03
if MODE=='box':
    backdrop();pa=mat('pa',(.86,.80,.68),.8);noise_bump(pa,50,.05,.01);top=img_mat('boxtop.png',.8);wd=M_wood();ch,gr=M_chili(),M_green()
    # sleeve lies at the back, drawer pulled toward the camera; sticks along Y
    X,Y,Z=3.3,2.6,.95
    def slab(c,s_,m,b=.025):return box(c,s_,m,b,4)
    sy=2.2
    slab((0,sy,Z+.03),(X+.16,Y,.06),pa);slab((0,sy,.03),(X+.16,Y,.06),pa);slab((-(X+.1)/2,sy,Z/2+.03),(.06,Y,Z),pa);slab(((X+.1)/2,sy,Z/2+.03),(.06,Y,Z),pa)
    q=mesh('t',[(-X/2-.06,sy-Y/2+.02,Z+.064),(X/2+.06,sy-Y/2+.02,Z+.064),(X/2+.06,sy+Y/2-.02,Z+.064),(-X/2-.06,sy+Y/2-.02,Z+.064)],[(0,1,2,3)],top);u=q.data.uv_layers.new()
    for i,l in enumerate(q.data.loops):u.data[i].uv=[(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
    dy=-.35;dl=3.9
    slab((0,dy,.09),(X,dl,.05),pa);slab((-X/2+.03,dy,.45),(.05,dl,.72),pa);slab((X/2-.03,dy,.45),(.05,dl,.72),pa);slab((0,dy-dl/2,.45),(X,.05,.72),pa)
    def cm(o,L,R,b,side,rot,roll):
        pre=set(bpy.data.objects);chili((0,0,0),L,R,b,ch,gr,side);sweep([(0,0,-3.0),(0,0,-.01)],[.085,.085],wd,sq=True)
        e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
        for ob in set(bpy.data.objects)-pre-{e}:ob.parent=e
        e.location=o;e.rotation_euler=rot;return e
    n=9
    for k in range(n):
        x=-X/2+.26+(X-.52)*k/(n-1);cm((x,-1.02+random.uniform(-.05,.05),.52+random.uniform(-.02,.03)),1.0,.155,.18,random.choice((-1,1)),(math.pi/2,0,random.uniform(-.03,.03)),0)
    for k in range(n-1):
        x=-X/2+.43+(X-.86)*k/(n-2);cm((x,-1.0+random.uniform(-.06,.06),.30),1.0,.15,.18,random.choice((-1,1)),(math.pi/2,0,random.uniform(-.03,.03)),0)
    # one match out of the box, in front
    cm((.35,-3.75,.20),1.15,.19,.30,1,(math.pi/2,0,math.radians(68)),0)
    area((-6,-5,8),(0,0,.5),5,900,(1,.92,.84));area((7,1,5),(0,0,.5),4,460,(1,.8,.66),sy=6);area((0,-9,5),(0,-1,.5),6,260,(1,.93,.86));c=cam((1.2,-11.6,9.6),(.12,-.9,.30),49);c.data.shift_y=.02
render(OUT)
