import os,sys,json,asyncio
F='/tmp/claude-0/-home-claude/51dad08a-3d21-51db-a76a-bc981cc6f67d/scratchpad/f/node_modules/@fontsource/'
FONTS={'rakkas':F+'rakkas/files/rakkas-arabic-400-normal.woff2','reem':F+'reem-kufi/files/reem-kufi-arabic-700-normal.woff2','lalezar':F+'lalezar/files/lalezar-arabic-400-normal.woff2'}
G='#E6B84C';K='#0C0C0E';C='#F3EBDD'
def ph(n,tone):  # photo stand-in until NORI's Gemini photo arrives
    return f'''<div class="ph" style="background:radial-gradient(120% 80% at 50% 35%,{tone} 0%,#141416 70%)"><div class="box" style="top:{66 if n==1 else 44}%">مكان صورة جمناي {n}</div></div>'''
def sw(cols):
    return '<div class="sw">'+''.join(f'<div><i style="background:{c}"></i><b dir="ltr">{c}</b></div>' for c in cols)+'</div>'
CSS=lambda disp:f'''@font-face{{font-family:D;src:url(file://{FONTS[disp]})}}
.n{{font-family:'Inter Display',Inter;font-weight:700;font-size:.82em}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1440px;background:{K};font-family:'IBM Plex Sans Arabic';color:{C};direction:rtl;overflow:hidden;position:relative}}
.ph{{position:absolute;inset:0}}.ph .box{{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);border:3px dashed rgba(243,235,221,.35);border-radius:24px;padding:22px 40px;font-size:34px;color:rgba(243,235,221,.55)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,12,14,.75) 0%,rgba(12,12,14,0) 32%,rgba(12,12,14,0) 52%,rgba(12,12,14,.92) 100%)}}
.top{{position:absolute;top:44px;left:80px;right:80px;display:flex;justify-content:space-between;font:600 24px Inter,'IBM Plex Sans Arabic';direction:ltr;color:{C}}}
.q{{position:absolute;top:130px;left:80px;right:80px;text-align:center;font-weight:500;font-size:56px}}
.h{{position:absolute;top:205px;left:60px;right:60px;text-align:center;font-family:D;font-size:220px;line-height:1.05}}
.h.s{{font-size:150px;top:120px}}
.bot{{position:absolute;right:80px;left:80px;bottom:90px}}
.lab{{font-size:34px;font-weight:600;color:{G};margin-bottom:10px}}.lab.w{{color:{C}}}
.m{{font-size:44px;font-weight:600;line-height:1.45}}.sub{{font-size:36px;color:#B9B2A6;line-height:1.5;margin-top:8px}}
.sw{{display:flex;gap:16px;margin-bottom:34px;direction:ltr}}.sw div{{flex:1}}.sw i{{display:block;height:120px;border-radius:18px;border:2px solid rgba(243,235,221,.18)}}.sw b{{display:block;font:600 24px Inter;margin-top:10px;text-align:center;color:#D9D2C4}}
.pill{{display:inline-block;background:{C};color:{K};font-weight:700;font-size:38px;border-radius:999px;padding:22px 44px;margin-top:30px}}
.steps{{list-style:none}}.steps li{{font-size:36px;line-height:1.5;margin:6px 0;display:flex;gap:18px}}.steps li span{{font:700 34px Inter;color:#8E887D;min-width:34px}}
.note{{position:absolute;left:80px;bottom:44px;font-size:22px;color:#8E887D}}'''
def top(n,gold=False):return f'<div class="top"><span>@nori.dsgn</span><span>{n}/5</span><span>نوري | NORI</span></div>'
def page(disp,body):return f'<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{CSS(disp)}</style></head><body>{body}</body></html>'
POSTS=json.load(open('posts.json'))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1440})
        for post in POSTS:
            out=post['out'];os.makedirs(out,exist_ok=True)
            for i,s in enumerate(post['slides'],1):
                body=ph(i,s['tone'])+'<div class="shade"></div>'+top(i)+s['html']
                h=page(post['font'],body);fn=f'{out}/{i}.html';open(fn,'w').write(h)
                await pg.goto('file://'+os.path.abspath(fn));await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(150)
                await pg.screenshot(path=f'{out}/{i}.png')
        await b.close()
asyncio.run(main())
from PIL import Image
for post in POSTS:
    for i in range(1,len(post['slides'])+1):
        Image.open(f"{post['out']}/{i}.png").convert('RGB').save(f"{post['out']}/{i}.jpg",quality=95)
