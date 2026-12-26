# sticker art for «مُرّ» (fictional coffee cart): cup + steam + word, three separate pieces, transparent PNG 1200x1200
from playwright.sync_api import sync_playwright
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200">
<g stroke-linecap="round" fill="none" stroke="#2B1A12" stroke-width="34">
<path d="M500 330 C460 290 540 250 500 200 C470 165 520 130 505 100"/>
<path d="M610 330 C570 290 650 250 610 200 C580 165 630 130 615 100"/>
</g>
<path d="M330 400 H800 V560 C800 700 700 780 565 780 C430 780 330 700 330 560 Z" fill="#2B1A12"/>
<path d="M770 450 C930 450 930 640 770 648" fill="none" stroke="#2B1A12" stroke-width="44"/>
<path d="M352 470 H778 V540 H352 Z" fill="#E2572B"/>
<ellipse cx="565" cy="830" rx="300" ry="26" fill="#2B1A12"/>
<text x="565" y="1075" text-anchor="middle" font-family="Plex" font-weight="700" font-size="230" fill="#2B1A12">مُرّ</text>
</svg>'''
html='<html><head><style>@font-face{font-family:Plex;font-weight:700;src:url(file:///root/.fonts/IBMPlexSansArabic-Bold.ttf)}body{margin:0;background:transparent}</style></head><body>'+svg+'</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1200,'height':1200});g.set_content(html);g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path='art.png',omit_background=True);b.close()
