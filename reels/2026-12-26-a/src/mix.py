import sys,subprocess,json
d,out,dur,ev=sys.argv[1],sys.argv[2],float(sys.argv[3]),json.loads(sys.argv[4])
S='/home/claude/nori-brand/sfx/'
K={'click':('04 واجهات ونقرات - UI & Clicks/click.wav',.20),'pop':('04 واجهات ونقرات - UI & Clicks/pop_soft.wav',.22),'whoosh':('01 انتقالات - Transitions/whoosh_soft.wav',.16),'err':('06 تنبيهات وأخطاء - Alerts/interface_error_001.wav',.12),'chime':('05 نغمات - Chimes & Tones/soft_chime.wav',.18),'check':('04 واجهات ونقرات - UI & Clicks/check.wav',.16),'type':('04 واجهات ونقرات - UI & Clicks/ihsan_typing_02_keyboard_typing_001.wav',.12)}
cmd=['ffmpeg','-loglevel','error','-y','-i',d+'voice-final.m4a'];f=f"[0]apad=whole_dur={dur},atrim=0:{dur},aformat=sample_rates=48000:channel_layouts=stereo[v];";lab='[v]'
for i,(k,t) in enumerate(ev):
    cmd+=['-i',S+K[k][0]];f+=f"[{i+1}]atrim=0:1.2,aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(max(0,t)*1000)}:all=1,volume={K[k][1]}[s{i}];";lab+=f"[s{i}]"
f+=lab+f"amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[o]"
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-ar','48000',out],check=True)
