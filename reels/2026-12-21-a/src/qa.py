import subprocess,sys,cv2,numpy as np,re
n=sys.argv[1];f=f'reel{n}.mp4';d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
ts=[0,.5,1,2,3]+list(np.arange(6,d,3));ims=[]
for t in ts:
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',f,'-frames:v','1','/tmp/q.png']);ims.append(cv2.resize(cv2.imread('/tmp/q.png'),(216,384)))
while len(ims)%9:ims.append(np.zeros_like(ims[0]))
rows=[np.hstack(ims[i:i+9]) for i in range(0,len(ims),9)];cv2.imwrite(f'qa{n}.png',np.vstack(rows))
s=subprocess.run(['ffmpeg','-i',f,'-af','silencedetect=n=-40dB:d=1.0,ebur128','-f','null','-'],capture_output=True,text=True).stderr
print(n,'dur',round(d,1),'long silences:',re.findall(r'silence_duration: ([0-9.]+)',s),'I:',re.findall(r'I:\s+(-?[0-9.]+) LUFS',s)[-1:])
