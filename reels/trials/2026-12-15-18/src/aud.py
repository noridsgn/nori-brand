import sys,subprocess
i=sys.argv[1];f=dict(zip('WPKH',sys.argv[2:6]))
ev=[('W',2.1,.5),('W',4.5,.5),('W',6.9,.5),('P',8.1,.6)]
ev+={'a':[('K',x*.22,.4) for x in range(6)]+[('P',4.85,.5),('H',7.4,.5)],'b':[('P',2.5,.6),('H',7.3,.5)],'c':[('P',.12+x*.36,.55) for x in range(4)]+[('P',5.1,.6),('H',7.4,.5)],'d':[('K',2.3+x*.16,.4) for x in range(7)]+[('H',7.8,.5)]}[i]
c=['ffmpeg','-loglevel','error','-y','-f','lavfi','-t','10','-i','anullsrc=r=48000:cl=stereo'];g='';l='[0]'
for n,(k,t,v) in enumerate(ev,1):c+=['-i',f[k]];g+=f'[{n}]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(t*1000)}:all=1,volume={v}[s{n}];';l+=f'[s{n}]'
subprocess.run(c+['-filter_complex',g+l+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,loudnorm=I=-20:TP=-2,aresample=48000[o]','-map','[o]',f'{i}.wav'],check=True)
