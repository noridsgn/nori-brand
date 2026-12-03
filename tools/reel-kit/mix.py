# voice + light sfx. python3 mix.py <reel dir>   (sfx.json = [[name, word index or seconds(float), offset]])
import sys,subprocess,os,json
R=os.path.abspath(sys.argv[1]);S='/home/claude/nori-brand/sfx'
dur=json.load(open(f'{R}/map.json'))['dur']+float(os.environ.get('EXTRA','0'))
K={'click':('04 واجهات ونقرات - UI & Clicks/click.wav',.20),'pop':('04 واجهات ونقرات - UI & Clicks/pop_soft.wav',.22),'tick':('04 واجهات ونقرات - UI & Clicks/soft_tick.wav',.25),
   'whoosh':('01 انتقالات - Transitions/whoosh_soft.wav',.17),'swipe':('01 انتقالات - Transitions/swipe.wav',.13),'err':('06 تنبيهات وأخطاء - Alerts/interface_error_001.wav',.12),
   'chime':('05 نغمات - Chimes & Tones/soft_chime.wav',.18),'check':('04 واجهات ونقرات - UI & Clicks/check.wav',.16)}
T=[w['s'] for s in json.load(open(f'{R}/voice-tight.wav.words.json')) for w in s['words']]
ev=[(k,(T[x] if isinstance(x,int) else x)+d) for k,x,d in json.load(open(f'{R}/sfx.json'))]
cmd=['ffmpeg','-loglevel','error','-y','-i',f'{R}/voice-tight.wav'];f=f"[0]apad=whole_dur={dur},atrim=0:{dur},aformat=channel_layouts=stereo[v];";lab='[v]'
for i,(k,t) in enumerate(ev):
    cmd+=['-i',os.path.join(S,K[k][0])];f+=f"[{i+1}]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(max(0,t)*1000)}:all=1,volume={K[k][1]}[s{i}];";lab+=f"[s{i}]"
f+=lab+f"amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[o]"
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-ar','48000',f'{R}/mix.wav'],check=True);print('mix ok',len(ev))
