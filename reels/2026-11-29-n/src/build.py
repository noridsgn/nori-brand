# reel.src.html + NORI's word times -> reel.html
import json;w=json.load(open('voice-tight.wav.words.json'));d=json.load(open('map.json'))['dur']
open('reel.html','w').write(open('reel.src.html').read().replace('/*WORDS*/',json.dumps(w,ensure_ascii=False)).replace('/*DUR*/',str(d)))
