# voice + light sfx (from tools/reel-mix.py, plus «snip» for the crop moves). python3 mix.py <dur>  (times = NORI's word starts)
import sys,subprocess,os,json
S='../../../sfx';dur=float(sys.argv[1])
K={'click':('04 واجهات ونقرات - UI & Clicks/click.wav',.20),'pop':('04 واجهات ونقرات - UI & Clicks/pop_soft.wav',.22),'tick':('04 واجهات ونقرات - UI & Clicks/soft_tick.wav',.25),
   'whoosh':('01 انتقالات - Transitions/whoosh_soft.wav',.17),'swipe':('01 انتقالات - Transitions/swipe.wav',.13),'err':('06 تنبيهات وأخطاء - Alerts/interface_error_001.wav',.12),
   'chime':('05 نغمات - Chimes & Tones/soft_chime.wav',.18),'snip':('01 انتقالات - Transitions/rpg_knife_slice.wav',.11),'check':('04 واجهات ونقرات - UI & Clicks/check.wav',.16)}
T=[w['s'] for s in json.load(open('voice-tight.wav.words.json')) for w in s['words']]
EV=json.load(open('sfx.json'))
ev=[(k,(T[x] if isinstance(x,int) else x)+d) for k,x,d in EV]
cmd=['ffmpeg','-loglevel','error','-y','-i','voice-tight.wav'];f=f"[0]apad=whole_dur={dur},atrim=0:{dur},aformat=channel_layouts=stereo[v];";lab='[v]'
for i,(k,t) in enumerate(ev):
    cmd+=['-i',os.path.join(S,K[k][0])];f+=f"[{i+1}]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(max(0,t)*1000)}:all=1,volume={K[k][1]}[s{i}];";lab+=f"[s{i}]"
f+=lab+f"amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[o]"
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-ar','48000','mix.wav'],check=True);print('mix ok',len(ev),'sfx')
