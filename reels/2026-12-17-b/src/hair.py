# Draws the subject (a man seen from behind, curly hair) as layers, at 2x:
# img/bg.png (studio grey), img/subject.png (RGBA body+hair), img/pen.png (RGBA: photo cut with a smooth pen path)
import cairocffi as C, numpy as np, math, cv2
S=2; W,H=1000*S,1150*S; rng=np.random.default_rng(7)
def surf(): s=C.ImageSurface(C.FORMAT_ARGB32,W,H); return s,C.Context(s)
def arr(s): return np.ndarray((H,W,4),np.uint8,s.get_data()).copy()   # BGRA premultiplied
cx,cy=500*S,455*S
def R(th):  # hair mass radius by angle (0 = right, -pi/2 = up)
    return S*(285+16*math.sin(3*th+.6)+11*math.sin(7*th+1.3)+7*math.sin(13*th))
def inside(x,y,k=1.0):
    th=math.atan2(y-cy,(x-cx)*1.0); r=math.hypot(x-cx,(y-cy)*1.12)
    return r<R(th)*k and y<cy+235*S
# ---------- background: warm studio grey with soft vignette
s,c=surf(); g=C.RadialGradient(cx,cy-80*S,50*S,cx,cy,900*S); g.add_color_stop_rgb(0,.90,.885,.86); g.add_color_stop_rgb(1,.74,.72,.69)
c.set_source(g); c.paint(); s.write_to_png('img/bg.png')
# ---------- body: shoulders + neck (dark knit), nape skin
b,c=surf()
c.move_to(cx-470*S,H); c.curve_to(cx-450*S,880*S,cx-300*S,800*S,cx-120*S,760*S); c.line_to(cx-95*S,640*S)
c.line_to(cx+95*S,640*S); c.line_to(cx+120*S,760*S); c.curve_to(cx+300*S,800*S,cx+450*S,880*S,cx+470*S,H); c.close_path()
g=C.LinearGradient(0,700*S,0,H); g.add_color_stop_rgb(0,.16,.15,.15); g.add_color_stop_rgb(1,.07,.07,.075); c.set_source(g); c.fill_preserve()
g=C.RadialGradient(cx-250*S,820*S,10*S,cx-250*S,820*S,420*S); g.add_color_stop_rgba(0,1,1,1,.10); g.add_color_stop_rgba(1,1,1,1,0); c.set_source(g); c.fill()
# collar
c.move_to(cx-130*S,770*S); c.curve_to(cx-60*S,815*S,cx+60*S,815*S,cx+130*S,770*S); c.set_line_width(26*S); c.set_source_rgb(.11,.105,.10); c.stroke()
# neck (skin) between hair and collar
c.move_to(cx-100*S,600*S); c.line_to(cx+100*S,600*S); c.line_to(cx+118*S,775*S); c.curve_to(cx+40*S,800*S,cx-40*S,800*S,cx-118*S,775*S); c.close_path()
g=C.LinearGradient(cx-110*S,0,cx+110*S,0); g.add_color_stop_rgb(0,.55,.38,.28); g.add_color_stop_rgb(.4,.70,.50,.38); g.add_color_stop_rgb(1,.45,.31,.23); c.set_source(g); c.fill()
# ---------- hair
h,c=surf()
# dark mass underneath (so gaps between coils read as hair, not holes)
c.new_path()
for i in range(361):
    th=-math.pi+i*2*math.pi/360; r=R(th)*.90; x=cx+r*math.cos(th); y=cy+r*math.sin(th)/1.12; y=min(y,cy+215*S)
    c.line_to(x,y)
c.close_path(); c.set_source_rgb(.075,.055,.045); c.fill()
L=np.array([-.55,-.8]); L/=np.linalg.norm(L)
def coil(x,y,rad,lw,col,a,turns,ph):
    c.new_path(); n=int(18*turns); asp=rng.uniform(.45,.85); dx=rng.uniform(-.6,.6)*S; dy=rng.uniform(.2,.9)*S
    for k in range(n+1):
        u=k/n*turns*2*math.pi+ph; rr=rad*(.55+.45*k/n)
        c.line_to(x+rr*math.cos(u)*asp+k*dx, y+rr*math.sin(u)+k*dy)
    c.set_line_width(lw); c.set_source_rgba(*col,a); c.stroke()
