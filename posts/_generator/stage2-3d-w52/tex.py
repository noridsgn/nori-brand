from playwright.sync_api import sync_playwright as P
import cv2,numpy as np
F="".join("@font-face{font-family:Plex;font-weight:%d;src:url(file:///root/.fonts/IBMPlexSansArabic-%s.ttf)}"%(w,n) for w,n in((400,'Regular'),(600,'SemiBold'),(700,'Bold')))+"@font-face{font-family:Inter;font-weight:600;src:url(file:///root/.fonts/Inter-SemiBold.otf)}*{margin:0;box-sizing:border-box}body{font-family:Plex;overflow:hidden}"
T='#A9472A'  # terracotta ink
# coffee bag front print, on white = no ink
bag=f'''<body style="background:#fff;width:1000px;height:1300px;position:relative" dir="rtl">
<svg width="1000" height="1300" style="position:absolute;inset:0"><g fill="none" stroke="{T}" stroke-width="1.6">{''.join(f'<path d="M0 {880+i*14} Q500 {840+i*14} 1000 {880+i*14}"/>' for i in range(16))}</g>
<circle cx="500" cy="420" r="210" fill="#E9D9B8"/><circle cx="500" cy="420" r="210" fill="none" stroke="{T}" stroke-width="6"/></svg>
<div style="position:absolute;top:300px;width:1000px;text-align:center;font:700 200px/1.2 Plex;color:{T}">طين</div>
<div style="position:absolute;top:690px;width:1000px;text-align:center;font:600 64px/1.3 Plex;color:#2A1810">قهوة مختصة</div>
<div style="position:absolute;top:780px;width:1000px;text-align:center;font:400 44px/1.3 Plex;color:#6E5A4A">محمصة صغيرة · 250 غ</div>
<div style="position:absolute;top:1170px;width:1000px;text-align:center;font:600 40px/1 Inter;letter-spacing:12px;color:{T};direction:ltr">TEEN ROASTERY</div></body>'''
# قند mark: rounded diamond (sugar cube corner-on) + two dots (the ق dots)
def mk(s,c):return f'<svg viewBox="-70 -70 140 150" width="{s}" height="{s*150/140}"><rect x="-34" y="-14" width="68" height="68" rx="14" transform="rotate(45,0,20)" fill="{c}"/><circle cx="-14" cy="-38" r="9" fill="{c}"/><circle cx="14" cy="-38" r="9" fill="{c}"/></svg>'
PL,CR='#4A2340','#F1E6D4'
card=f'<body style="background:{CR};width:1400px;height:1000px;display:flex;align-items:center;justify-content:center;gap:70px" dir="rtl">{mk(300,PL)}<div style="font:700 300px/1.2 Plex;color:{PL}">قند</div></body>'
def pat(offset,two,bg,fg,sz=1600,step=200):
    s=''
    for r in range(sz//step+2):
        for c in range(sz//step+2):
            x=c*step+(step/2 if offset and r%2 else 0);y=r*step
            s+=f'<g transform="translate({x},{y})"><g transform="scale(1.1)"><rect x="-34" y="-14" width="68" height="68" rx="14" transform="rotate(45,0,20)" fill="{fg}"/><circle cx="-14" cy="-38" r="9" fill="{fg}"/><circle cx="14" cy="-38" r="9" fill="{fg}"/></g></g>'
            if two:
                xs,ys=x+step/2-(step/2 if offset and r%2 else 0)*0,y+step/2
                s+=f'<circle cx="{x+step/2}" cy="{y+step/2+10}" r="9" fill="{fg}" opacity=".55"/>' if not offset else f'<g transform="translate({x+step/2},{y+step/2}) scale(.38)"><rect x="-34" y="-14" width="68" height="68" rx="14" transform="rotate(45,0,20)" fill="{fg}"/><circle cx="-14" cy="-38" r="9" fill="{fg}"/><circle cx="14" cy="-38" r="9" fill="{fg}"/></g>'
    return f'<body style="background:{bg};width:{sz}px;height:{sz}px"><svg width="{sz}" height="{sz}">{s}</svg></body>'
# can label: 2860x1000, u=.5 faces camera
TE,CO,CRM='#0F4C4A','#E9785B','#F4EBDD'
def can(bad):
    if bad:
        front=f'<div style="position:absolute;left:0;right:0;top:120px;text-align:center;font:700 620px/1.1 Plex;color:{CRM};letter-spacing:90px">نبع</div><div style="position:absolute;left:520px;right:520px;top:840px;font:600 62px/1.3 Plex;color:{CRM};display:flex;justify-content:space-between"><span>عصير برتقال طبيعي</span><span>بدون سكر مضاف</span></div>'
    else:
        front=f'<svg style="position:absolute;left:1230px;top:70px" width="400" height="400"><circle cx="200" cy="200" r="150" fill="{CO}"/><circle cx="200" cy="200" r="150" fill="none" stroke="{CRM}" stroke-width="10"/></svg><div style="position:absolute;left:1030px;width:800px;top:450px;text-align:center;font:700 260px/1.15 Plex;color:{CRM}">نبع</div><div style="position:absolute;left:1030px;width:800px;top:800px;text-align:center;font:600 60px/1.3 Plex;color:{CRM}">عصير برتقال طبيعي</div>'
    back=f'<div style="position:absolute;left:0;width:470px;top:250px;padding:0 60px;font:400 34px/1.55 Plex;color:{CRM};text-align:right">المكونات: برتقال 100٪<br>القيمة الغذائية لكل 330 مل</div><svg style="position:absolute;left:80px;top:600px" width="330" height="200"><rect width="330" height="200" fill="#fff"/>{"".join(f"<rect x={18+i*6} y=16 width={(i*7)%3+1} height=150 fill=#000 />" for i in range(48))}</svg><div style="position:absolute;right:0;width:470px;top:250px;padding:0 60px;font:400 34px/1.55 Plex;color:{CRM};text-align:right">يحفظ بارد<br>رجّ العلبة قبل الفتح</div>'
    return f'<body style="background:{TE};width:2860px;height:1000px;position:relative" dir="rtl"><svg width="2860" height="1000" style="position:absolute"><rect y="0" width="2860" height="40" fill="{CO}"/><rect y="960" width="2860" height="40" fill="{CO}"/></svg>{front}{back}</body>'
pg={'bag':(1000,1300,bag),'card':(1400,1000,card),'grid':(1600,1600,pat(False,False,CR,PL)),'offset':(1600,1600,pat(True,True,CR,PL)),'can_good':(2860,1000,can(False)),'can_bad':(2860,1000,can(True))}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for k,(w,h,html) in pg.items():
        g=b.new_page(viewport={'width':w,'height':h});open(f'tex/{k}.html','w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{F}</style>{html}');g.goto(f'file:///home/claude/w/c/tex/{k}.html');g.evaluate('document.fonts.ready');assert ('Plex' not in html) or g.evaluate("document.fonts.check('700 40px Plex')");g.wait_for_timeout(200);g.screenshot(path=f'tex/{k}.png')
# three paper versions of the bag print
pr=cv2.imread('tex/bag.png').astype(np.float32)/255
cv2.imwrite('tex/bag_coat.png',(pr*255).astype(np.uint8))
ink=1-pr;ink=cv2.GaussianBlur(ink,(0,0),1.6);ink=np.clip(ink*1.18,0,1)  # dot gain: ink spreads + sinks
g=ink.mean(-1,keepdims=True);ink=ink*.82+g*.18
paper=np.array([.86,.92,.95],np.float32)  # warm cream (BGR)
cv2.imwrite('tex/bag_unc.png',(np.clip(paper*(1-ink*.97),0,1)*255).astype(np.uint8))
rng=np.random.default_rng(2);n=cv2.GaussianBlur(rng.normal(0,1,pr.shape[:2]).astype(np.float32),(0,0),1.2)[...,None]*.035
kraft=np.array([.30,.48,.66],np.float32)+n
cv2.imwrite('tex/bag_kraft.png',(np.clip(kraft*pr,0,1)*255).astype(np.uint8))
print('tex ok')
