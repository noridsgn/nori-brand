# Put the thumb-sized «ن» on the rendered HTML frames, keyed to NORI's words. Reel-specific moves live in <reel>/nuncfg.py:
#   KEYS = [(t0, t1, EXPR)], POS = [(t, x, y)], HOPS = [t], SHAKES = [t], SC (scale)
# python3 nunc.py <reel dir> <frames dir> <sub> <out.mp4> [k n]   |   python3 nunc.py <reel dir> test t1 t2 ...
import sys, os, math, json, subprocess, wave, importlib.util, numpy as np
from PIL import Image
R = os.path.abspath(sys.argv[1])
sys.path.insert(0, "/home/claude/nori-brand/characters/nun/src")
_a = sys.argv; sys.argv = sys.argv[:1]
import nun, layer
from nun import K, RED, GREEN
sys.argv = _a
FPS = 30
W = [w["s"] for s in json.load(open(os.path.join(R, "voice-tight.wav.words.json"))) for w in s["words"]]
DUR = json.load(open(os.path.join(R, "map.json")))["dur"] + float(os.environ.get("EXTRA", "0"))
E = dict(
    CALM={}, LOOKL=dict(lx=-0.6, ly=-0.5), LOOKR=dict(lx=0.6, ly=-0.5), UP=dict(lx=0, ly=-0.95), LOOKUPL=dict(lx=-0.5, ly=-0.9),
    THINK=dict(lx=0.5, ly=-0.9, eh=0.75, tipR=40, rot=-5, orbit=1),
    WARN=dict(anger=1, tint=RED, tipL=4, tipR=40, ly=-0.6, eh=0.9, alarm=1),
    SQUINT=dict(eh=0.35, anger=0.5, tipL=50, tipR=50, ly=-0.3),
    SHOCK=dict(a=0.9, b=1.12, tipL=40, tipR=40, ew=1.45, eh=1.45, dy=-120, ds=1.15, oy=-30),
    OK=dict(tint=GREEN, cres=1, tipL=48, tipR=48, ds=1.3, dy=-30),
    LAUGH=dict(a=1.08, b=0.92, cres=1, bounce=1, tipL=24, tipR=24),
    PUSH=dict(lx=-0.7, ly=-0.4, tipL=60, tipR=10, rot=12), PUSHR=dict(lx=0.7, ly=-0.4, tipL=10, tipR=60, rot=-12),
    SMALL=dict(a=0.88, b=0.88, tipL=10, tipR=10, ly=-0.7), WIDE=dict(a=1.28, b=0.92, tipL=62, tipR=62, ew=1.2, ly=-0.6),
    NOD=dict(lx=0, ly=0.2, eh=0.8, cres=0.6), CONFUSE=dict(lx=0.3, ly=-0.6, rot=14, tipR=30, orbit=1, eh=1.2, ew=0.9),
)
spec = importlib.util.spec_from_file_location("cfg", os.path.join(R, "nuncfg.py")); cfg = importlib.util.module_from_spec(spec)
cfg.W = W; cfg.DUR = DUR; spec.loader.exec_module(cfg)
SC = getattr(cfg, "SC", 0.26)
keys = []
for a, b, e in cfg.KEYS: keys += [K(a, **E[e]), K(b, **E[e])]
nun.keys = sorted(keys, key=lambda k: k[0])
POS = sorted(cfg.POS)
def sm(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def pos(x):
    for a, b in zip(POS[:-1], POS[1:]):
        if a[0] <= x <= b[0]:
            k = sm((x - a[0]) / max(1e-6, b[0] - a[0])); arc = math.sin(k * math.pi) * min(70, math.hypot(b[1] - a[1], b[2] - a[2]) * .35)
            return a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k - arc
    return (POS[-1][1], POS[-1][2]) if x > POS[-1][0] else (POS[0][1], POS[0][2])
BL = [x for x in np.arange(1.3, DUR, 3.7)]
def blink(x):
    for b in BL:
        d = abs(x - b)
        if d < .09: return .1 + .9 * (d / .09) ** 1.5
    return 1.0
_w = wave.open(os.path.join(R, "voice-tight.wav")); _sr = _w.getframerate(); _ch = _w.getnchannels()
_s = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float).reshape(-1, _ch).mean(1) / 32768
_hop = _sr // 100; _n = len(_s) // _hop
_db = 20 * np.log10(np.sqrt((_s[:_n * _hop].reshape(_n, _hop) ** 2).mean(1)) + 1e-6); _lv = np.clip((_db + 31) / 19, 0, 1)
ENV = np.zeros(_n); e = 0
for i, v in enumerate(_lv): e = e + (v - e) * (0.6 if v > e else 0.12); ENV[i] = e
def amp(x):
    i = int(x * 100); return float(ENV[i]) if 0 <= i < _n else 0.0
def draw(fr, x):
    p = dict(nun.params(min(x, DUR - .01))); cx, cy = pos(x); A = amp(x)
    p["b"] *= 1 - .10 * A; p["a"] *= 1 + .07 * A; p["rot"] += 6 * A * math.sin(x * 7.3); p["dy"] -= 55 * amp(x - .05); p["eh"] *= 1 + .15 * A
    hop = sum(abs(math.sin((x - h) * 7)) * 34 for h in cfg.HOPS if h < x < h + .9)
    shake = sum(5 * math.sin(x * 70) for s in cfg.SHAKES if s < x < s + .45)
    op = min(1, max(0, (x - getattr(cfg, "IN", 0.0)) / .35)) * (1 - min(1, max(0, (x - (DUR - .4)) / .4)))
    layer.composite(fr, p, x, blink(x), cx + shake, cy - 10 * A - hop + p["oy"] * SC, SC, glow_k=.5 + .8 * A, opacity=op)
def load(d, i, sub): return sum(np.asarray(Image.open(f"{d}/f{i * sub + k:06d}.jpg"), float) for k in range(sub)) / sub
if __name__ == "__main__":
    if sys.argv[2] == "test":
        for x in sys.argv[3:]:
            fr = np.asarray(Image.open(os.path.join(R, f"t_{x}.png")).convert("RGB"), float); draw(fr, float(x))
            Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(os.path.join(R, f"c_{x}.png"))
        sys.exit()
    d, sub, out = sys.argv[2], int(sys.argv[3]), sys.argv[4]
    k, n = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, 1)
    N = int(math.ceil(DUR * FPS)); lo, hi = N * k // n, N * (k + 1) // n
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(lo, hi):
        fr = load(d, i, sub); draw(fr, i / FPS); ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); sys.exit(ff.wait())
