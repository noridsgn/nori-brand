from playwright.sync_api import sync_playwright
P="M10 60 C10 20 60 8 96 26 C150 52 190 60 236 40 C214 86 150 118 92 112 C44 108 10 92 10 60Z"
def chili(w,c='#B3120C'):return f'<svg width="{w}" viewBox="-34 -34 280 160"><path d="{P}" fill="{c}"/><path d="M-4 58 C-6 34 14 16 36 18 C26 32 24 48 28 70 C16 72 4 68 -4 58Z" fill="#2F5A2A"/><path d="M2 40 C-10 28 -18 10 -30 0" stroke="#2F5A2A" stroke-width="11" fill="none" stroke-linecap="round"/></svg>'
FF="font-family:'IBM Plex Sans Arabic'"
L=f'''<body style="margin:0;width:1600px;height:800px;background:#F1E6D0;{FF};direction:rtl;color:#8E0D09;text-align:center;position:relative"><div style="position:absolute;left:400px;width:800px;top:0;height:800px"><div style="font-weight:700;font-size:290px;line-height:1.45;margin-top:40px">لسعة</div><div style="font-weight:600;font-size:78px;color:#2A1712;margin-top:-20px">صلصة فلفل حار</div><div style="margin-top:18px">{chili(270)}</div></div><div style="position:absolute;left:0;right:0;top:0;height:26px;background:#8E0D09"></div><div style="position:absolute;left:0;right:0;bottom:0;height:26px;background:#8E0D09"></div></body>'''
B=f'''<body style="margin:0;width:1500px;height:900px;background:#F1E6D0;{FF};direction:rtl;color:#8E0D09;text-align:center;position:relative"><div style="position:absolute;inset:44px;border:12px solid #8E0D09;border-radius:18px"></div><div style="font-weight:700;font-size:400px;line-height:1.3;padding-top:60px">لسعة</div><div style="font-weight:600;font-size:120px;color:#2A1712;margin-top:-20px">فلفل حار</div></body>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,h,w,H in(('label',L,1600,800),('boxtop',B,1500,900)):
        g=b.new_page(viewport=dict(width=w,height=H));g.set_content(h);g.wait_for_timeout(400);g.screenshot(path=n+'.png')
