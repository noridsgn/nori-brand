import sys,subprocess
from playwright.sync_api import sync_playwright
k,n=int(sys.argv[1]),int(sys.argv[2]);F=1218
a,b_=F*k//n,F*(k+1)//n
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','8','-preset','veryfast','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'part{k}.mp4'],stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file:///home/claude/work/toolreel/film/film.html');g.wait_for_timeout(800)
    for i in range(a,b_):
        g.evaluate(f'play({i/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=97))
ff.stdin.close();ff.wait()
