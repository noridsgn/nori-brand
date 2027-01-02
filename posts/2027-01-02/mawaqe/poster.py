K='/home/claude/work/khotoot/fonts/'
FF=f'''@font-face{{font-family:Rub;src:url("file://{K}rub/Rubbama typeface/TTF/KORubbama-Black.ttf")}}@font-face{{font-family:RubX;src:url("file://{K}rub/Rubbama typeface/TTF/KORubbamaExpanded-BlackExpanded.ttf")}}
@font-face{{font-family:Zaa;src:url("file://{K}2070bdcc-Zaatar-Black.otf")}}@font-face{{font-family:Zaf;src:url("file://{K}3770d28d-ZafranArabic-Black.otf")}}@font-face{{font-family:Mom;src:url("file://{K}9d11d039-KoMomken-Regular.otf")}}
'''+''.join(f"@font-face{{font-family:Plex;font-weight:{w};src:url('file:///home/claude/work/g/fonts/{n}.ttf')}}" for w,n in((400,'Regular'),(600,'SemiBold'),(700,'Bold')))
BL,CR,OR,NV='#2146C7','#F3E9D6','#FF6B2C','#0F1B4A'
def waves():
    s=''
    for i in range(7):
        y=1012+i*64;a=14;n=6;L=1200/n
        p=f'M{-60-(i%2)*L/2:.0f} {y} q{L/4:.0f} {-a*2:.0f} {L/2:.0f} 0'+f' t{L/2:.0f} 0'*(2*n+2)
        s+=f'<path d="{p}" fill="none" stroke="{CR}" stroke-width="{9+i*3.1:.1f}"/>'
    return s
DHOW=f'''<g transform="translate(540 1000)"><path d="M-300-52 C-210-20 -120 0 0 0 C140 0 250-30 322-104 L342-150 L300-112 C240-76 120-62 0-62 C-120-62 -220-66 -318-96z" fill="{NV}"/>
<path d="M-18-62V-470h14V-62z" fill="{NV}"/><path d="M-210-118 C-160-300 -40-460 214-556 C150-400 150-240 196-112 C60-150 -80-150 -210-118z" fill="{CR}"/><path d="M-228-108L226-566l8 9L-219-98z" fill="{NV}"/>
<path d="M232-70V-250h9V-76z" fill="{NV}"/></g>'''
def poster(font='Rub',sz=590,top=72):
    return f'''<div style="position:absolute;inset:0;background:{BL};overflow:hidden;font-family:Plex;color:{CR};direction:rtl">
<svg viewBox="0 0 1080 1440" style="position:absolute;inset:0;width:100%;height:100%"><circle cx="540" cy="830" r="372" fill="{OR}"/><rect y="1000" width="1080" height="440" fill="{BL}"/>{DHOW}{waves()}</svg>
<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center;font-family:{font};font-size:{sz}px;line-height:1;white-space:nowrap">سمر</div>
<div style="position:absolute;left:64px;right:64px;top:54px;display:flex;justify-content:space-between;font-size:27px;font-weight:600"><span>سوالف وقهوة على البحر</span><span>الخميس 14 يناير 2027</span></div></div>'''
