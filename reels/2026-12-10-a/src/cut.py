# (9 Dec build: pads 0.16 s before / 0.1 s after each chunk so soft first letters are kept; detect at -40 dB) tighten NORI's pauses (29 Nov: tighter than 26 Nov): every silence longer than 0.3 s -> 0.24 s, speech untouched; writes map.json
import json,subprocess,re
log=subprocess.run(["ffmpeg","-hide_banner","-i","vo.wav","-af","silencedetect=n=-40dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r"silence_start: ([0-9.]+)",log)];se=[float(x) for x in re.findall(r"silence_end: ([0-9.]+)",log)]
sil=[(a,b) for a,b in zip(ss,se) if b-a>0.3]
import subprocess as _s;total=float(_s.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","vo.wav"],capture_output=True,text=True).stdout);P=0.07
speech=[];cur=0.0
for a,b in sil:
    if a>cur: speech.append((max(0,cur-0.16 if cur>0 else 0),a+0.1))
    cur=b
ch=[(round(a,3),round(b,3)) for a,b in speech if b-a>0.15]
import os;EX=[int(x) for x in os.environ.get("EXCL","").split(",") if x];ch=[c for i,c in enumerate(ch) if i not in EX]
lead=0.2;tail=1.4;gap=0.24
pos=lead;out=[]
for i,(a,b) in enumerate(ch):
    out.append([a,b,round(pos,3)]);pos+=b-a+(gap if i<len(ch)-1 else 0)
dur=round(pos+tail,2)
fl=f"anullsrc=r=48000:cl=stereo,atrim=0:{lead}[l];"
for i,(a,b,p) in enumerate(out):
    fl+=f"[0]atrim={a}:{b},asetpts=N/SR/TB,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03}:d=0.03[c{i}];"
    if i<len(out)-1: fl+=f"anullsrc=r=48000:cl=stereo,atrim=0:{gap}[g{i}];"
fl+=f"anullsrc=r=48000:cl=stereo,atrim=0:{tail}[t];"
seq="[l]"+"".join(f"[c{i}]"+(f"[g{i}]" if i<len(out)-1 else "") for i in range(len(out)))+"[t]"
fl+=seq+f"concat=n={2+2*len(out)-1}:v=0:a=1,loudnorm=I=-15:TP=-1.5:LRA=11[o]"
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","vo.wav","-filter_complex",fl,"-map","[o]","-ar","48000","voice-tight.wav"],check=True)
json.dump({"chunks":out,"dur":dur},open("map.json","w"),indent=1)
print(dur);[print(c) for c in out]
