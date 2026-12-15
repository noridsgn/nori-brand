from slides import *
import pypdfium2 as pq
PH=1350
css=CSS.replace('1440px','1350px').split('.bg{')[0].replace('overflow:hidden;','').replace('width:1080px;height:1350px;','')+'''
@page{size:1080px 1350px;margin:0}body{-webkit-print-color-adjust:exact}
.p{width:1080px;height:1350px;position:relative;overflow:hidden;background:#0C0C0E;break-after:page}.p:last-child{break-after:auto}
.p>img{position:absolute;left:0;top:0;width:1080px}.fade{position:absolute;left:0;right:0;height:260px;background:linear-gradient(transparent,#0C0C0E)}
h1{position:absolute;right:80px;left:80px;font-weight:700;font-size:96px;line-height:1.3}b{color:#E6B84C}.x{position:absolute;right:80px;left:80px}
.f{position:absolute;left:80px;right:80px;bottom:48px;display:flex;justify-content:space-between;font-size:24px;color:#A8A298;font-weight:600}.en{direction:ltr;unicode-bidi:isolate;font-weight:700}
.r{display:flex;gap:26px;border-top:2px solid #2E2C28;padding:22px 0;font-size:33px;line-height:1.55}.r b{flex:none;width:190px}
.a{position:absolute}.kb{display:inline-block;background:#F4F1EA;color:#0C0C0E;border-radius:14px;padding:6px 26px;font-size:34px}.li{border-top:2px solid #2E2C28;padding:24px 0;font-size:36px;line-height:1.5;display:flex;gap:24px}.li i{flex:none;width:38px;height:38px;border:3px solid #E6B84C;border-radius:8px;margin-top:8px}
'''
def im(n,a):
    p=os.path.abspath(f'out/pdf/{n}.jpg');cv2.imwrite(p,a,[cv2.IMWRITE_JPEG_QUALITY,90]);return 'file://'+p
def make(fn,title,pages):
    h=''.join(f'<section class=p>{b}<div class=f><span class=en>@nori.dsgn</span><span>{title}</span></div></section>' for b in pages)
    open('out/pdf/x.html','w').write(f'<!DOCTYPE html><html lang=ar><meta charset=utf-8><title>{title}</title><style>{css}</style><body>{h}</body></html>')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1350});g.goto('file://'+os.path.abspath('out/pdf/x.html'));g.evaluate('document.fonts.ready');g.wait_for_timeout(400)
        print(fn,g.evaluate("[...document.querySelectorAll('.p')].map(s=>Math.round(s.querySelector('.f').getBoundingClientRect().top-Math.max(...[...s.querySelectorAll('.x,h1')].map(e=>e.getBoundingClientRect().bottom))))"));g.pdf(path=fn,width='1080px',height='1350px',print_background=True)
    d=pq.PdfDocument(fn);cv2.imwrite(f'out/pdf/prev_{len(pages)}_{os.path.basename(fn)[-9:-4].encode().hex()[:6]}.png',np.hstack([np.array(d[i].render(scale=400/d[i].get_width()).to_pil().convert('RGB').resize((400,500)))[...,::-1] for i in range(len(d))]))
def cover(n,img,t,s):return f'<img src="{im(n,img)}"><h1 style="top:90px;font-size:116px">{t}</h1><p class=x style="top:410px;font-size:36px;line-height:1.6;color:#E4DED2">{s}</p>'
def page(n,img,h,tag,rows,top=640,ba=False):
    L='<div class=x style="top:40px;display:flex;justify-content:space-between;font-size:30px;font-weight:600"><span>قبل</span><b>بعد</b></div>' if ba else ''
    return L.replace('class=x','class=x data-l')*0+f'<img src="{im(n,img[:top+80])}"><div class=fade style="top:{top-180}px"></div><h1 style="top:{top-20}px;font-size:76px">{h}</h1>'+(f'<div class=x style="top:{top+100}px;display:flex;gap:20px;align-items:center">{tag}</div>' if tag else '')+f'<div class=x style="top:{top+(190 if tag else 120)}px">'+''.join(f'<div class=r><b>{a}</b><span>{b}</span></div>' for a,b in rows)+'</div>'+L
def check(h,items,top=90):return f'<h1 style="top:{top}px;font-size:84px">{h}</h1><div class=x style="top:{top+170}px">'+''.join(f'<div class=li><i></i><span>{a}</span></div>' for a in items)+'</div>'
os.makedirs('out/pdf',exist_ok=True)
