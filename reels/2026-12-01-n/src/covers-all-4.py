import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

F = '/home/claude/nori-brand/fonts/IBMPlexSansArabic-'
RUQ = '/home/claude/fontdl/fontsource-aref-ruqaa-5.3.0/package/files/aref-ruqaa-arabic-700-normal.woff'
NUN = '/home/claude/nori-brand/characters/nun/nun-glass-still.png'
OUT = '/home/claude/covers/'
W, H = 1080, 1920
BG = (12, 12, 14); GOLD = (230, 184, 76); RED = (226, 64, 64); GREEN = (80, 200, 120)
CREAM = (240, 232, 214); INK = (38, 28, 22); GREY = (150, 146, 140)
AR = dict(direction='rtl', language='ar')


def font(w, s): return ImageFont.truetype(F + w + '.ttf', s)
def ruq(s): return ImageFont.truetype(RUQ, s)


def background(seed, glow_y=330):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    base = np.full((H, W, 3), BG, np.float32)
    g = np.exp(-(((xx - 540) / 460) ** 2 + ((yy - glow_y) / 460) ** 2))
    base += g[..., None] * np.array([22, 15, 6])
    # light texture: soft low-frequency mottling + fine noise
    tex = Image.fromarray((rng.random((H // 24, W // 24)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    base += (np.array(tex, np.float32)[..., None] / 255 - 0.5) * 7
    base += rng.normal(0, 4, (H, W, 1))
    dots = ((xx % 48 == 24) & (yy % 48 == 24))
    base[dots] += 9
    return Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')


def drop(img, layer, xy, blur=30, off=(12, 30), a=190):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, a), (xy[0] + off[0], xy[1] + off[1]), layer.split()[3])
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    img.alpha_composite(layer, xy)


def nun(img, cx, cy, size):
    """approved glass «ن» still, whole glyph, alpha from its own light"""
    n = Image.open(NUN).convert('RGB').crop((30, 105, 470, 445))
    n = n.resize((size, int(size * n.height / n.width)), Image.LANCZOS)
    lum = np.array(n.convert('L'), np.float32)
    al = np.clip((lum - 14) * 4.0, 0, 255).astype(np.uint8)
    l = n.convert('RGBA'); l.putalpha(Image.fromarray(al))
    img.alpha_composite(l, (int(cx - size / 2), int(cy - n.height / 2)))


def mark(d, x, y, ok, s=26, w=7):
    if ok:
        d.line((x - s, y, x - s * .3, y + s * .7, x + s, y - s * .7), fill=GREEN, width=w, joint='curve')
    else:
        d.line((x - s * .8, y - s * .8, x + s * .8, y + s * .8), fill=RED, width=w)
        d.line((x - s * .8, y + s * .8, x + s * .8, y - s * .8), fill=RED, width=w)


def spaced(d, cx, y, parts, f, gap=14):
    seq = []
    for i, (t, c) in enumerate(parts):
        if i: seq.append(('→', (120, 116, 110), 60))
        seq.append((t, c, 0))
    def wlen(t): return sum(d.textlength(ch, font=f) for ch in t) + gap * (len(t) - 1)
    total = sum(wlen(t) for t, _, _ in seq) + 60 * (len(seq) - 1)
    x = cx - total / 2
    for t, c, _ in seq:
        for ch in t:
            d.text((x, y), ch, font=f, fill=c, anchor='lm'); x += d.textlength(ch, font=f) + gap
        x += 60 - gap


def title(img, label, parts, sub, size=150):
    d = ImageDraw.Draw(img)
    spaced(d, 540, 332, label, ImageFont.truetype('/home/claude/nori-brand/fonts/Inter-SemiBold.otf', 26))
    fb = font('Bold', size); sp = size * .2
    ws = [d.textlength(t, font=fb, **AR) for t, _ in parts]
    while sum(ws) + sp * (len(parts) - 1) > 900:
        size -= 6; fb = font('Bold', size); sp = size * .2; ws = [d.textlength(t, font=fb, **AR) for t, _ in parts]
    x = 540 + (sum(ws) + sp * (len(parts) - 1)) / 2
    for (t, c), w in zip(parts, ws):
        d.text((x, 432), t, font=fb, fill=c, anchor='rm', **AR); x -= w + sp
    d.text((540, 552), sub, font=font('Regular', 50), fill=(150, 146, 140), anchor='mm', **AR)


def place(img, v, top=640, bottom=1250):
    """fit the visual layer into the middle band, centred"""
    bb = v.getbbox(); c = v.crop(bb)
    k = min(1.3, (bottom - top) / c.height, 940 / c.width)
    if k != 1: c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS)
    img.alpha_composite(c, ((W - c.width) // 2, top + (bottom - top - c.height) // 2))


def rr_layer(w, h, r, fill, outline=None, ow=0):
    l = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=fill, outline=outline, width=ow)
    return l


# ---------------------------------------------------------------- 1. WAZN
def wazn():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); seed = 21
    d = ImageDraw.Draw(img)
    def player(cx, cy, nudge, ok):
        R = 175
        card = rr_layer(420, 520, 46, (22, 22, 26, 255), (60, 58, 56, 255), 2)
        drop(img, card, (cx - 210, cy - 260))
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=CREAM, width=9)
        # triangle: box-centred vs optically centred
        tw, th = 150, 172
        bx = cx - tw / 2 + nudge
        d.polygon([(bx, cy - th / 2), (bx, cy + th / 2), (bx + tw, cy)], fill=CREAM)
        if not ok:  # guides show the "maths" centre
            d.line((cx, cy - R - 40, cx, cy + R + 40), fill=RED + (200,), width=3)
            d.line((cx - R - 40, cy, cx + R + 40, cy), fill=RED + (120,), width=2)
            f = font('Medium', 30)
            d.text((cx - 95, cy + R + 62), '60', font=f, fill=GREY, anchor='mm')
            d.text((cx + 95, cy + R + 62), '60', font=f, fill=GREY, anchor='mm')
        else:  # the weight is balanced by eye
            d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=GOLD)
            f = font('Medium', 30)
            d.text((cx - 95, cy + R + 62), '77', font=f, fill=GREY, anchor='mm')
            d.text((cx + 95, cy + R + 62), '43', font=f, fill=GREY, anchor='mm')
        mark(d, cx, cy - 330, ok)
    player(780, 760, 0, False)
    player(300, 760, 22, True)
    out = background(seed)
    place(out, img)
    nun(out, 540, 1460, 350)
    title(out, [('OPTICAL', (150, 146, 140)), ('CENTER', GOLD)], [('بالنص…', CREAM), ('مو بالنص', GOLD)], 'عينك أصدق من الأرقام')
    return out


