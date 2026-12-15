# كروت «مدار»: mode cover foil emboss uv edge
from bl import *
import time,random
W,H,SPP=[int(x) for x in sys.argv[1:4]];mode=sys.argv[4];out=sys.argv[5];t0=time.time()
reset(W,H,SPP);world(.006)
CW,CH,TH=3.4,2.2,.05
def img(n,p):
    i=n.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(p));i.image.colorspace_settings.name='Non-Color';i.interpolation='Cubic';return i
def cardmat(kind,paper=(.016,.016,.018)):
    m=mat(kind,paper,.62);n=m.node_tree;b=bs(m);L=n.links.new
    ns=n.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=160;ns.inputs['Detail'].default_value=6
    b1=n.nodes.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.10;b1.inputs['Distance'].default_value=.004;L(ns.outputs[0],b1.inputs['Height'])
    t=img(n,'tex/uv.png' if kind=='uv' else 'tex/logo.png');ts=img(n,'tex/uv_s.png' if kind=='uv' else 'tex/logo_s.png')
    b2=n.nodes.new('ShaderNodeBump');L(ts.outputs[0],b2.inputs['Height']);L(b1.outputs[0],b2.inputs['Normal']);b2.inputs['Distance'].default_value={'foil':-.01,'emboss':.085,'uv':.012}[kind];b2.inputs['Strength'].default_value={'foil':.6,'emboss':1,'uv':.5}[kind];L(b2.outputs[0],b.inputs['Normal'])
    if kind!='emboss':
        g=mat(kind+'2',(.9,.60,.19) if kind=='foil' else (.010,.010,.011),.17 if kind=='foil' else .05,1 if kind=='foil' else 0,coat=0 if kind=='foil' else 1)
        gn=n.nodes.new('ShaderNodeBsdfPrincipled');s=bs(g)
        for k in('Base Color','Roughness','Metallic','Coat Weight','Coat Roughness'):gn.inputs[k].default_value=s.inputs[k].default_value
        L((b2 if kind=='uv' else b2).outputs[0],gn.inputs['Normal']);mx=n.nodes.new('ShaderNodeMixShader');L(t.outputs[0],mx.inputs[0]);L(b.outputs[0],mx.inputs[1]);L(gn.outputs[0],mx.inputs[2])
        o=next(q for q in n.nodes if q.type=='OUTPUT_MATERIAL');L(mx.outputs[0],o.inputs[0])
    return m
gold=mat('gold',(.86,.57,.17),.2,1);blk=mat('blk',(.016,.016,.018),.65)
def card(m,loc,rot,edge=None):
    r=.06;pts=[]
    for cx,cy,a0 in((CW/2-r,CH/2-r,0),(-CW/2+r,CH/2-r,90),(-CW/2+r,-CH/2+r,180),(CW/2-r,-CH/2+r,270)):
        for i in range(7):a=math.radians(a0+15*i);pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    k=len(pts);v=[(x,y,TH) for x,y in pts]+[(x,y,0) for x,y in pts];f=[tuple(range(k)),tuple(reversed(range(k,2*k)))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)]
    o=mesh('card',v,f,m);o.data.materials.append(edge or blk);u=o.data.uv_layers.new()
    for p in o.data.polygons:
        p.material_index=0 if p.index==0 else 1
        for li in p.loop_indices:
            x,y,_=o.data.vertices[o.data.loops[li].vertex_index].co;u.data[li].uv=(x/CW+.5,y/CH+.5)
    o.location=loc;o.rotation_euler=[math.radians(a) for a in rot];return o
stone=mat('stone',(.022,.020,.018),.42);n=stone.node_tree;q=n.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=3;q.inputs['Detail'].default_value=9;bb=n.nodes.new('ShaderNodeBump');bb.inputs['Strength'].default_value=.25;bb.inputs['Distance'].default_value=.03;n.links.new(q.outputs[0],bb.inputs['Height']);n.links.new(bb.outputs[0],bs(stone).inputs['Normal'])
mesh('fl',[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],stone)
w=(1,.92,.8)
if mode=='cover':
    foil,emb,uv=cardmat('foil'),cardmat('emboss',(.17,.010,.018)),cardmat('uv')
    card(uv,(-.25,2.35,1.15),(30,-5,9),gold);card(emb,(.28,.35,1.05),(30,4,-6),gold);card(foil,(-.1,-1.6,1.0),(30,-3,5),gold)
    glow((0,9,7.5),(0,0,1.2),17,7,(1,.86,.66),(.6,.35,.15),5,1.2,cam=False);area((-6,-.5,2.6),(0,0,1.2),.7,330,w,7);area((5.5,1,3.4),(0,0,1),.7,220,(1,.7,.36),7);area((0,-6,7),(0,0,1),3,90,w)
    cam((0,-10.9,10.2),(0,.75,1.35),60,8,(0,-1.5,1.2))
elif mode=='edge':
    random.seed(2);m=cardmat('foil')
    for i in range(26):card(m,(random.uniform(-.05,.05),random.uniform(-.05,.05),i*(TH+.012)),(0,0,random.uniform(-2.5,2.5)+24),gold)
    glow((-3,-9,2.2),(0,0,.8),11,5,(1,.88,.7),(.6,.35,.15),6,1.1,cam=False);glow((8,-3,2.2),(0,0,.8),8,5,(1,.75,.45),(.6,.35,.15),4,1.1,cam=False);glow((0,7,6),(0,0,1.6),12,6,(1,.9,.7),(.6,.35,.15),4,1.2,cam=False)
    cam((.9,-9.6,5.0),(.1,0,1.95),62,6,(0,-1.2,1.3))
else:
    card(cardmat(mode,(.17,.010,.018) if mode=='emboss' else (.016,.016,.018)),(.0,0,0),(0,0,{'foil':-12,'emboss':10,'uv':-12}[mode]),gold)
    if mode=='foil':glow((-1.6,6.4,5.0),(0,0,0),8.5,5,(1,.88,.66),(.7,.42,.18),5,1.5,cam=False);area((-5,-1,3),(0,0,0),1,130,w,4);area((5,0,2),(0,0,0),.7,120,(1,.7,.36),4)
    if mode=='emboss':area((-5.2,2.0,1.35),(0,0,0),.5,460,w,2);area((4,3,3),(0,0,0),2,70,(1,.7,.4));area((0,-5,5),(0,0,0),3,20,w)
    if mode=='uv':glow((-1.2,6.2,4.9),(0,0,0),7,4,(1,.94,.84),(.7,.5,.3),13,.8,cam=False);area((-5,1,2),(0,0,0),.6,80,(1,.7,.4),3)
    cam((0,-5.6,5.5),(0,.62,0),56,4,(0,-.1,0))
bpy.context.scene.view_settings.exposure={'cover':.95,'edge':.9,'uv':.2,'foil':.15,'emboss':.3}[mode]
render(out);print('sec',time.time()-t0)
