import json,re,sys,subprocess
n=int(sys.argv[1]);s=open(f'w{n}.js').read();TW=json.loads(re.search(r'const TW=(\[.*?\]);',s).group(1));DUR=float(re.search(r'DUR=([0-9.]+)',s).group(1));E=float(re.search(r'END=\{t:([0-9.]+)',s).group(1));kw=re.search(r"kw:'(.*?)'",s).group(1)
T=lambda i:TW[i]
ev={21:[('whoosh',.05),('pop',T(5)-.1),('err',T(14)),('pop',T(26)),('pop',T(38)),('click',T(60)+.05),('check',T(65))],
22:[('whoosh',T(6)-.2),('err',T(9)),('pop',T(23)),('check',T(27)),('click',T(39)),('click',T(40)),('click',T(41)),('pop',T(53)),('whoosh',T(59))],
24:[('whoosh',.05),('err',.2),('pop',T(22)),('pop',T(24)),('err',T(35)),('pop',T(37)),('click',T(51)),('whoosh',T(62)-.2),('click',T(64)+.7),('check',T(66))],
26:[('whoosh',.05),('whoosh',T(6)),('err',T(12)),('whoosh',T(28)),('err',T(32)+.4),('pop',T(42)),('whoosh',T(58)+.2),('err',T(74))]}[n]
ev+=[('whoosh',E-.3),('type',E+.6),('pop',E+.6+len(kw)*.16+.2)]
subprocess.run(['python3','mix.py',f'/home/claude/nori-brand/reels/2026-12-{n}-a/',f'mix{n}.wav',str(DUR),json.dumps(ev)],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'v{n}.mp4','-i',f'mix{n}.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'reel{n}.mp4'],check=True);print('ok',n)