# ---------------------------------------------------------------- 2. HUROOF
def huroof():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); seed = 33
    d = ImageDraw.Draw(img)
    f = font('Bold', 170)
    # wrong: letters pulled apart, red cuts where the joins break
    letters = ['ن', 'س', 'م', 'ة']
    x = 860; y = 560
    for i, ch in enumerate(letters):
        d.text((x, y), ch, font=f, fill=(170, 164, 156), anchor='rm', **AR)
        x -= d.textlength(ch, font=f) + 70
        if i < 3:
            cx = x + 35
            d.line((cx - 14, y - 18, cx + 14, y + 22), fill=RED, width=8)
    mark(d, 940, 560, False)
    # right: the word joined, in gold
    d.text((540, 860), 'نسمة', font=font('Bold', 230), fill=GOLD, anchor='mm', **AR)
    mark(d, 860, 860, True)
    d.line((300, 705, 780, 705), fill=(60, 58, 56), width=2)
    out = background(seed)
    place(out, img)
    nun(out, 540, 1460, 350)
    title(out, [('ARABIC', (150, 146, 140)), ('TYPE', GOLD)], [('لا تفرّق', CREAM), ('العربي', GOLD)], 'التباعد يقطع الوصلات')
    return out


# ---------------------------------------------------------------- 3. ZAWAYA
def zawaya():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); seed = 45
    d = ImageDraw.Draw(img)
    # round brand card (toy shop) and sharp brand card (law office)
    rc = rr_layer(330, 330, 110, (238, 230, 214, 255))
    sc = rr_layer(330, 330, 2, (238, 230, 214, 255))
    drop(img, rc, (130, 560)); drop(img, sc, (620, 560))
    d.text((295, 725), 'فقاعة', font=font('Bold', 64), fill=INK, anchor='mm', **AR)
    d.text((785, 725), 'ميزان', font=font('Bold', 64), fill=INK, anchor='mm', **AR)
    # radius callouts in gold
    d.arc((130 - 14, 560 - 14, 130 + 234, 560 + 234), 180, 270, fill=GOLD, width=5)
    d.arc((620 - 14, 560 - 14, 620 + 30, 560 + 30), 180, 270, fill=GOLD, width=5)
    fr = font('Medium', 30)
    d.text((170, 520), 'R 110', font=fr, fill=GOLD, anchor='mm')
    d.text((660, 520), 'R 0', font=fr, fill=GOLD, anchor='mm')
    fs = font('SemiBold', 40)
    d.text((295, 945), 'مرح وراحة', font=fs, fill=GREY, anchor='mm', **AR)
    d.text((785, 945), 'جدية وثقة', font=fs, fill=GREY, anchor='mm', **AR)
    d.text((540, 725), 'ولا', font=font('Bold', 48), fill=GOLD, anchor='mm', **AR)
    out = background(seed)
    place(out, img)
    nun(out, 540, 1460, 350)
    title(out, [('CORNER', (150, 146, 140)), ('RADIUS', GOLD)], [('دائرية', CREAM), ('ولا حادة؟', GOLD)], 'الزاوية تتكلم عن شخصية براندك')
    return out


