from pdf import *
J={k:rd(f'f/jar_{k}.png') for k in('front','side','back','hero','top')};J['side']=U(np.clip(F(J['side'])*1.55,0,1)**.86);J['top']=U(np.clip(F(J['top'])*1.25,0,1)**.92)
from dia import dia
p=lambda k:place(J[k],.66,170,-410)[0]
def pg(n,k,h,eng,rows,ang,eng2=None):
    i=glass(p(k),80,120,250,250,48,tint=.0 if k=='front' else .1,dark=.55 if k=='front' else 0)
    return page(n,i,h,'',rows)+f'<div style="position:absolute;left:0;top:0">{dia(80,120,250,250,ang).replace(chr(34)+"r"+chr(34),chr(34)+"r"+n+chr(34)).replace("#r)","#r"+n+")").replace(chr(34)+"c"+chr(34),chr(34)+"c"+n+chr(34)).replace("#c)","#c"+n+")")}</div><div class=x style="top:1108px;background:#F4F1EA;border-radius:26px;padding:20px 34px;text-align:center"><span class=en style="display:block;color:#0C0C0E;font-size:31px;line-height:1.4">{eng}</span></div>'
W1,W2,W3='متى','بالبيت','انتبه'
make('out/pdf/دليل-إضاءة-المنتج.pdf','دليل إضاءة المنتج',[
 cover('l0',grad(place(J['hero'],1.06,0,130)[0],.97,600,.8,300)[:1350],'5 إضاءات<br><b>ترفع منتجك</b>','مكان اللمبة، ومتى تستخدمها، وجملة جاهزة للذكاء الاصطناعي.'),
 pg('l1','side','من الجنب: <b>الشكل</b>','product photo, single side light from the left, dark background, soft shadow falloff',[(W1,'الساعات، العلب، والجلد.'),(W2,'حط المنتج جنب دريشة، وسكّر باقي الأنوار.'),(W3,'الجهة الثانية سودا وايد؟ حط ورقة بيضا مقابل النور.')],180),
 pg('l2','back','من ورا: <b>اللون</b>','product photo, backlit, warm glow behind, rim light on the edges, dark background',[(W1,'العسل، العصير، والعطور.'),(W2,'لمبة ورا المنتج، وقدامها ورقة كلك تنعّم النور.'),(W3,'الملصق يظلم. عطه نور خفيف من قدام.')],90),
 pg('l3','top','من فوق: <b>الفخامة</b>','product photo, overhead softbox, dramatic dark background, gentle front fill',[(W1,'القهوة، الحلويات، والعلب الفخمة.'),(W2,'لمبة فوق المنتج، وتحتها ورقة كلك.'),(W3,'الغطا يسوي ظل. ارجع باللمبة شوي لورا.')],None),
 pg('l4','hero','ورا وجنب: <b>الاثنين</b>','product photo, warm backlight plus soft left key light, glossy dark surface, premium look',[(W1,'صورة الغلاف والإعلان الرئيسي.'),(W2,'لمبة ورا المنتج، ودريشة من الجنب.'),(W3,'خل وحدة أقوى من الثانية، لا يتساوون.')],60),
 pg('l5','front','من قدام: <b>للمتجر بس</b>','product photo, soft even front lighting, plain light grey background, accurate colors',[(W1,'صور المتجر، لما تبي اللون واضح وبس.'),(W2,'نور ناعم وكبير، مو فلاش التلفون.'),(W3,'لا تستخدمها للإعلان. تمسح الظل والشكل.')],-62),
 check('قبل لا <b>تصور</b>',['طفي كل الأنوار، وشغل وحدة بس. بعدها زيد.','امسح المنتج من الغبار والبصمات.','حرّك اللمبة، مو الكاميرا، وشوف شنو يتغير.','بالذكاء الاصطناعي: اكتب المنتج أول، بعدها جملة الإضاءة.','راجع الملصق بالصورة المولدة. يمكن يتغير كلامه.'])])
