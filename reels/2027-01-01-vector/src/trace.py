from playwright.sync_api import sync_playwright
import http.server,threading,functools,os
S='/home/claude/nori-site'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
h=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(Q,directory=S));threading.Thread(target=h.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':430,'height':932},device_scale_factor=2.4,accept_downloads=True)
    g.goto('http://127.0.0.1:8123/tools/vector/');g.wait_for_timeout(2500);g.screenshot(path='ui0.png')
    import time;t=time.time()
    g.set_input_files('#file','photo.jpg');g.wait_for_timeout(600);g.screenshot(path='ui1.png');g.wait_for_timeout(5000);g.screenshot(path='ui2.png')
    with g.expect_download() as d:g.click('#svg')
    d.value.save_as('logo.svg');g.wait_for_timeout(800);g.screenshot(path='ui3.png');b.close()
