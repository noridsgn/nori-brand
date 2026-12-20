# «العدسة» covers for the 4 lighter reels: scene still as backdrop (scaled up), round liquid-glass lens magnifying the key spot, text right on 96 px margin, ن below
import sys;sys.path.insert(0,'/home/claude/w/c')
from comp import glass,F,U
import numpy as np,cv2,os
from playwright.sync_api import sync_playwright
W,H=1080,1920
C={21:('st21.png',(790,790),1.45,'رجّعها <b>مثل أول</b>','لير التعديل يحفظ لك الأصل',-6),
   22:('st22.png',(272,792),1.3,'ورّه الجو <b>بالصور</b>','لوحة جو قبل أول تصميم',5),
   24:('st24.png',(669,975),1.6,'فاصلة <b>إنجليزية</b><br>بجملة عربية','علامات الترقيم العربي',-4),
   26:('st26.png',(396,940),1.35,'اقلب <b>تصميمك</b>','فحص سريع قبل التسليم',7)}
nun=cv2.imread('/home/claude/nori-brand/characters/nun/nun-glass-still.png')
def mk(n):
    f,(cx,cy),zoom,title,grey,rot=C[n];im=cv2.imread(f)
    # backdrop: the scene scaled 1.25 around the key spot, darker at top/bottom
    s=1.25;M=np.float32([[s,0,540-cx*s],[0,s,1080-cy*s]]);bg=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    y=np.arange(H,dtype=np.float32);bg=(bg*.5).astype(np.uint8);k=np.maximum(np.clip((760-y)/220,0,1)*.97,np.clip((y-1420)/200,0,1)*.9)[:,None,None];bg=(bg*(1-k)+np.array([14,12,12])*k).astype(np.uint8)
    R=300;LX,LY=540,1080
    z0=cv2.warpAffine(im,np.float32([[s,0,540-cx*s],[0,s,1080-cy*s]]),(W,H),borderMode=cv2.BORDER_REPLICATE);z=cv2.warpAffine(z0,np.float32([[zoom,0,LX-LX*zoom],[0,zoom,LY-LY*zoom]]),(W,H))
    m=np.zeros((H,W),np.float32);cv2.circle(m,(LX,LY),R,1,-1,cv2.LINE_AA);bg=(bg*(1-m[...,None])+z*m[...,None]).astype(np.uint8)
    bg=glass(bg,LX-R,LY-R,2*R,2*R,R,depth=40)
    # ن below the lens, small tilt for a new pose
    q=cv2.resize(nun,(230,230));q=cv2.warpAffine(q,cv2.getRotationMatrix2D((115,115),rot,1),(230,230));x0,y0=540-115,1440
    msk=np.zeros((230,230),np.float32);cv2.circle(msk,(115,115),104,1,-1);msk=cv2.GaussianBlur(msk,(0,0),8)[...,None]
    reg=F(bg[y0:y0+230,x0:x0+230]);bg[y0:y0+230,x0:x0+230]=U(reg+(1-reg)*F(q)*msk)
    cv2.imwrite(f'cbg{n}.png',bg)
    html=f'''<!DOCTYPE html><meta charset=utf-8><style>@font-face{{font-family:Plex;font-weight:700;src:url(file:///root/.fonts/IBMPlexSansArabic-Bold.ttf)}}@font-face{{font-family:Plex;font-weight:400;src:url(file:///root/.fonts/IBMPlexSansArabic-Regular.ttf)}}
    *{{margin:0}}body{{width:1080px;height:1920px;position:relative;font-family:Plex;direction:rtl;overflow:hidden}}img{{position:absolute;inset:0}}.t{{position:absolute;right:96px;left:96px;top:300px;color:#F4F1EA}}
    .lb{{font:700 34px Plex;color:#E6B84C}}.rl{{width:70px;height:4px;background:#E6B84C;margin:16px 0 26px}}h1{{font:700 92px/1.3 Plex}}h1 b{{color:#E6B84C}}p{{font:400 38px Plex;color:#A5A29B;margin-top:18px}}</style>
    <img src="file://{os.path.abspath(f'cbg{n}.png')}"><div class=t><div class=lb>نوري | NORI</div><div class=rl></div><h1>{title}</h1><p>{grey}</p></div>'''
    open(f'cv{n}.html','w').write(html);return f'cv{n}.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':W,'height':H})
    for n in C:
        h=mk(n);g.goto('file://'+os.path.abspath(h));g.evaluate('document.fonts.ready');assert g.evaluate("document.fonts.check('700 40px Plex')");g.wait_for_timeout(150);g.screenshot(path=f'cover{n}.png')
        cv2.imwrite(f'cover{n}.jpg',cv2.imread(f'cover{n}.png'),[cv2.IMWRITE_JPEG_QUALITY,95])
print('ok')
