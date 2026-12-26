# Dashboard week 27 Dec – 2 Jan (to apply in nori-dash)

nori-dash was not attached to the 26 Dec weekly run (clone refused: the repo is not on this scheduled task), so the week plan and the 3 carousel drafts were NOT written to src/seed.json, last week's numbers were not read, and the banned-word list (src/rules.json) was not checked. Apply this as patch version "2026-12-26-weekly" (merge, delete nothing). Carousels are drafts with status "review": never add "schedule": true; NORI approves («جدول»). publish_at is UTC (18:30 Kuwait = 15:30Z). The 3 keyword files («لمعة»، «نيون»، «ستيكر») and the 7 reel keyword files are not made yet, and their auto-reply rules don't exist yet.

```json
{
 "version": "2026-12-26-weekly",
 "week_start": "2026-12-27",
 "posts": {
  "sun_a": {
   "kind": "reel",
   "title": "صورك من 6 عوالم",
   "status": "idea",
   "idea": "صورك من 6 عوالم · إنتاج كامل · الذكاء الاصطناعي بالتصميم · كلمة «سلسلة» · AI photos for one campaign come out each from a different world. One fixed style line at the end of every prompt + the first approved image as reference for the rest; change only the subject, light/colour/lens stay fixed. · الملف: 5 أسطر ستايل جاهزة (دافي، بارد، فخم، طبيعي، استوديو) تلصقها بآخر البرومبت، وخطوات رفع الصورة المرجع مع كل صورة بالجمناي.",
   "script": "reels/2026-12-27-a/plan.md"
  },
  "mon_a": {
   "kind": "reel",
   "title": "التدرّج طلع درج",
   "status": "idea",
   "idea": "التدرّج طلع درج · أخف: تفكيك على شاشة الفوتوشوب · تفكيك تصميم حقيقي · كلمة «تدرج» · Banding: a smooth gradient shows steps after upload. 1–2% noise with Monochromatic on breaks the straight steps. · الملف: إعدادات النويز بالضبط (الكمية، التوزيع، أحادي اللون)، ومتى تشتغل 16 بت، وطريقة التصدير اللي تحافظ على التدرج.",
   "script": "reels/2026-12-28-a/plan.md"
  },
  "tue_a": {
   "kind": "reel",
   "title": "الرمادي يوسّخ اللون",
   "status": "idea",
   "idea": "الرمادي يوسّخ اللون · أخف: تفكيك على شاشة الفوتوشوب · تفكيك تصميم حقيقي · كلمة «درجة» · Grey text dirties a coloured background, pure black is harsh. Take the text colour from the background itself: same hue, brightness 25% or less. · الملف: 12 خلفية ملونة (أصفر، برتقالي، أخضر، وردي فاتح، سماوي…)، ولكل وحدة كود الخلفية وكود درجة النص وكود السطر الثاني.",
   "script": "reels/2026-12-29-a/plan.md"
  },
  "wed_a": {
   "kind": "reel",
   "title": "الصورة صغيرة والبنر كبير",
   "status": "idea",
   "idea": "الصورة صغيرة والبنر كبير · إنتاج كامل · الذكاء الاصطناعي بالتصميم · كلمة «بنر» · Client sends a small photo for a big print. Image Size with Resample off shows the real resolution at the final size; AI upscale inside Photoshop; check faces and text at 100% because AI invents details. · الملف: جدول الدقة لكل مقاس (كرت، فلاير، بوستر، رول أب، بنر) والمسافة اللي ينشاف منها، وخطوات التكبير بالفوتوشوب، وشنو تفحص بعد التكبير.",
   "script": "reels/2026-12-30-a/plan.md"
  },
  "thu_a": {
   "kind": "reel",
   "title": "لا تنسخ المرجع",
   "status": "idea",
   "idea": "لا تنسخ المرجع · أخف: عفوي بالتلفون · شغل المصمم الحقيقي · كلمة «مرجع» · 3 references, one thing from each (colours, layout, feeling); close them while you design, open them only at the end. · الملف: جدول من صفحة وحدة تعبيه قبل لا تبدي: لكل مرجع الشي الوحيد اللي بتاخذه، والأشياء الممنوعة (الشعار، الكلام، الترتيب كامل)، ومثال معبّى.",
   "script": "reels/2026-12-31-a/plan.md"
  },
  "fri_a": {
   "kind": "reel",
   "title": "اطلب الملفات قبل لا تبدي",
   "status": "idea",
   "idea": "اطلب الملفات قبل لا تبدي · إنتاج كامل · شغل المصمم الحقيقي · كلمة «بداية» · Two days lost on a screenshot logo and guessed colours. One message before the first line: vector logo, colour codes, font name. · الملف: رسالة جاهزة تنسخها للعميل (بالكويتي، مؤدبة وقصيرة)، فيها 8 أشياء: اللوقو فكتور، أكواد الألوان، اسم الخط، الصور الأصلية، المقاسات، مكان النشر، الموعد، ومنو يعتمد.",
   "script": "reels/2027-01-01-a/plan.md"
  },
  "sat_a": {
   "kind": "reel",
   "title": "قسّم العنوان على الوقفة",
   "status": "idea",
   "idea": "قسّم العنوان على الوقفة · أخف: تفكيك على شاشة الفوتوشوب · تفكيك تصميم حقيقي · كلمة «وقفة» · Break a headline where you pause reading it aloud; never split a number from its unit or a preposition from its noun; every line must make sense alone. · الملف: 10 عناوين بوسترات (قبل الكسرة الغلط وبعدها)، وقائمة الكلمات اللي ما تنفصل عن بعض.",
   "script": "reels/2027-01-02-a/plan.md"
  },
  "tue_b": {
   "kind": "carousel",
   "title": "الذهبي طلع أصفر؟",
   "status": "review",
   "media": [
    "https://noridsgn.com/content/2026-12-29/thahabi-1.jpg",
    "https://noridsgn.com/content/2026-12-29/thahabi-2.jpg",
    "https://noridsgn.com/content/2026-12-29/thahabi-3.jpg",
    "https://noridsgn.com/content/2026-12-29/thahabi-4.jpg",
    "https://noridsgn.com/content/2026-12-29/thahabi-5.jpg"
   ],
   "caption": "علّق «لمعة» ويوصلك بالخاص ملف فيه 6 تدرجات ذهبي جاهزة للفوتوشوب، وطريقة تركيبها على أي كلمة 📩\n\nالذهبي طلع أصفر؟ اسحب ←\n• 3 درجات: غامق، وسط، فاتح، جنب بعض\n• يبي خلفية غامقة حوله\n• لمعة رفيعة حادة = معدن، وعريضة ناعمة = بلاستيك\n\nوين تستخدم الذهبي أكثر: لوقو، كرت، ولا بوست؟ قول بالتعليقات 👇🏻\nاحفظه للتصميم الذهبي الياي، وتابعنا للباقي.\n\nالميدالية لـ«عقيق»، براند وهمي سويناه للتوضيح.\n\n#تصميم #ألوان #تصميم_جرافيك #مصمم_جرافيك #فوتوشوب #graphicdesign",
   "publish_at": "2026-12-29T15:30:00Z",
   "keyword": "لمعة",
   "idea": "الذهبي طلع أصفر؟ · كاروسيل 5 سلايدات · الذهبي 3 درجات (غامق، وسط، فاتح)، يبي خلفية غامقة، لمعة رفيعة حادة = معدن · براند وهمي «عقيق» · كلمة «لمعة» · الملف: 6 تدرجات ذهبي جاهزة للفوتوشوب وطريقة تركيبها"
  },
  "thu_b": {
   "kind": "carousel",
   "title": "لوقوك نيون؟",
   "status": "review",
   "media": [
    "https://noridsgn.com/content/2026-12-31/neon-1.jpg",
    "https://noridsgn.com/content/2026-12-31/neon-2.jpg",
    "https://noridsgn.com/content/2026-12-31/neon-3.jpg",
    "https://noridsgn.com/content/2026-12-31/neon-4.jpg",
    "https://noridsgn.com/content/2026-12-31/neon-5.jpg"
   ],
   "caption": "علّق «نيون» ويوصلك بالخاص ملف فيه 6 فحوصات قبل ما ترسل لوقوك لمحل النيون، وطريقة تحويله لخط واحد 📩\n\nلوقوك نيون؟ اسحب ←\n• خط، مو تعبئة: النيون أنبوب واحد يمشي\n• وسّع الفراغات: الخطوط القريبة تصير بقعة ضو\n• بالنهار طافي: حط لوح غامق وراه\n\nلوقوك ينفع نيون مثل ما هو، ولا يبي تبسيط؟ قول بالتعليقات 👇🏻\nاحفظه قبل لافتة المحل الياية، وتابعنا للباقي.\n\n«سَهَر» براند وهمي سويناه للتوضيح.\n\n#تصميم #نيون #هوية_بصرية #مصمم_جرافيك #تصميم_جرافيك #neonsign",
   "publish_at": "2026-12-31T15:30:00Z",
   "keyword": "نيون",
   "idea": "لوقوك نيون؟ · كاروسيل 5 سلايدات · النيون خط مو تعبئة، وسّع الفراغات، لوح غامق للنهار · براند وهمي «سَهَر» · كلمة «نيون» · الملف: 6 فحوصات قبل ما ترسل لوقوك لمحل النيون"
  },
  "sat_b": {
   "kind": "carousel",
   "title": "ستيكرك ينقص غلط؟",
   "status": "review",
   "media": [
    "https://noridsgn.com/content/2027-01-02/stiker-1.jpg",
    "https://noridsgn.com/content/2027-01-02/stiker-2.jpg",
    "https://noridsgn.com/content/2027-01-02/stiker-3.jpg",
    "https://noridsgn.com/content/2027-01-02/stiker-4.jpg",
    "https://noridsgn.com/content/2027-01-02/stiker-5.jpg"
   ],
   "caption": "علّق «ستيكر» ويوصلك بالخاص ملف فيه قالب خط القص للفوتوشوب، و5 أخطاء ترجّع الستيكر من المطبعة 📩\n\nستيكرك ينقص غلط؟ اسحب ←\n• حد أبيض واحد يجمع كل القطع\n• لا شقوق ضيقة ولا أطراف رفيعة\n• خط القص بلير بروحه، بلون سبوت\n\nأي غلطة صارت لك مع ستيكر قبل؟ قول بالتعليقات 👇🏻\nاحفظه قبل طلبية الستيكر الياية، وتابعنا للباقي.\n\n«مُرّ» براند وهمي سويناه للتوضيح.\n\n#تصميم #ستيكر #طباعة #مصمم_جرافيك #تصميم_جرافيك #stickerdesign",
   "publish_at": "2027-01-02T15:30:00Z",
   "keyword": "ستيكر",
   "idea": "ستيكرك ينقص غلط؟ · كاروسيل 5 سلايدات · حد أبيض واحد يجمع القطع، لا شقوق ولا أطراف رفيعة، خط القص بلير بروحه · براند وهمي «مُرّ» · كلمة «ستيكر» · الملف: قالب خط القص و5 أخطاء"
  }
 }
}
```
