set -e
n=$1; D=$(python3 -c "import re;print(re.search(r'DUR=([0-9.]+)',open('w$n.js').read()).group(1))")
node render.js r$n.html v$n.mp4 $D 30
