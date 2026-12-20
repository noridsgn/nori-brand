import sys,os
from playwright.sync_api import sync_playwright as S
# shot.py in.html out.png w h [transparent]
i,o,w,h=sys.argv[1:5]
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=b.new_page(viewport=dict(width=int(w),height=int(h)));q.goto('file://'+os.path.abspath(i));q.evaluate('document.fonts.ready');q.wait_for_timeout(300);q.screenshot(path=o,omit_background=len(sys.argv)>5);b.close()
