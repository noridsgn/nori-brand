# writes words.js (const W=[start times], DUR) from voice-tight.wav.words.json + map.json in the reel folder
import json, sys, os
d = sys.argv[1]; extra = float(sys.argv[2]) if len(sys.argv) > 2 else 0
W = [w["s"] for s in json.load(open(os.path.join(d, "voice-tight.wav.words.json"))) for w in s["words"]]
dur = json.load(open(os.path.join(d, "map.json")))["dur"] + extra
open(os.path.join(d, "words.js"), "w").write(f"const W={json.dumps(W)};const DUR={dur};\n")
print(len(W), dur)
