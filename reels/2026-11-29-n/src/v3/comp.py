# The «ن» (thumb-sized, NORI 29 Nov) on top of the rendered frames: it lives on the base line and walks / hops to touch the design,
# timed to NORI's words. python3 comp.py <frames dir> <sub> <out.mp4> [k n]  |  python3 comp.py test t1 t2 ...
import sys, os, math, json, subprocess, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../../characters/nun/src"))
_a = sys.argv; sys.argv = sys.argv[:1]
import nun, layer
from nun import K, RED, GREEN
sys.argv = _a
FPS = 30; DUR = json.load(open(os.path.join(HERE, "map.json")))["dur"]
t = [w["s"] for s in json.load(open(os.path.join(HERE, "voice-tight.wav.words.json"))) for w in s["words"]]
SC = 0.26; Y = 1262                       # thumb-sized; bowl sits on the line at y=1336
LOOK = lambda lx, ly, **k: dict(lx=lx, ly=ly, **k)
WARN = dict(anger=1, tint=RED, tipL=4, tipR=40, ly=-0.6, eh=0.9, alarm=1, label="تحذّر")
OK = dict(tint=GREEN, cres=1, tipL=48, tipR=48, ds=1.3, dy=-30, label="تمام")
POINT_R = dict(lx=0.9, ly=-0.3, tipR=60, rot=-10, label="يأشر")
THINK = dict(lx=0.5, ly=-0.9, eh=0.75, tipR=40, rot=-5, orbit=1, label="تفكّر")
LAUGH = dict(a=1.08, b=0.92, cres=1, bounce=1, tipL=24, tipR=24, label="تضحك")
UP = LOOK(-0.5, -0.9)
def hold(a, b, e): return [K(a, **e), K(b, **e)]
PUSH = dict(lx=0.7, ly=-0.4, tipL=10, tipR=60, rot=-12, label="تدفع")
WIDE = dict(a=1.28, b=0.92, tipL=62, tipR=62, ew=1.2, ly=-0.6, label="توسّع")
SMALL = dict(a=0.88, b=0.88, tipL=10, tipR=10, ly=-0.7, label="تصغّر")
TILT = dict(lx=0.4, ly=-0.8, rot=14, tipR=30, label="تفكّر")
nun.keys = sorted(hold(0, t[3] - .1, LOOK(-0.6, -0.8, eh=0.7)) + hold(t[3] + .1, t[11], LOOK(-0.6, -0.8, eh=0.6)) + hold(t[12] - .05, t[14] - .1, WARN)
    + hold(t[14], t[20] - .1, UP) + hold(t[20], t[23] - .2, THINK) + hold(t[23] - .1, t[25], PUSH) + hold(t[25] + .2, t[32] - .1, UP)
    + hold(t[32] - .05, t[33] - .1, OK) + hold(t[34] - .05, t[36], WIDE) + hold(t[36] + .2, t[37] - .1, UP) + hold(t[38] - .05, t[39] + .4, SMALL)
    + hold(t[39] + .6, t[42] - .1, OK) + hold(t[42], t[46] - .1, TILT) + hold(t[46] + .1, t[48] - .1, UP) + hold(t[48] - .05, t[49] - .1, LAUGH)
    + hold(t[49], t[57] - .1, THINK) + hold(t[57] - .05, DUR + 1, LAUGH), key=lambda k: k[0])
# walks on the line; hops up to touch the lonely word (t12) and to push «كل» down (t23)
POS = [[0, 900, Y], [t[12] - .3, 900, Y], [t[12] + .05, 705, 598], [t[14] - .15, 705, 598], [t[14] + .3, 900, Y], [t[20], 900, Y], [t[20] + .5, 540, Y],
       [t[23] - .3, 540, Y], [t[23] + .02, 262, 528], [t[23] + .6, 300, 560], [t[25] + .1, 300, 560], [t[25] + .5, 540, Y], [DUR + 1, 540, Y]]
def ee(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def pos(x):
    for a, b in zip(POS[:-1], POS[1:]):
        if a[0] <= x <= b[0]:
            k = ee((x - a[0]) / max(1e-6, b[0] - a[0])); hopk = math.sin(k * math.pi)
            walk = abs(b[1] - a[1]) > 5 and abs(b[2] - a[2]) < 5
            return a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k - (34 * hopk if walk else 0), walk and 0 < k < 1
    return POS[-1][1], POS[-1][2], False
BL = [1.4, 4.9, 9.6, 13.9, 17.2, 21.0, 26.4, 29.0, 31.3]
def blink(x):
    for b in BL:
        d = abs(x - b)
        if d < .09: return .1 + .9 * (d / .09) ** 1.5
    return 1.0
import wave
_w = wave.open(os.path.join(HERE, "../voice-tight.wav")); _sr = _w.getframerate(); _ch = _w.getnchannels()
_s = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float).reshape(-1, _ch).mean(1) / 32768
_hop = _sr // 100; _n = len(_s) // _hop
_db = 20 * np.log10(np.sqrt((_s[:_n * _hop].reshape(_n, _hop) ** 2).mean(1)) + 1e-6); _lv = np.clip((_db + 31) / 19, 0, 1)
ENV = np.zeros(_n); e = 0
for i, v in enumerate(_lv): e = e + (v - e) * (0.6 if v > e else 0.12); ENV[i] = e
amp = lambda x: float(ENV[int(x * 100)]) if 0 <= int(x * 100) < _n else 0.0
def draw(fr, x):
    p = dict(nun.params(min(x, DUR))); cx, cy, walking = pos(x)
    A = amp(x); p["b"] *= 1 - .10 * A; p["a"] *= 1 + .07 * A; p["rot"] += 6 * A * math.sin(x * 7.3) + (8 * math.sin(x * 18) if walking else 0)
    p["dy"] -= 55 * amp(x - .05); p["eh"] *= 1 + .15 * A
    hop = abs(math.sin((x - t[57]) * 7)) * 40 if t[57] < x < t[57] + .9 else 0
    shake = 5 * math.sin(x * 70) if (t[12] < x < t[12] + .4) else 0
    layer.composite(fr, p, x, blink(x), cx + shake, cy - 10 * A - hop + p["oy"] * SC, SC, glow_k=.5 + .8 * A,
                    opacity=1 - min(1, max(0, (x - (DUR - .45)) / .45)))
def load(d, i, sub): return sum(np.asarray(Image.open(f"{d}/f{i * sub + k:06d}.jpg"), float) for k in range(sub)) / sub
if __name__ == "__main__":
    if sys.argv[1] == "test":
        for x in sys.argv[2:]:
            fr = np.asarray(Image.open(os.path.join(HERE, f"t_{x}.png")).convert("RGB"), float); draw(fr, float(x))
            Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(os.path.join(HERE, f"c_{x}.png"))
        sys.exit()
    d, sub, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    k, n = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
    N = int(math.ceil(DUR * FPS)); lo, hi = N * k // n, N * (k + 1) // n
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(lo, hi):
        fr = load(d, i, sub); draw(fr, i / FPS); ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); sys.exit(ff.wait())