c.set_line_cap(C.LINE_CAP_ROUND)
for layer in range(3):
    N=[9000,9000,6000][layer]
    for _ in range(N):
        th=rng.uniform(-math.pi,math.pi); f=rng.uniform(0,1)**.55*([.98,1.03,1.07][layer])
        r=R(th)*f; x=cx+r*math.cos(th); y=cy+r*math.sin(th)/1.12
        if y>cy+225*S: continue
        nrm=np.array([math.cos(th),math.sin(th)]); lit=max(0,nrm@L)*f
        d=[.05,.035,.03]; hi=[.62,.41,.25]; m=(.08+.95*lit**1.2*rng.uniform(.4,1)+(.2 if layer==2 else 0)*rng.uniform())*(rng.uniform(.3,1) if rng.uniform()<.35 else 1)
        col=tuple(d[i]+(hi[i]-d[i])*min(1,m) for i in range(3))
        coil(x,y,rng.uniform(5,12)*S,rng.uniform(1.1,2.4)*S,col,rng.uniform(.55,.95),rng.uniform(.9,1.9),rng.uniform(0,6.3))
# flyaways: thin wisps leaving the edge
for _ in range(900):
    th=rng.uniform(-math.pi,.15) if rng.uniform()<.85 else rng.uniform(.15,math.pi-.15)
    r=R(th)*rng.uniform(.95,1.02); x=cx+r*math.cos(th); y=cy+r*math.sin(th)/1.12
    if y>cy+200*S: continue
    c.new_path(); c.move_to(x,y); ln=rng.uniform(18,60)*S; a=th+rng.uniform(-.6,.6)
    for k in range(1,13):
        a+=rng.uniform(-.35,.35); x+=ln/12*math.cos(a); y+=ln/12*math.sin(a)/1.05; c.line_to(x,y)
    lit=max(0,np.array([math.cos(th),math.sin(th)])@L)
    c.set_line_width(rng.uniform(.5,1.1)*S); c.set_source_rgba(.20+.3*lit,.13+.2*lit,.09+.12*lit,rng.uniform(.5,.9)); c.stroke()
H_=arr(h); B_=arr(b); BG=arr(s)
def over(top,bot):
    a=top[...,3:4].astype(np.float32)/255; return (top.astype(np.float32)+bot.astype(np.float32)*(1-a)).clip(0,255).astype(np.uint8)
subj=over(H_,B_)
cv2.imwrite('img/subject.png',subj[...,:3]*0+cv2.cvtColor(subj,cv2.COLOR_BGRA2BGR)*0+subj[...,:3]) if False else None
def unprem(p):
    a=p[...,3:4].astype(np.float32)/255; rgb=np.where(a>0,p[...,:3]/np.maximum(a,1e-3),0).clip(0,255).astype(np.uint8); return np.dstack([rgb,p[...,3]])
cv2.imwrite('img/subject.png',unprem(subj))
photo=over(subj,BG)
# ---------- the pen path: a smooth curve that hugs the mass loosely (cuts the wisps, keeps grey between curls)
pts=[]
for i in range(9):
    th=-math.pi-.62+i*(math.pi+1.24)/8
    r=R(th)*1.1; x=cx+r*math.cos(th); y=cy+r*math.sin(th)/1.12
    pts.append((x,min(y,cy+215*S)))
pts=pts+[(cx+108*S,cy+232*S),(cx-108*S,cy+232*S)]
m,c=surf(); n=len(pts); c.move_to(*pts[0])
for i in range(n):
    p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n]
    c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
c.close_path(); c.set_source_rgb(1,1,1); c.fill()
# body part of the path follows the shoulders exactly (the hair is the hard part)
c.set_source_rgb(1,1,1); c.mask_surface(b,0,0)
M=arr(m)[...,3:4].astype(np.float32)/255
pen=(photo.astype(np.float32)*M).astype(np.uint8); pen[...,3]=(M[...,0]*255).astype(np.uint8)
cv2.imwrite('img/pen.png',unprem(pen))
json_pts=[(round(x/S,1),round(y/S,1)) for x,y in pts]
open('img/pen-points.json','w').write(str(json_pts).replace('(','[').replace(')',']'))
print('ok')
