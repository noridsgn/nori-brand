# SFX bed for «علب الجمعية», timed to NORI's words (words.json). CC0 files from nori-brand/sfx + a synthesised printer whir.
# python3 sfx.py sfx.wav
import sys, json, glob, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly
SR = 48000; END = 57.1
HERE = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(HERE, '../../../sfx')
W = json.load(open(os.path.join(HERE, 'words.json'))); T = lambda i: W[i]['s']
out = np.zeros((int(SR * END) + SR, 2))
def load(pat):
    f = sorted(glob.glob(os.path.join(SFX, '*', pat)))[0]
    sr, x = wavfile.read(f); x = x.astype(float)
    if x.ndim == 1: x = np.stack([x, x], 1)
    x = x[:, :2]; x /= (np.abs(x).max() or 1)
    if sr != SR: x = resample_poly(x, SR, sr, axis=0)
    return x
def put(x, t, g, maxlen=None):
    if maxlen: x = x[:int(maxlen * SR)].copy(); n = len(x); f = min(n, int(.05 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]
    i = int(t * SR); n = min(len(x), len(out) - i)
    if n > 0 and i >= 0: out[i:i + n] += x[:n] * g
SC = [6.66, 11.55, 18.33, 23.83, 30.55, 36.0, 45.16, 50.63]
wh = load('whoosh_soft.wav')
for t in SC: put(wh, t - .25, .32)
pop = load('ihsan_pop_04_pop_sound.wav')
for k in range(0, 40, 4): put(pop, .05 + k * .035, .06)            # boxes landing
for i in [83, 86, 88, 103, 105, 110, 112]: put(pop, T(i), .2)
hit = load('low_thud.wav')
for i in [7, 19, 33, 62, 79, 93, 108]: put(hit, T(i), .3, 1.2)
put(load('ihsan_ui_click_05_click_tick.wav'), T(3), .18)            # the box comes forward
tick = load('ihsan_tick_05_metal_tick_1.wav')
for k in range(3): put(tick, T(91) + k * .47, .25, .3)
put(load('interface_error_002.wav'), T(93), .25)
clk = load('ihsan_ui_click_05_click_tick.wav')[:int(.1 * SR)]
for k in range(4): put(clk, T(108) + k * .12, .14)
put(load('ding.wav'), T(114), .22)
# printer whir (synth): filtered noise with a slow motor wobble
n = int(1.6 * SR); x = np.random.default_rng(3).standard_normal(n)
x = sosfilt(butter(2, [180, 1400], 'bandpass', fs=SR, output='sos'), x); tt = np.arange(n) / SR
x *= (0.6 + 0.4 * np.sin(2 * np.pi * 9 * tt)) * np.minimum(1, np.minimum(tt / .1, (tt[-1] - tt) / .3)); x /= np.abs(x).max()
put(np.stack([x, x], 1), SC[4] + .1, .16)
out = out[:int(SR * END)]
out *= 0.45 / max(np.abs(out).max(), 1e-6)
wavfile.write(sys.argv[1], SR, (out * 32767).astype(np.int16)); print('sfx ok')
