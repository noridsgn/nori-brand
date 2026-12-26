import sys,os
from comp import *
from playwright.sync_api import sync_playwright
W,H=1080,1440
FD='file:///root/.fonts/IBMPlexSansArabic-'
CSS=''.join('@font-face{font-family:Plex;font-weight:%d;src:url(%s%s.ttf)}'%(w,FD,n) for w,n in((400,'Regular'),(600,'SemiBold'),(700,'Bold')))+'''
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1440px;overflow:hidden;background:#0C0C0E;color:#F4F1EA;font-family:Plex;direction:rtl;position:relative}
.bg{position:absolute;inset:0;width:1080px;height:1440px}.a{position:absolute}
h1{position:absolute;right:72px;left:72px;top:92px;font-weight:700;font-size:112px;line-height:1.3;letter-spacing:-1px}h1.m{font-size:100px}b,.g{color:#E6B84C;font-weight:700}
.sub{position:absolute;right:76px;left:76px;font-size:36px;line-height:1.55;font-weight:400;color:#E4DFD6}
.ft{position:absolute;left:72px;right:72px;bottom:46px;display:flex;justify-content:space-between;align-items:center;font-size:27px;font-weight:600;color:#D9D4CB}.ft span:first-child{direction:ltr}
.c{display:flex;align-items:center;justify-content:center;text-align:center}.en{direction:ltr;unicode-bidi:isolate;font-weight:700}
.lb{font-size:27px;font-weight:600;color:#E4DED2}
'''
def place(img,s,dx=0,dy=0):
    h,w=img.shape[:2];M=np.float32([[s,0,(W-w*s)/2+dx],[0,s,(H-h*s)/2+dy]]);im=cv2.GaussianBlur(img,(0,0),.45/s) if s<.9 else img
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),M
INK=[12,12,14]
def grad(img,top=.9,th=520,bot=.8,bh=360):
    y=np.arange(H,dtype=np.float32);a=top*np.clip(1-y/th,0,1)**1.1;b=bot*np.clip(1-(H-y)/bh,0,1)**1.1;k=np.maximum(a,b)[:,None,None];ink=np.array(INK,np.float32);return (img*(1-k)+ink*k).astype(np.uint8)
_p=None
def shoot(name,bg,body):
    global _p
    os.makedirs(os.path.dirname(name),exist_ok=True);bp=os.path.abspath(name+'_bg.jpg');rng=np.random.default_rng(5);n=rng.normal(0,2.6,bg.shape[:2])[...,None];cv2.imwrite(bp,np.clip(bg+n,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97])
    hp=os.path.abspath(name+'.html');open(hp,'w').write(f'<!DOCTYPE html><html lang=ar><meta charset=utf-8><style>{CSS}</style><body><img class=bg src="{os.path.basename(bp)}">{body}</body></html>')
    if not _p:_p=sync_playwright().start();shoot.b=_p.chromium.launch(executable_path='/usr/bin/google-chrome');shoot.g=shoot.b.new_page(viewport={'width':W,'height':H})
    g=shoot.g;g.goto('file://'+hp);g.evaluate('document.fonts.ready');assert g.evaluate("document.fonts.check('700 40px Plex')");g.wait_for_timeout(150);g.screenshot(path=name+'.png')
    cv2.imwrite(name+'.jpg',cv2.imread(name+'.png'),[cv2.IMWRITE_JPEG_QUALITY,95])
FT=lambda t='اسحب ←':f'<div class=ft><span>@nori.dsgn</span><span>{t}</span></div>'
def T(x,y,w,h,s,cls='c',st=''):return f'<div class="a {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}">{s}</div>'
def rrpaste(bg,img,x,y,r=26,border=None):
    h,w=img.shape[:2];m=np.zeros((h*2,w*2),np.uint8);R=r*2;cv2.rectangle(m,(R,0),(w*2-R,h*2),255,-1);cv2.rectangle(m,(0,R),(w*2,h*2-R),255,-1)
    for a,b in((R,R),(w*2-R,R),(R,h*2-R),(w*2-R,h*2-R)):cv2.circle(m,(a,b),R,255,-1)
    m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.;o=bg.copy();o[y:y+h,x:x+w]=(o[y:y+h,x:x+w]*(1-m)+img*m).astype(np.uint8);return o
def nun(bg,cx,cy,s):
    n=cv2.imread('nun.png');n=n[690:1230,240:840];n=cv2.resize(n,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=n.shape[:2];x,y=int(cx-w/2),int(cy-h/2);o=bg.copy();o[y:y+h,x:x+w]=U(screen(F(o[y:y+h,x:x+w]),np.clip(F(n)-.02,0,1)));return o
def cta(word,file,y=1010):
    return T(72,y,936,118,f'<span style="color:#0C0C0E;font-weight:700;font-size:50px">{word}</span>','c','background:#F4F1EA;border-radius:59px;justify-content:flex-start;padding:0 52px')+T(88,y+16,86,86,'<svg width="40" height="40" viewBox="0 0 24 24"><path d="M3 12 21 3l-5 9 5 9z" fill="#0C0C0E"/></svg>','c','background:#E6B84C;border-radius:50%')+f'<p class=sub style="top:{y+142}px;font-size:36px;color:#F6F2EA">{file}</p>'
