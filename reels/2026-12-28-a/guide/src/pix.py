from playwright.sync_api import sync_playwright as S
from PIL import Image
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=b.new_page(viewport=dict(width=1200,height=600));q.set_content('<style>*{margin:0}</style>'+open('mug.svg').read());q.screenshot(path='mug.png')
i=Image.open('mug.png').convert('RGB');i.save('mug.jpg',quality=92)
i.resize((60,30),Image.LANCZOS).resize((1200,600),Image.NEAREST).save('mugpx.png')
