# SFX bed for «قلم رصاص قبل الفوتوشوب» (draft timing, no voice yet).
# Pencil scratches are synthesised in code; the rest come from nori-brand/sfx (CC0).
# python3 sfx.py <out.wav> [timing.json]  -> 48 kHz stereo, peaks kept low under the voice.
import sys, json, glob, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly
SR = 48000; DUR = 25.5
HERE = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(HERE, '../../../sfx')
T = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
g = lambda k, v: T.get(k, v)
out = np.zeros((int(SR * DUR) + SR, 2))
rng = np.random.default_rng(7)

def load(pat):
    f = sorted(glob.glob(os.path.join(SFX, '*', pat)))[0]
    sr, x = wavfile.read(f); x = x.astype(float)
    x /= (np.abs(x).max() or 1)
    if x.ndim == 1: x = np.stack([x, x], 1)
    if sr != SR: x = resample_poly(x, SR, sr, axis=0)
    return x

def put(x, t, gain):
    i = int(t * SR); n = min(len(x), len(out) - i)
    if n > 0: out[i:i + n] += x[:n] * gain

def scratch(t0, t1, gain=.22):
    n = int((t1 - t0) * SR); x = rng.standard_normal(n)
    x = sosfilt(butter(2, [1800, 7000], 'bandpass', fs=SR, output='sos'), x)
    tt = np.arange(n) / SR
    env = (0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 7.5 * tt + rng.uniform(0, 6)))) * (0.8 + 0.2 * rng.standard_normal(n).cumsum() / np.sqrt(n) / 3)
    fade = np.minimum(1, np.minimum(tt / .03, (tt[-1] - tt) / .05 + 1e-9))
    x = x * env * fade; x /= np.abs(x).max()
    put(np.stack([x * .9, x], 1), t0, gain)

for a, b in g('draw', [[.12, 1.02], [1.0, 1.45], [1.4, 1.8], [5.7, 6.3], [6.25, 6.85], [6.8, 7.4], [9.85, 10.54], [11.7, 12.45], [12.9, 13.65], [14.1, 14.85], [18.1, 18.7]]):
    scratch(a, b)
wh = load('whoosh_soft.wav')
for t in g('whoosh', [2.55, 5.2, 16.85, 19.45]): put(wh, t - .1, .35)
pop = load('ihsan_pop_04_pop_sound.wav')
for t in g('pop', [1.85, 2.85, 3.1, 4.4, 6.95, 8.1, 8.85, 11.95, 13.15, 14.35, 17.4, 21.2, 23.0, 23.6]): put(pop, t, .22)
put(load('interface_error_002.wav'), g('error', 10.55), .3)
put(load('digital_power_up2.wav')[:int(1.2 * SR)], g('riser', 3.8), .14)
clk = load('ihsan_ui_click_05_click_tick.wav')[:int(.12 * SR)]
a, b = g('typing', [21.7, 23.1])
for k in range(26): put(clk, a + (b - a) * k / 26, .12)
put(load('ding.wav'), g('ding', 23.5), .25)
out = out[:int(SR * DUR)]
out *= 0.5 / max(np.abs(out).max(), 1e-6)  # bed peaks at −6 dBFS; final loudness set at the mux
wavfile.write(sys.argv[1], SR, (out * 32767).astype(np.int16))
print('sfx ok', sys.argv[1])
