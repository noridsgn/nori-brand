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


def background(seed, glow_y=720):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    base = np.full((H, W, 3), BG, np.float32)
    g = np.exp(-(((xx - 540) / 460) ** 2 + ((yy - glow_y) / 460) ** 2))
    base += g[..., None] * np.array([22, 15, 6])
    # light texture: soft low-frequency mottling + fine noise
    tex = Image.fromarray((rng.random((H // 24, W // 24)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    base += (np.array(tex, np.float32)[..., None] / 255 - 0.5) * 7
    base += rng.normal(0, 5, (H, W, 1))
    return Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')


def drop(img, layer, xy, blur=30, off=(12, 30), a=190):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, a), (xy[0] + off[0], xy[1] + off[1]), layer.split()[3])
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    img.alpha_composite(layer, xy)


def nun(img, cx, cy, size):
    """paste the approved glass «ن» still, thumb-sized, blended with lighten"""
    n = Image.open(NUN).convert('RGB').crop((40, 40, 460, 340))
    n = n.resize((size, int(size * n.height / n.width)), Image.LANCZOS)
    lum = n.convert('L').point(lambda v: max(0, v - 18) * 3)
    m = Image.new('L', n.size, 0); md = ImageDraw.Draw(m)
    md.ellipse((size * .02, n.height * .02, size * .98, n.height * .98), fill=255)
    m = ImageChops.multiply(m.filter(ImageFilter.GaussianBlur(size * .06)), lum)
    l = n.convert('RGBA'); l.putalpha(m)
    img.alpha_composite(l, (int(cx - size / 2), int(cy - n.height / 2)))


def mark(d, x, y, ok, s=26, w=7):
    if ok:
        d.line((x - s, y, x - s * .3, y + s * .7, x + s, y - s * .7), fill=GREEN, width=w, joint='curve')
    else:
        d.line((x - s * .8, y - s * .8, x + s * .8, y + s * .8), fill=RED, width=w)
        d.line((x - s * .8, y + s * .8, x + s * .8, y - s * .8), fill=RED, width=w)


def title(img, y0, parts, sub, pill, size=140):
    d = ImageDraw.Draw(img)
    fb = font('Bold', size); sp = size * .22
    ws = [d.textlength(t, font=fb, **AR) for t, _ in parts]
    x = 540 + (sum(ws) + sp * (len(parts) - 1)) / 2
    for (t, c), w in zip(parts, ws):
        d.text((x, y0), t, font=fb, fill=c, anchor='rm', **AR); x -= w + sp
    d.text((540, y0 + size * .9), sub, font=font('SemiBold', 56), fill=CREAM, anchor='mm', **AR)
    if pill:
        pf = font('Bold', 38); tw = d.textlength(pill, font=pf, **AR); py = y0 + size * .9 + 95
        d.rounded_rectangle((540 - tw / 2 - 34, py - 34, 540 + tw / 2 + 34, py + 34), radius=34, outline=GOLD, width=3)
        d.text((540, py), pill, font=pf, fill=GOLD, anchor='mm', **AR)


def rr_layer(w, h, r, fill, outline=None, ow=0):
    l = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=fill, outline=outline, width=ow)
    return l


# ---------------------------------------------------------------- 1. WAZN
def wazn():
    img = background(21)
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
    nun(img, 540, 1105, 240)
    title(img, 1290, [('بالنص…', CREAM), ('مو بالنص', GOLD)], 'البرنامج يحسب بالأرقام، والعين بالوزن', 'عينك أصدق من الأرقام', 125)
    return img


# ---------------------------------------------------------------- 2. HUROOF
def huroof():
    img = background(33)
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
    nun(img, 540, 1105, 240)
    title(img, 1290, [('لا', GOLD), ('تفرّق', GOLD), ('حروف العربي', CREAM)], 'التباعد يقطع الوصلات', 'وشلون تخلي العربي يتنفس؟', 112)
    return img


# ---------------------------------------------------------------- 3. ZAWAYA
def zawaya():
    img = background(45)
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
    nun(img, 540, 1105, 240)
    title(img, 1290, [('دائرية', CREAM), ('ولا حادة؟', GOLD)], 'الزاوية تتكلم عن شخصية براندك', 'اختار وحدة وطبّقها', 140)
    return img


# ---------------------------------------------------------------- 4. MENU
def menu():
    img = background(57)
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
    nun(img, 540, 1105, 240)
    title(img, 1290, [('المزخرف', GOLD), ('للعنوان بس', CREAM)], 'الكلام والأسعار؟ خط واضح', '3 قواعد للمنيو', 112)
    return img


for name, fn in [('WAZN', wazn), ('HUROOF', huroof), ('ZAWAYA', zawaya), ('MENU', menu)]:
    fn().convert('RGB').save(OUT + f'{name}_cover.png')
    print(name)