# ---------------------------------------------------------------- 4. MENU
def menu():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); seed = 57
    S = 2
    def board(lines_fancy, ok):
        w, h = 330 * S, 470 * S
        b = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        # wood frame
        d.rounded_rectangle((0, 0, w - 1, h - 1), radius=10 * S, fill=(92, 58, 34))
        rng = np.random.default_rng(3)
        for i in range(60):
            yy = rng.integers(0, h); d.line((0, yy, w, yy + rng.integers(-6, 6)), fill=(78, 48, 28), width=S)
        d.rectangle((22 * S, 22 * S, w - 22 * S, h - 22 * S), fill=(241, 233, 216))
        cx = w // 2
        d.text((cx, 85 * S), 'هيل', font=ruq(78 * S), fill=INK, anchor='mm', **AR)
        items = [('قهوة عربية', '1.250', '١٫٢٥٠'), ('سبانش لاتيه', '1.750', '١٫٧٥٠'), ('شاي كرك', '0.500', '٠٫٥٠٠'), ('كيكة تمر', '1.500', '١٫٥٠٠')]
        if lines_fancy:
            d.text((cx, 152 * S), 'قهوتنا تتحمص كل يوم بالهيل الطازج', font=ruq(17 * S), fill=INK, anchor='mm', **AR)
        d.line((45 * S, 180 * S, w - 45 * S, 180 * S), fill=(200, 188, 166), width=S)
        y = 220 * S
        for name, price, aprice in items:
            if lines_fancy:
                d.text((w - 50 * S, y), name, font=ruq(26 * S), fill=INK, anchor='rm', **AR)
                d.text((50 * S, y), price, font=font('Medium', 21 * S), fill=INK, anchor='lm')
            else:
                d.text((w - 50 * S, y), name, font=font('Medium', 22 * S), fill=INK, anchor='rm', **AR)
                d.text((50 * S, y), price, font=font('Medium', 22 * S), fill=INK, anchor='lm')
            y += 52 * S
        if lines_fancy:  # hand-drawn red loop around the long fancy line
            pts = []
            for i in range(400):
                a = i / 360 * 2 * math.pi - .4; k = 1 + .05 * math.sin(a * 1.5)
                pts.append((cx + 140 * S * k * math.cos(a), 152 * S + 24 * S * k * math.sin(a) + i / 400 * 4 * S))
            d.line(pts, fill=RED, width=4 * S, joint='curve')
        return b.resize((330, 470), Image.LANCZOS)
    a = board(True, False).rotate(4, resample=Image.BICUBIC, expand=True)
    b = board(False, True).rotate(-3, resample=Image.BICUBIC, expand=True)
    drop(img, a, (585, 470)); drop(img, b, (150, 470))
    d = ImageDraw.Draw(img)
    mark(d, 900, 430, False); mark(d, 180, 430, True)
    out = background(seed)
    place(out, img)
    nun(out, 540, 1460, 350)
    title(out, [('MENU', (150, 146, 140)), ('TYPE', GOLD)], [('المزخرف', CREAM), ('للعنوان بس', GOLD)], 'الكلام والأسعار؟ خط واضح')
    return out


for name, fn in [('WAZN', wazn), ('HUROOF', huroof), ('ZAWAYA', zawaya), ('MENU', menu)]:
    fn().convert('RGB').save(OUT + f'{name}_cover.png')
    print(name)
