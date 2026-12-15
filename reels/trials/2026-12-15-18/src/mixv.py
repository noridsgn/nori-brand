import sys,subprocess,json
i=sys.argv[1];T=json.load(open('vo/timing.json'))[i];B,S,W,D=T['B'],T['S'],T['W'],T['dur']
Q='nb/sfx/';f={'W':Q+'01 انتقالات - Transitions/whoosh_soft.wav','P':Q+'04 واجهات ونقرات - UI & Clicks/pop_soft.wav','K':Q+'04 واجهات ونقرات - UI & Clicks/soft_tick.wav','H':Q+'05 نغمات - Chimes & Tones/soft_chime.wav'}
ev=[('W',b-.3,.14) for b in B[1:]]+[('P',T['end'],.2)]
w=lambda n:W[min(n,len(W)-1)];s=lambda n:S[min(n,len(S)-1)]
ev+={'a':[('K',x*.2,.16) for x in range(6)]+[('P',s(4)-.1,.16),('H',s(6),.14)],'b':[('P',B[1]+.15,.18),('H',w(16),.14)],'c':[('P',.12+x*.36,.16) for x in range(4)]+[('P',w(11),.16),('H',s(5),.14)],'d':[('K',B[1]+.1+x*.15,.16) for x in range(7)]+[('H',s(5)+.5,.14)]}[i]
c=['ffmpeg','-loglevel','error','-y','-i',f'vo/{i}.voice.wav'];g=f'[0]aformat=channel_layouts=stereo,apad=whole_dur={D}[v];';l='[v]'
for n,(k,t,v) in enumerate(ev,1):c+=['-i',f[k]];g+=f'[{n}]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(max(0,t)*1000)}:all=1,volume={v}[s{n}];';l+=f'[s{n}]'
subprocess.run(c+['-filter_complex',g+l+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=8,aresample=48000[o]','-map','[o]','-t',str(D),f'{i}.wav'],check=True);print(D)
