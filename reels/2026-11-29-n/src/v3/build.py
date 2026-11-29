# <src.html> + NORI's word times -> <out.html>   (python3 build.py [reel.src.html reel.html])
import json,sys;src,out=(sys.argv[1],sys.argv[2]) if len(sys.argv)>2 else ('reel.src.html','reel.html')
w=json.load(open('voice-tight.wav.words.json'));d=json.load(open('map.json'))['dur']
open(out,'w').write(open(src).read().replace('/*WORDS*/',json.dumps(w,ensure_ascii=False)).replace('/*DUR*/',str(d)))
