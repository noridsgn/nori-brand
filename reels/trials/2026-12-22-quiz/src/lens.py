# Liquid-glass lens for the «العدسة» cover: real refraction by remapping the backdrop
# (magnifies the centre, bends hard at the rim, slight RGB split), rim light, specular, shadow, gold reflection.
# python3 lens.py cover_bg.png lens.png
import sys, cv2, numpy as np
src = cv2.imread(sys.argv[1]); H, W = src.shape[:2]; gsrc = cv2.imread(sys.argv[3]) if len(sys.argv) > 3 else src; DIM = float(sys.argv[4]) if len(sys.argv) > 4 else 1; src = (src * DIM).astype(np.uint8)
cx, cy, R = 540, 1020, 300
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dx, dy = xx - cx, yy - cy; r = np.sqrt(dx * dx + dy * dy) / R
inside = r < 1
out = src.copy()
# drop shadow + gold bounce under the lens (drawn before the glass)
sh = np.zeros((H, W), np.float32); cv2.ellipse(sh, (cx, cy + R + 30), (int(R * .9), 46), 0, 0, 360, 1, -1)
sh = cv2.GaussianBlur(sh, (0, 0), 28); out = (out * (1 - .55 * sh[..., None])).astype(np.uint8)
gl = np.zeros((H, W), np.float32); cv2.ellipse(gl, (cx, cy + R + 18), (int(R * .55), 14), 0, 0, 360, 1, -1)
gl = cv2.GaussianBlur(gl, (0, 0), 12); gold = np.array([76, 184, 230], np.float32)
out = np.clip(out + gl[..., None] * gold * .55, 0, 255).astype(np.uint8)
# fade top and bottom to #0C0C0E for text and the «ن»
fy = np.ones(H, np.float32)
fy[:900] = np.clip((np.arange(900) - 700) / 200, 0, 1) ** 1.4 * .92 + .08
fy[1380:] = np.clip((H - np.arange(1380, H) - 300) / 240, 0, 1) ** 1.6 * .9 + .1
bgc = np.array([14, 12, 12], np.float32)
out = (out * fy[:, None, None] + bgc * (1 - fy[:, None, None])).astype(np.uint8)
def warp(k):
    rr = np.clip(r, 0, .9999)
    z = np.sqrt(1 - rr * rr)                       # sphere height
    mag = 1 / float(sys.argv[5] if len(sys.argv) > 5 else 1.2)                                 # centre magnification
    s = mag * (0.55 + 0.45 * z) ** (1.0 + k)      # edges pull in harder = bending at the rim
    mx = (cx + dx * s).astype(np.float32); my = (cy + dy * s).astype(np.float32)
    return cv2.remap(gsrc, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
b, g, rch = warp(-.01)[..., 0], warp(0)[..., 1], warp(.01)[..., 2]
glass = np.dstack([b, g, rch]).astype(np.float32)
# inner tone: slight cool lift + darker rim
rim = np.clip((r - .82) / .18, 0, 1)
glass = glass * (1 - .35 * rim[..., None] ** 2) + 10
# rim light: bright arc top-left, soft arc bottom-right
ang = np.arctan2(dy, dx)
edge = np.exp(-((r - .975) / .02) ** 2)
lit = edge * (0.35 + 0.65 * np.clip(np.cos(ang + 2.3), 0, 1)) + edge * .25 * np.clip(np.cos(ang - .8), 0, 1)
glass = glass + lit[..., None] * 235
# specular highlight (soft ellipse, top-left)
sp = np.zeros((H, W), np.float32); cv2.ellipse(sp, (cx - 120, cy - 165), (110, 48), -32, 0, 360, 1, -1)
sp = cv2.GaussianBlur(sp, (0, 0), 22); glass = glass + sp[..., None] * 120
a = np.clip((1 - r) * R / 1.5, 0, 1)[..., None]   # anti-aliased edge
out = (out * (1 - a) + np.clip(glass, 0, 255) * a).astype(np.uint8)
cv2.imwrite(sys.argv[2], out)
print('lens ok')
