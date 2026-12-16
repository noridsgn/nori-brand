s=open('/home/claude/nori-brand/reels/2026-12-15-a/src/index.html').read()
head=s[:s.index("// «Layer 37» (Tue 15 Dec 2026)")]
head=head.replace("html,body{margin:0","""@font-face{font-family:Amiri;font-weight:700;src:url(fonts/amiri-arabic-700-normal.woff2)}
@font-face{font-family:Amiri;font-weight:400;src:url(fonts/amiri-arabic-400-normal.woff2)}
@font-face{font-family:Brand;font-weight:700;src:url(fonts/reem-kufi-arabic-700-normal.woff2)}
@font-face{font-family:Brand;font-weight:500;src:url(fonts/reem-kufi-arabic-500-normal.woff2)}
html,body{margin:0""",1)
head=head.replace("document.fonts.load('400 26px Plex','م A')]","document.fonts.load('400 26px Plex','م A'),document.fonts.load('700 90px Amiri','شموع'),document.fonts.load('400 90px Amiri','شموع'),document.fonts.load('700 90px Brand','شمعة'),document.fonts.load('500 90px Brand','شمعة')]")
g=lambda a,b:s[s.index(a):s.index(b)]
scene=open('scene.js').read()
for k,(a,b) in {'CURSOR':("function mkCursor()","const cB=mkCursor()"),
 'BADGE':("const badge=new THREE.Group()","// ---------- F: the real guide pages"),
 'PAGES':("const F=new THREE.Group()","// ---------- transitions: rise"),
 'ROOTFN':("ROOTS.forEach(Q=>","const clickRing="),
 'CLICK':("const clickRing=","function setScene(t)"),
 'GRAIN':("function grain(t)","function isFast"),
}.items():
    scene=scene.replace('/*%s*/'%k,g(a,b).replace("E_.add(badge);","").replace("[1,3,5,6,7]","[1,2,3,4,5]"))
open('index.html','w').write(head+scene)
