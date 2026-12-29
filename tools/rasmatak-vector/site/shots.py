from playwright.sync_api import sync_playwright
import base64
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-3d-apis']);g=b.new_page(viewport={'width':1280,'height':900});g.goto('file:///home/claude/work/vec/index.html');g.wait_for_function("window.__v&&__v.res");g.wait_for_timeout(500)
    open('before.jpg','wb').write(base64.b64decode(g.evaluate("document.getElementById('before').toDataURL('image/jpeg',.84).split(',')[1]")))
    open('after.svg','w').write(g.evaluate("__v.svgText()"));print(g.evaluate("[__v.res.w,__v.res.h]"))
    import os;print(os.path.getsize('before.jpg'),os.path.getsize('after.svg'))
    B='data:image/jpeg;base64,'+base64.b64encode(open('before.jpg','rb').read()).decode();A=open('after.svg').read()
    o=b.new_page(viewport={'width':1200,'height':630});o.set_content(f'''<body style="margin:0;background:radial-gradient(700px 420px at 92% 0,#4a3a17,transparent),radial-gradient(600px 420px at 0 100%,#2c220f,transparent),#0C0C0E;color:#F4EFE4;font-family:'IBM Plex Sans Arabic';direction:rtl;width:1200px;height:630px;display:flex;align-items:center;gap:56px;padding:0 64px;box-sizing:border-box">
    <div style="flex:1"><div style="font-weight:600;font-size:74px;line-height:1.25">رسمتك<br>فيكتور</div><div style="font-size:30px;color:#C2B69F;line-height:1.5;margin-top:18px">صوّرها، ونزّلها SVG.<br>ببلاش وبدون تسجيل.</div><div style="font-weight:600;font-size:26px;color:#E6B84C;margin-top:34px;direction:ltr;text-align:right">noridsgn.com/tools</div></div>
    <div style="position:relative;width:640px;height:478px;border-radius:34px;overflow:hidden;background:#fff;flex:none"><div style="position:absolute;inset:0">{A.replace("<svg ","<svg style='width:640px;height:478px' ")}</div><img src="{B}" style="position:absolute;inset:0;width:640px;height:478px;clip-path:inset(0 50% 0 0)"><div style="position:absolute;left:319px;top:0;bottom:0;width:2px;background:#141416"></div></div></body>''');o.wait_for_timeout(600);o.screenshot(path='og.png')
