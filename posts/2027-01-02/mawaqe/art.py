import glob,random
from poster import *
from playwright.sync_api import sync_playwright
G='#10261f'
def svgw(w,h,b,bg='#F3E9D6'):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" style="position:absolute;inset:0;width:100%;height:100%"><rect width="{w}" height="{h}" fill="{bg}"/>{b}</svg>'
P={}
for i in range(1,16):P[f'n{i}']=(400,240,f'<div style="position:absolute;inset:0;background:#EFE3CB;display:flex;align-items:center;justify-content:center;font:700 150px Plex;color:#1b1b1b;padding-bottom:10px">{i}</div>')
def T(t,f,s,x,y,c,w=700,al='center'):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:{al};font-family:{f};font-size:{s}px;line-height:1.05;color:{c};direction:rtl">{t}</div>'
def star(cx,cy,r,k=8,q=.5,c='#fff',rot=0):
    import math
    return '<polygon fill="'+c+'" points="'+' '.join(f'{cx+(r if i%2==0 else r*q)*math.cos(math.pi*i/k+rot):.1f},{cy+(r if i%2==0 else r*q)*math.sin(math.pi*i/k+rot):.1f}' for i in range(2*k))+'"/>'
# invented vintage covers (700x1000)
P['c1']=(1080,1440,poster())
P['c2']=(700,1000,svgw(700,1000,'<circle cx="350" cy="610" r="250" fill="#1F4F3C"/><circle cx="350" cy="610" r="170" fill="#E9B44C"/><path d="M230 560h210v90a105 105 0 0 1-210 0z" fill="#F3E2C0"/><path d="M440 580q70 0 60 55t-75 50" fill="none" stroke="#F3E2C0" stroke-width="22"/><path d="M290 520q-22-40 8-74t4-70M350 520q-22-40 8-74t4-70" fill="none" stroke="#F3E2C0" stroke-width="13" stroke-linecap="round"/>','#C9502E')+T('قهوة العصر','Mom',120,0,90,'#F3E2C0')+T('قصص قصيرة','Plex',34,0,920,'#F3E2C0'))
P['c3']=(700,1000,svgw(700,1000,''.join(f'<rect y="{300+i*50}" width="700" height="50" fill="{("#B3261E","#111","#F1E6D0","#111")[i%4]}"/>' for i in range(14))+''.join(f'<path d="M{j*70} {400+i*200}l35-50 35 50-35 50z" fill="#F1E6D0"/><path d="M{j*70+18} {400+i*200}l17-24 17 24-17 24z" fill="#B3261E"/>' for i in range(3) for j in range(10)),'#F1E6D0')+T('سدو','Rub',300,0,0,'#111'))
P['c4']=(700,1000,svgw(700,1000,'<path d="M0 640q175-90 350 0t350 0v360H0z" fill="#0E3B5A"/><path d="M0 740q175-90 350 0t350 0v260H0z" fill="#0A2A43"/><circle cx="500" cy="330" r="110" fill="#F4E4BC"/><path d="M210 620L350 330l16 290z" fill="#F4E4BC"/><path d="M170 640h260l-50 62H220z" fill="#D9662B"/>','#2E86A0')+T('ليل البحر','Zaf',150,0,70,'#F4E4BC')+T('ديوان','Plex',36,0,920,'#F4E4BC'))
P['c5']=(700,1000,svgw(700,1000,''.join(star(117+233*i,200+233*j,112,8,.72,['#E0A526','#F3E6C8'][(i+j)%2],.39)+star(117+233*i,200+233*j,58,8,.72,'#16324F',.39) for i in range(3) for j in range(3)),'#16324F')+T('نقوش','Rub',260,0,760,'#F3E6C8'))
P['c6']=(700,1000,svgw(700,1000,'<rect x="90" y="330" width="520" height="560" fill="#E8C07A"/><path d="M180 890V620a170 170 0 0 1 340 0v270z" fill="#5A2A1B"/><path d="M225 890V625a125 125 0 0 1 250 0v265z" fill="#8A4A2B"/><path d="M350 500v390" stroke="#5A2A1B" stroke-width="9"/><circle cx="325" cy="720" r="12" fill="#E8C07A"/><circle cx="375" cy="720" r="12" fill="#E8C07A"/>','#B8472A')+T('باب الفريج','Zaa',150,0,60,'#F7E7C4'))
P['b1']=(840,1100,'<div style="position:absolute;left:0;top:0;width:1080px;height:1414px;transform:scale(.7778);transform-origin:0 0">'+poster().replace('سوالف وقهوة على البحر','قهوة مختصة').replace('الخميس 14 يناير 2027','250 غم')+'</div>')
P['b2']=(700,945,P['c2'][2].replace('قصص قصيرة','حب محموص · 250 غم').replace('top:920px','top:872px'))
# logo cards (600x600) : our own marks
K='#111';W0='#F4EFE4'
M=['<circle cx="300" cy="300" r="190"/><circle cx="300" cy="300" r="95" fill="#F4EFE4"/><rect x="300" y="90" width="230" height="210" fill="#F4EFE4"/>',
 ''.join(f'<rect x="{110+i*80}" y="{300-60*(i+1) if i<3 else 300-60*(6-i)}" width="52" height="{120*(i+1) if i<3 else 120*(6-i)}"/>' for i in range(5)),
 '<path d="M110 300a190 190 0 0 1 380 0z"/><path d="M110 330a190 190 0 0 0 380 0h-95a95 95 0 0 1-190 0z"/>',
 star(300,300,210,8,.62,K)+'<circle cx="300" cy="300" r="62" fill="#F4EFE4"/>',
 '<path d="M110 490V110h120l140 210V110h120v380H370L230 280v210z"/>',
 '<path d="M300 90l182 105v210L300 510 118 405V195z"/><path d="M300 200l87 50v100l-87 50-87-50V250z" fill="#F4EFE4"/><path d="M300 300l182-105v210z" fill="#F4EFE4" opacity="0"/>',
 ''.join(f'<path d="M{110+i*42} 490a{380-i*84} {380-i*84} 0 0 1 {380-i*84} -{380-i*84}" fill="none" stroke="#111" stroke-width="44" transform="translate(0 0)"/>' for i in range(0)) +'<path d="M110 490A380 380 0 0 1 490 110V200A290 290 0 0 0 200 490zM270 490A220 220 0 0 1 490 270V360A130 130 0 0 0 360 490zM430 490a60 60 0 0 1 60-60v60z"/>',
 '<path d="M130 330c0-120 80-200 170-230 90 30 170 110 170 230 0 100-75 165-170 165S130 430 130 330z"/><path d="M215 300v40a85 85 0 0 0 170 0v-40h-46v36a39 39 0 0 1-78 0v-36z" fill="#F4EFE4"/><circle cx="300" cy="258" r="24" fill="#F4EFE4"/>',
 '<path d="M110 110h175v175H110zM315 110h175v175a175 175 0 0 1-175-175zM110 315a175 175 0 0 1 175 175H110zM315 315h175v175H315z"/>',
 '<path d="M90 380q105-130 210 0t210 0v90q-105 130-210 0t-210 0z"/><circle cx="300" cy="190" r="86"/>',
 '<path d="M300 90L510 490H390L300 318 210 490H90z"/>','<circle cx="215" cy="300" r="125"/><path d="M385 175a125 125 0 1 1 0 250 160 160 0 0 0 0-250z"/>']
