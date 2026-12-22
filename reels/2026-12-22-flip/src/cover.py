import cv2,numpy as np,os
from playwright.sync_api import sync_playwright as S
W,H=1080,1920;LX,LY,R=540,1062,292
FF='<meta charset=utf-8><style>@font-face{font-family:Plex;font-weight:700;src:url(IBMPlexSansArabic-Bold.ttf)}@font-face{font-family:Plex;font-weight:400;src:url(IBMPlexSansArabic-Regular.ttf)}*{margin:0}'
art=cv2.imread('art.png');cv2.imwrite('artp.png',cv2.copyMakeBorder(art,0,0,0,700,cv2.BORDER_REFLECT_101));ah,aw=art.shape[:2]
with S() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=900,height=900))
    # what the lens sees: the poster with its lettering, mirrored
    open('_in.html','w').write(FF+'body{width:900px;height:900px;direction:rtl;text-align:center;color:#fff;font:700 150px/1.3 Plex;padding-top:176px;box-sizing:border-box}</style>خطوة')
    g.goto('file://'+os.path.abspath('_in.html'));g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path='_in.png',omit_background=True)
    q=960/aw;st=art[:,1712:];pad=np.concatenate([art,np.pad(st,((0,0),(0,700),(0,0)),mode='symmetric')[:,st.shape[1]:]],1)
    base=cv2.warpAffine(cv2.GaussianBlur(pad,(0,0),.6),np.float32([[q,0,-222],[0,q,-62]]),(900,900),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
    tx=cv2.imread('_in.png',-1).astype(np.float32)/255;ins=np.ascontiguousarray((base*(1-tx[...,3:])+tx[...,:3]*tx[...,3:])[:,::-1])
    s=H/ah;bg=cv2.resize(art,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);x0=min(bg.shape[1]-W,int(bg.shape[1]*.70-540));bg=bg[:,x0:x0+W].astype(np.float32)/255
    y=np.arange(H,dtype=np.float32);dk=np.array([14,12,12],np.float32)/255
    k=np.maximum(np.clip((900-y)/480,0,1)**.8*.93,np.clip((y-1290)/260,0,1)*.93)[:,None,None];bg=bg*.62*(1-k)+dk*k
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);dx,dy=xx-LX,yy-LY;r=np.sqrt(dx*dx+dy*dy)/R
    # soft shadow and warm light under the lens
    sh=np.exp(-(((xx-LX)/(R*.95))**2+((yy-LY-R*.55)/(R*.75))**2)**1.6)[...,None];bg*=1-.6*sh
    ca=np.exp(-((xx-LX)/230)**2-((yy-LY-R-24)/16)**2)[...,None];bg+=ca*np.array([.30,.72,.90],np.float32)*.55
    # refraction: flat centre, strong bend at the rim, slightly different per colour
    out=np.zeros_like(bg);rr=np.clip(r,0,1)
    for c,e in enumerate([.045,0,-.045]):   # B,G,R
        f=1+.16*rr**3-(rr**34)*(1.0+e*1.5)*.9
        mx=450+dx*f*(1+e*.015)*1.36;my=450+dy*f*(1+e*.015)*1.36
        out[...,c]=cv2.remap(ins[...,c],mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    out*=(1-.5*np.clip((rr-.80)/.2,0,1)**1.6)[...,None]
    a=np.arctan2(dy,dx)
    rim=np.exp(-((r-.984)/.011)**2);top=np.clip(np.cos(a+2.2),0,1)**1.5;bot=np.clip(np.cos(a-1.15),0,1)**2
    out+=(rim*(.16+.95*top))[...,None]*np.array([.93,.97,1.],np.float32)+(rim*bot*.95)[...,None]*np.array([.33,.74,.93],np.float32)
    sp=np.exp(-((r-.90)/.022)**2)*np.exp(-((a+2.25)/.27)**2);sp=cv2.GaussianBlur(sp.astype(np.float32),(0,0),2.2);out+=sp[...,None]*.75
    m=np.clip((1-r)*R+.5,0,1)[...,None];im=bg*(1-m)+out*m
    # ن, looking up at the lens
    q=cv2.imread('nun.png').astype(np.float32)/255;n=min(q.shape[:2]);q=q[(q.shape[0]-n)//2:(q.shape[0]-n)//2+n,(q.shape[1]-n)//2:(q.shape[1]-n)//2+n];N=290;q=cv2.resize(q,(N,N),interpolation=cv2.INTER_AREA);q=cv2.warpAffine(q,cv2.getRotationMatrix2D((N/2,N/2),-9,1),(N,N),borderMode=cv2.BORDER_REPLICATE)
    q=np.clip(q-.075,0,1)*1.08;v,u=np.mgrid[0:N,0:N];w=np.clip((1-np.hypot(u-N/2,v-N/2)/(N/2))*5,0,1)[...,None].astype(np.float32)
    x1,y1=540-N//2,1398;reg=im[y1:y1+N,x1:x1+N];im[y1:y1+N,x1:x1+N]=reg+(1-reg)*q*w
    rng=np.random.default_rng(3);im+=rng.normal(0,.007,(H,W,1)).astype(np.float32)
    cv2.imwrite('_bg.png',(np.clip(im,0,1)*255).astype(np.uint8))
    g.set_viewport_size(dict(width=W,height=H))
    open('_c.html','w').write(FF+'''body{width:1080px;height:1920px;position:relative;direction:rtl;overflow:hidden}img{position:absolute;inset:0}.t{position:absolute;right:96px;left:96px;top:284px;color:#F4F1EA}.lb{font:700 34px Plex;color:#E6B84C}.rl{width:70px;height:4px;background:#E6B84C;margin:14px 0 20px}h1{font:700 104px/1.25 Plex}h1 b{color:#E6B84C}p{font:400 38px Plex;color:#B5B1A8;margin-top:12px}</style><img src=_bg.png><div class=t><div class=lb>نوري | NORI</div><div class=rl></div><h1>قبل لا تسلّم<br><b>اقلبه</b></h1><p>ويطلع لك الغلط</p></div>''')
    g.goto('file://'+os.path.abspath('_c.html'));g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path='flip-cover.png');b.close()
c=cv2.imread('flip-cover.png');cv2.imwrite('reel-flip-cover.jpg',c,[cv2.IMWRITE_JPEG_QUALITY,95]);cv2.imwrite('grid.png',cv2.resize(c[240:1680],(300,400),interpolation=cv2.INTER_AREA))
