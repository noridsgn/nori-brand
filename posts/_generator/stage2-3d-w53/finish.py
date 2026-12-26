# archive the 3 carousels (nori-brand/posts), host the JPGs (nori-site/content), write the dashboard handoff
import shutil,os,json,glob,re,sys
G=os.path.dirname(os.path.abspath(__file__));B=os.path.abspath(G+'/../../..');S=os.path.abspath(B+'/../nori-site')
C=[('gold','2026-12-29','thahabi','tue_b','«الذهبي طلع أصفر؟»','لمعة',
'''علّق «لمعة» ويوصلك بالخاص ملف فيه 6 تدرجات ذهبي جاهزة للفوتوشوب، وطريقة تركيبها على أي كلمة 📩

الذهبي طلع أصفر؟ اسحب ←
• 3 درجات: غامق، وسط، فاتح، جنب بعض
• يبي خلفية غامقة حوله
• لمعة رفيعة حادة = معدن، وعريضة ناعمة = بلاستيك

وين تستخدم الذهبي أكثر: لوقو، كرت، ولا بوست؟ قول بالتعليقات 👇🏻
احفظه للتصميم الذهبي الياي، وتابعنا للباقي.

الميدالية لـ«عقيق»، براند وهمي سويناه للتوضيح.

#تصميم #ألوان #تصميم_جرافيك #مصمم_جرافيك #فوتوشوب #graphicdesign'''),
('neon','2026-12-31','neon','thu_b','«لوقوك نيون؟»','نيون',
'''علّق «نيون» ويوصلك بالخاص ملف فيه 6 فحوصات قبل ما ترسل لوقوك لمحل النيون، وطريقة تحويله لخط واحد 📩

لوقوك نيون؟ اسحب ←
• خط، مو تعبئة: النيون أنبوب واحد يمشي
• وسّع الفراغات: الخطوط القريبة تصير بقعة ضو
• بالنهار طافي: حط لوح غامق وراه

لوقوك ينفع نيون مثل ما هو، ولا يبي تبسيط؟ قول بالتعليقات 👇🏻
احفظه قبل لافتة المحل الياية، وتابعنا للباقي.

«سَهَر» براند وهمي سويناه للتوضيح.

#تصميم #نيون #هوية_بصرية #مصمم_جرافيك #تصميم_جرافيك #neonsign'''),
('st','2027-01-02','stiker','sat_b','«ستيكرك ينقص غلط؟»','ستيكر',
'''علّق «ستيكر» ويوصلك بالخاص ملف فيه قالب خط القص للفوتوشوب، و5 أخطاء ترجّع الستيكر من المطبعة 📩

ستيكرك ينقص غلط؟ اسحب ←
• حد أبيض واحد يجمع كل القطع
• لا شقوق ضيقة ولا أطراف رفيعة
• خط القص بلير بروحه، بلون سبوت

أي غلطة صارت لك مع ستيكر قبل؟ قول بالتعليقات 👇🏻
احفظه قبل طلبية الستيكر الياية، وتابعنا للباقي.

«مُرّ» براند وهمي سويناه للتوضيح.

#تصميم #ستيكر #طباعة #مصمم_جرافيك #تصميم_جرافيك #stickerdesign''')]
posts={}
for key,date,pid,slot,title,kw,cap in C:
    d=f'{B}/posts/{date}/{pid}';os.makedirs(d,exist_ok=True);sd=f'{S}/content/{date}';os.makedirs(sd,exist_ok=True)
    for i in range(1,6):
        for ext in('png','jpg','html'):shutil.copy(f'{G}/out/{key}/{i}.{ext}',f'{d}/{i}.{ext}')
        shutil.copy(f'{G}/out/{key}/{i}_bg.jpg',f'{d}/{i}_bg.jpg')
        t=f'{sd}/{pid}-{i}.jpg'
        if os.path.exists(t):t=f'{sd}/{pid}-v2-{i}.jpg'
        shutil.copy(f'{G}/out/{key}/{i}.jpg',t)
    open(f'{d}/caption.md','w').write(cap+'\n')
    shutil.copy(f'{G}/sl_{key}.py',f'{d}/slides-source.py')
    pre=f'https://noridsgn.com/content/{date}/{pid}'
    posts[slot]=dict(kind='carousel',title=title.strip('«»'),status='review',media=[f'{pre}-{i}.jpg' for i in range(1,6)],caption=cap,publish_at=f'{date}T15:30:00Z',keyword=kw)
json.dump(posts,open(f'{G}/posts.json','w'),ensure_ascii=False,indent=1)
print('ok',list(posts))
