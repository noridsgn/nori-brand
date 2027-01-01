import re,json
s=open('logo.svg').read(); subs=[q for p in re.findall(r' d="([^"]*)"',s) for q in re.findall(r'M[^M]*',p)]
g={'steam':subs[0:3],'cup':subs[3:7],'noon':subs[7:9],'sauc':subs[9:]}
LOGO=''.join(f'<path class="p {k}" fill-rule="evenodd" d="{"".join(v)}"/>' for k,v in g.items())
pts=[]
for q in subs:
    for c in re.findall(r'([MCLHV])([^MCLHVZz]*)',q):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',c[1])]
        if c[0]=='C':
            pts+= [(n[i+4],n[i+5]) for i in range(0,len(n)-5,6)]
        elif c[0] in 'ML': pts+=[(n[i],n[i+1]) for i in range(0,len(n)-1,2)]
print(len(pts))
OUT=''.join(f'<path class="o" pathLength="1" d="{q}"/>' for q in subs)
html=open('film.tpl.html').read().replace('%%LOGO%%',LOGO).replace('%%OUT%%',OUT).replace('%%PTS%%',json.dumps(pts))
open('film.html','w').write(html)
