import json
A,B=json.load(open('title.json'))
gap=330;W=A['w']+B['w']+gap
P=[]
for x,y in B['p']:
    if all((x-a)**2+(y-b)**2>125**2 for a,b in P): P.append((x,y))
s=17
T=f'<svg class="logo" viewBox="-20 -900 {W+40} 1260" aria-hidden="true"><path fill="currentColor" d="{A["d"]}" transform="translate({B["w"]+gap} 0)"/><path d="{B["d"]}" fill="rgba(230,184,76,.16)" stroke="#E6B84C" stroke-width="13"/><g fill="#0C0C0E" stroke="#F2F0EB" stroke-width="10">'+''.join(f'<rect x="{x-s}" y="{y-s}" width="{2*s}" height="{2*s}"/>' for x,y in P)+'</g></svg>'
h=open('ui.html').read().replace('__TITLE__',T).replace('__ENGINE__',open('engine.js').read()).replace('__GLASS__',open('glass.js').read())
open('index.html','w').write(h);print(len(h),len(P))
