# Sound for the quiz trial: ticks that speed up, buzzer at time-up, reveal swipe, "correct" blip, whooshes, pops.
import subprocess
Q = 'nb/sfx/'
F = {
    'tick': Q + '04 واجهات ونقرات - UI & Clicks/ihsan_tick_05_metal_tick_1.wav',
    'buzz': Q + '06 تنبيهات وأخطاء - Alerts/interface_error_004.wav',
    'swipe': Q + '01 انتقالات - Transitions/swipe_03.wav',
    'ok': Q + '04 واجهات ونقرات - UI & Clicks/check.wav',
    'whoosh': Q + '01 انتقالات - Transitions/whoosh_fast.wav',
    'pop': Q + '04 واجهات ونقرات - UI & Clicks/ihsan_pop_02_pop_aif.wav',
    'rise': Q + '03 تصاعد - Risers/riser_soft.wav',
    'ding': Q + '05 نغمات - Chimes & Tones/ding.wav',
}
DUR = 26
TS = [0, 7.6, 15.2]
ev = []
for i, ts in enumerate(TS):
    te = ts + 4
    for k in range(3):                      # one tick a second
        ev.append(('tick', ts + k, .7))
    for k in range(8):                      # last second: ticks speed up
        ev.append(('tick', ts + 3 + k * .125, .55 + k * .05))
    ev.append(('rise', ts + 2.9, .35))
    ev.append(('buzz', te, .8))
    if i < 2:
        ev += [('swipe', te + .15, .6), ('ok', te + 1.6, .8), ('whoosh', ts + 7.0 - (0 if i else 0), .55)]
    else:
        ev += [('pop', te + .35 + k * .15, .7) for k in range(3)] + [('ding', te + 1.1, .5)]
ev = [e for e in ev if e[1] < DUR]
c = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-t', str(DUR), '-i', 'anullsrc=r=48000:cl=stereo']
g, l = '', '[0]'
for n, (k, t, v) in enumerate(ev, 1):
    c += ['-i', F[k]]
    g += f'[{n}]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(t*1000)}:all=1,volume={v}[s{n}];'
    l += f'[s{n}]'
subprocess.run(c + ['-filter_complex', g + l + f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5,aresample=48000[o]',
                    '-map', '[o]', 'quiz.wav'], check=True)
print(len(ev), 'events')
