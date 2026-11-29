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
nun.keys = sorted(hold(0, t[3] - .1, UP) + hold(t[3], t[5] - .2, WARN) + hold(t[5], t[8] - .1, THINK) + hold(t[8], t[13] - .1, POINT_R)
    + hold(t[14] - .05, t[16] - .2, OK) + hold(t[16], t[22] - .15, THINK) + hold(t[22] - .05, t[24] - .1, WARN) + hold(t[25] - .05, t[27] - .1, OK)
    + hold(t[28] - .05, t[29] - .2, OK) + hold(t[29], t[32] - .1, UP) + hold(t[32], t[35] - .15, OK) + hold(t[35], t[39] - .15, OK)
    + hold(t[39] - .05, t[42] - .2, WARN) + hold(t[42], t[48] - .1, LOOK(0, -0.95)) + hold(t[48] - .05, t[50] - .1, LAUGH)
    + hold(t[50], t[55] - .1, THINK) + hold(t[55] - .05, DUR + 1, LAUGH), key=lambda k: k[0])
# position keys [t, x, y]: walks on the line, hops up to touch the cut in point 2
POS = [[0, 860, Y], [t[5] - .1, 860, Y], [t[5] + .4, 300, Y], [t[10], 300, Y], [t[10] + .8, 700, Y], [t[16] - .2, 700, Y], [t[16] + .4, 300, Y],
       [t[22] - .3, 300, Y], [t[22] + .05, 429, 793], [t[24] - .1, 429, 793], [t[24] + .3, 300, Y], [t[29] - .1, 300, Y],
       [t[32] - .2, 825, Y], [t[35] - .35, 825, Y], [t[35] - .05, 255, Y], [t[39] - .35, 255, Y], [t[39] - .05, 540, Y],
       [t[42], 540, Y], [DUR + 1, 540, Y]]
def ee(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def pos(x):
    for a, b in zip(POS[:-1], POS[1:]):
        if a[0] <= x <= b[0]:
            k = ee((x - a[0]) / max(1e-6, b[0] - a[0])); hopk = math.sin(k * math.pi)
            walk = abs(b[1] - a[1]) > 5 and abs(b[2] - a[2]) < 5
            return a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k - (34 * hopk if walk else 0), walk and 0 < k < 1
    return POS[-1][1], POS[-1][2], False
BL = [1.2, 4.4, 9.0, 13.2, 17.0, 21.6, 25.2, 27.8]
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
    hop = abs(math.sin((x - t[56]) * 7)) * 40 if t[56] < x < t[56] + .9 else 0
    shake = 5 * math.sin(x * 70) if (t[3] < x < t[3] + .4 or t[41] < x < t[41] + .4) else 0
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