for i,m in enumerate(M):P[f'm{i}']=(600,600,svgw(600,600,f'<g fill="{K}">{m}</g>',W0))
# dieline sheet 3150x2660 units/1000
def die():
    t,w,l,hh,f,tk,du=150,500,1000,1300,500,170,330;X=[0,t,t+w,t+w+l,t+2*w+l,t+2*w+2*l];y0,y1=f+tk,f+tk+hh;r=60
    cut=f'M{X[1]} {y0}L{X[0]} {y0+70}V{y1-70}L{X[1]} {y1}L{X[1]+30} {y1+du}H{X[2]-70}L{X[2]} {y1+60}V{y1}H{X[3]}L{X[3]+30} {y1+du}H{X[4]-70}L{X[4]} {y1+60}V{y1+f}L{X[4]+40} {y1+f+tk}H{X[5]-40}L{X[5]} {y1+f}V{y0}H{X[4]}V{y0-60}L{X[4]-70} {y0-du}H{X[3]+30}L{X[3]} {y0}V{y0-f}L{X[3]-40} {y0-f-tk}H{X[2]+40}L{X[2]} {y0-f}V{y0-60}L{X[2]-70} {y0-du}H{X[1]+30}Z'
    cr=''.join(f'M{x} {y0}V{y1}' for x in X[1:5])+f'M{X[1]} {y0}H{X[5]}M{X[1]} {y1}H{X[5]}M{X[2]} {y0-f}H{X[3]}M{X[4]} {y1+f}H{X[5]}'
    return cut,cr
cut,cr=die()
lab=lambda x,y,s:f'<text x="{x}" y="{y}" font-family="Plex" font-weight="600" font-size="92" fill="#1F3FBF" text-anchor="middle">{s}</text>'
P['die']=(1575,1330,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3150 2640" style="position:absolute;inset:0;width:100%;height:100%"><rect width="3150" height="2640" fill="#F4EEDF"/><path d="{cut}" fill="none" stroke="#1F3FBF" stroke-width="26"/><path d="{cr}" fill="none" stroke="#E4572E" stroke-width="15" stroke-dasharray="58 34"/>'+lab(1150,1350,'100 mm')+lab(400,1350,'50')+lab(1900,1350,'50')+f'<text transform="translate(2740 1320) rotate(-90)" font-family="Plex" font-weight="600" font-size="92" fill="#1F3FBF" text-anchor="middle">130 mm</text></svg>')
if __name__=='__main__':
    import json;json.dump(cut,open('tex/cut.json','w'))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        import sys
        for k,(w,h,x) in P.items():
            if sys.argv[1:] and k not in sys.argv[1:]:continue
            g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1.5 if k[0] in 'cd' else 1);open('_t.html','w').write(f'<meta charset=utf8><style>{FF}*{{margin:0;box-sizing:border-box}}body{{position:fixed;width:{w}px;height:{h}px;overflow:hidden}}</style>'+x);g.goto('file:///home/claude/work/khizana/_t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(180);g.screenshot(path=f'tex/{k}.png');g.close()
