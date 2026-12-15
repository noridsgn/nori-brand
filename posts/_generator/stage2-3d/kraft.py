# kraft gift box for the Multiply slide; prints the front-face corners in pixels
from bl import *
from bpy_extras.object_utils import world_to_camera_view as wc
W,H,SPP=[int(x) for x in sys.argv[1:4]];out=sys.argv[4];reset(W,H,SPP);world(.02)
def kr(nm,c):
    m=mat(nm,c,.85);n=m.node_tree;t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=150;t.inputs['Detail'].default_value=12;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(c[0]*.86,c[1]*.85,c[2]*.82,1);r.color_ramp.elements[1].color=(c[0]*1.1,c[1]*1.1,c[2]*1.1,1);n.links.new(t.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],bs(m).inputs['Base Color'])
    b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.01;n.links.new(t.outputs[0],b.inputs['Height']);n.links.new(b.outputs[0],bs(m).inputs['Normal']);return m
k=kr('k',(.46,.27,.13));a=box((0,0,1.3),(2.6,2.0,2.6),k,.025);b=box((0,0,2.55),(2.72,2.12,.62),k,.025)
g=mat('rib',(.7,.42,.12),.35,.9);c=box((0,0,2.57),(2.74,2.14,.1),g,.01)
e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
for o in(a,b,c):o.parent=e
e.rotation_euler=(0,0,math.radians(-24))
fl=mat('fl',(.013,.012,.011),.3,coat=.2);mesh('fl',[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],fl);mesh('w',[(-30,8,-1),(30,8,-1),(30,8,30),(-30,8,30)],[(0,1,2,3)],mat('w',(.02,.018,.016),.9))
area((-5,-5,5),(0,0,1.3),2,620,(1,.9,.75),4);area((5,2.5,3.4),(0,0,1.4),.8,320,(1,.68,.34),5);area((0,5.4,3),(0,8,2.6),3,210,(1,.6,.25))
cm=cam((0,-12,3.5),(0,0,2.25),62,5,(0,-1,1.3));bpy.context.view_layer.update()
print('CORN',[[round(q.x*W,1),round((1-q.y)*H,1)] for q in(wc(bpy.context.scene,cm,e.matrix_world@Vector(p)) for p in((-1.05,-1.0,2.16),(1.05,-1.0,2.16),(1.05,-1.0,.06),(-1.05,-1.0,.06)))])
render(out)
