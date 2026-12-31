import sys,os,glob
sys.path.insert(0,'/home/claude/work/khotoot'); os.chdir('/home/claude/work/khotoot')
import deck as K
from playwright.sync_api import sync_playwright
W='/home/claude/work/ajwaa'
def im(n): return next(iter(glob.glob(f'{W}/img/{n}.*')),None)
C=K.CSS+'''.ph{position:absolute;inset:0}.big{position:absolute;left:0;right:0;text-align:center;font-family:'Najma 212';line-height:1.35;white-space:nowrap;text-shadow:0 6px 60px rgba(0,0,0,.35)}
.ln{position:absolute;top:0;bottom:0;width:3px;background:#F6F1E7}
.org{position:absolute;right:72px;bottom:var(--b);width:228px}.org div{height:304px;border:5px solid #F6F1E7;background-size:cover;background-position:center;box-shadow:0 18px 50px rgba(0,0,0,.45)}.org span{display:block;font-size:28px;font-weight:600;margin-bottom:10px}
.ask{position:absolute;left:72px;right:344px;bottom:var(--b);text-align:right;font-size:38px;line-height:1.55}.ask b{display:block;font-size:28px;font-weight:600;opacity:.8;margin-bottom:4px}'''
BG={1:'#9c9583',2:'linear-gradient(#c9782e,#7a3c12)',3:'linear-gradient(#14343f,#0a171c)',4:'linear-gradient(#b9c2b6,#7f8a80)',5:'linear-gradient(#070b18,#1a130c)'}
def bg(n,x=''):
    p=im(n); return f'background:url(file://{p}) {x or "center"}/1080px 1440px' if p else f'background:{BG[n]}'
S={2:('غبار',350,130,'هوا برتقالي ثقيل، وشمس باهتة، والبعيد يختفي'),3:('مطر',400,95,'شارع مبلل يعكس، ونور أزرق، والليتات بس حمر'),4:('ضباب',350,130,'ألوان باهتة، والبعيد يختفي، ونور واحد ضعيف'),5:('ليل',430,80,'نجوم صغيرة، ونور السيارة بس، والباقي ظلام')}
DK={2:'#2a1206',3:'#050d11',4:'#1f2722',5:'#04060c'}
top='<div class="top"><span>نوري | NORI</span><span dir="ltr">@nori.dsgn</span></div>'
gr=f'<div class="gr" style="background:url({K.GR});opacity:.10;mix-blend-mode:overlay"></div>'
def page(n):
    if n==1:
        o=[2,3,4,5]; b=''.join(f'<div style="position:absolute;top:0;bottom:0;right:{i*270}px;width:270px;{bg(k,f"{-(810-i*270)}px 0")}"></div>' for i,k in enumerate(o))
        b+=''.join(f'<div class="ln" style="right:{i*270-1}px"></div>' for i in(1,2,3))
        b+='<div class="sh" style="background:linear-gradient(180deg,#0008 0,#0005 34%,#0000 52%,#0000 74%,#000a 100%)"></div>'+gr+top
        b+='<div style="position:absolute;top:128px;left:0;right:0;text-align:center;font-size:84px;line-height:1.3">صورة وحدة</div><div class="big" style="font-size:262px;top:225px">4 أجواء</div>'
        b+=''.join(f'<div style="position:absolute;bottom:72px;right:{i*270}px;width:270px;text-align:center;font-size:40px;font-weight:600">{S[k][0]}</div>' for i,k in enumerate(o))
    else:
        w,sz,y,a=S[n]; bt=196 if n==5 else 72
        b=f'<div class="ph" style="{bg(n)}"></div><div class="sh" style="background:linear-gradient(180deg,{DK[n]}66 0,{DK[n]}00 36%,{DK[n]}00 58%,{DK[n]}dd 88%)"></div>{gr}{top}<div class="big" style="font-size:{sz}px;top:{y}px">{w}</div>'
        b+=f'<div style="--b:{bt}px"><div class="org"><span>الأصل</span><div style="{bg(1).replace("1080px 1440px","cover")}"></div></div><div class="ask"><b>شنو تطلب؟</b>{a}</div></div>'
        if n==5: b+='<style>.org{width:196px}.org div{height:261px}.ask{right:312px}.cta{bottom:56px;padding:20px 38px}</style><div class="cta"><span>علّق «أجواء» وتوصلك البرومبتات بالخاص</span></div>'
    return f'<meta charset=utf8><style>{C}</style>{b}'
if __name__=='__main__':
    with sync_playwright() as p:
        g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1080,'height':1440})
        for n in range(1,6):
            open(W+'/t.html','w').write(page(n));g.goto(f'file://{W}/t.html');g.wait_for_timeout(500);g.screenshot(path=f'{W}/out/{n}.png')
