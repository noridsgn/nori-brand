import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/home/claude/nori-brand/fonts/IBMPlexSansArabic-'
W, H = 1080, 1920
BG = (12, 12, 14); GOLD = (230, 184, 76); RED = (226, 64, 64); CREAM = (240, 232, 214); INK = (38, 28, 22)
def font(w, s): return ImageFont.truetype(F + w + '.ttf', s)
AR = dict(direction='rtl', language='ar')

# --- poster rebuilt at 2x: photo from his frame, text redrawn crisp
fr = Image.open('/home/claude/sufra/f03.png').convert('RGB').crop((176, 424, 544, 1086))  # 368x662
S = 2
P = fr.resize((368*S, 662*S), Image.LANCZOS)
pa = np.array(P).astype(np.float32)
# repaint text band (0..235) with the paper colour sampled near the edges, row by row
band = 235*S
for y in range(band):
    l = pa[y, 6:30].mean(0); r = pa[y, -30:-6].mean(0)
    t = np.linspace(0, 1, pa.shape[1])[:, None]
    pa[y] = l*(1-t) + r*t
# soften the seam
P = Image.fromarray(pa.clip(0, 255).astype(np.uint8))
pd = ImageDraw.Draw(P)
cx = P.width//2
pd.text((cx, 30*S), 'سفرة', font=font('Bold', 21*S), fill=INK, anchor='mm', **AR)
pd.text((cx, 108*S), 'خصومات على كل', font=font('Bold', 34*S), fill=INK, anchor='mm', **AR)
pd.text((cx, 170*S), 'المنيو', font=font('Bold', 34*S), fill=INK, anchor='mm', **AR)
# hand-drawn red ellipse around the lonely word
ov = Image.new('RGBA', P.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
ex, ey, rx, ry = cx, 172*S, 74*S, 34*S
pts = []
for i in range(0, 400):
    a = i/360*2*math.pi - 0.4
    k = 1 + 0.06*math.sin(a*1.5)
    pts.append((ex + rx*k*math.cos(a), ey + ry*k*math.sin(a) + (i/400)*5*S))
od.line(pts, fill=RED + (255,), width=5*S, joint='curve')
P.paste(ov, (0, 0), ov)

pw = 470; ph = int(P.height*pw/P.width)
P = P.resize((pw, ph), Image.LANCZOS).convert('RGBA')
P = P.rotate(-3, resample=Image.BICUBIC, expand=True)

# --- background: black + light noise, faint warm light behind the poster
rng = np.random.default_rng(11)
yy, xx = np.mgrid[0:H, 0:W]
base = np.full((H, W, 3), BG, np.float32)
glow = np.exp(-(((xx-540)/430)**2 + ((yy-700)/430)**2))
base += glow[..., None]*np.array([22, 15, 6])
base += rng.normal(0, 6, (H, W, 1))
img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')

px, py = (W-P.width)//2, 290
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
shadow.paste((0, 0, 0, 200), (px+14, py+36), P.split()[3])
img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(34)))
img.paste(P, (px, py), P)
d = ImageDraw.Draw(img)

# red x tag beside the poster, pointing at the lonely word
tx, ty = px + P.width + 6, py + 175
#d.line((tx-16, ty-16, tx+16, ty+16), fill=RED, width=7); d.line((tx-16, ty+16, tx+16, ty-16), fill=RED, width=7)

# --- type (inside the 3:4 safe area 240..1680)
y0 = 1255
fb = font('Bold', 150)
parts = [('كلمة', CREAM), ('وحدة', GOLD)]
sp = 36
ws = [d.textlength(t, font=fb, **AR) for t, _ in parts]
x = 540 + (sum(ws)+sp)/2
for (t, c), w in zip(parts, ws):
    d.text((x, y0), t, font=fb, fill=c, anchor='rm', **AR); x -= w + sp
d.text((540, y0+130), 'خرّبت شكل الإعلان كله', font=font('SemiBold', 58), fill=CREAM, anchor='mm', **AR)
pf = font('Bold', 38); pt = '3 حلول بسيطة'
tw = d.textlength(pt, font=pf, **AR)
d.rounded_rectangle((540-tw/2-34, y0+215, 540+tw/2+34, y0+283), radius=34, outline=GOLD, width=3)
d.text((540, y0+248), pt, font=pf, fill=GOLD, anchor='mm', **AR)
img.convert('RGB').save('/home/claude/sufra/cover-r2.png')
