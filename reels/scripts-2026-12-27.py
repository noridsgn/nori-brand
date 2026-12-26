# Week 27 Dec 2026 – 2 Jan 2027: reel plans (reels/<date>-a/plan.md) + «سكربتات الأسبوع» page (reels/scripts-2026-12-27.html)
# One source for both. Run: python3 reels/scripts-2026-12-27.py  (from the repo root)
import re,os,html
SUF='cinematic photo, vertical 9:16, dark moody black background, desaturated monochrome with a single warm gold accent light (#E6B84C), high contrast, soft film grain, minimal composition, no text, no letters, no logos, no people'
# line = (block, text, mark, on-screen English or '')   mark: s=⏸ ss=⏸⏸ f=⏩ ''
R=[
dict(id='sun',date='2026-12-27',day='الأحد 27',title='صورك من 6 عوالم',kw='سلسلة',kind='full',kind_ar='إنتاج كامل',pillar='الذكاء الاصطناعي بالتصميم',
 score=(21,20,15,14,9),why='Situation every AI user meets; the fix is one simple rule; file is a ready tool.',
 hooks=[('موقف يصير لك','تطلب 6 صور من الذكاء الاصطناعي لحملة وحدة… وكل صورة تطلع من عالم.'),('أمر مباشر','لا تكتب برومبت جديد لكل صورة بالحملة.'),('النتيجة قدامك','6 صور… وكأن مصور واحد صوّرها.')],
 pick='الأول: موقف يعرفه أي واحد جرّب الذكاء الاصطناعي، والمشكلة تبين بأول فريم (6 صور ما تشبه بعض).',
 screen='6 صور… 6 عوالم',
 L=[('الهوك','تطلب **6 صور** من الذكاء الاصطناعي لحملة وحدة…','s',''),('الهوك','وكل صورة تطلع من **عالم**.','ss',''),
    ('التمهيد','وحدة دافية، وحدة باردة، وحدة كرتون.','f',''),
    ('المعلومة','الحل مو برومبت أطول. الحل **سطر ستايل** ثابت، تلصقه بآخر كل برومبت.','','Style line'),
    ('التشويق','بس السطر بروحه ما يكفي… فيه صورة وحدة تمسك الباقي.','s',''),
    ('المعلومة','اعتمد **أول صورة**، وارفعها مرجع مع كل صورة بعدها.','f','Reference image'),
    ('التشويق','والقاعدة اللي تخلي 6 صور تبين حملة وحدة:','s',''),
    ('الخلاصة','غيّر **الموضوع** بس: المنتج، المكان، الحركة.','',''),('الخلاصة','والضو والألوان والعدسة… **ثابتة**.','ss',''),
    ('الختام','علّق «**سلسلة**» ويوصلك بالخاص 5 أسطر ستايل جاهزة، وطريقة رفع الصورة المرجع.','','')],
 file='5 أسطر ستايل جاهزة (دافي، بارد، فخم، طبيعي، استوديو) تلصقها بآخر البرومبت، وخطوات رفع الصورة المرجع مع كل صورة بالجمناي.',
 gem=['six glossy photo prints spread on a dark table, each print lit in a different colour temperature, one print catching the gold light',
      'one photo print floating alone in darkness, cracked into a different world, warm light on one half and cold on the other',
      'three objects on three plinths under three different lights, warm, cold and flat, side by side in a dark studio',
      'a single thin gold light line running across a row of identical dark photo frames',
      'a stack of photo prints held together by one heavy brass clip, the top print lit',
      'one photo print pinned on a dark wall with a gold pin, thin threads running from it to empty frames',
      'a row of six dark frames slowly aligning on one shelf',
      'the same coffee cup photographed three times, on a desk, on a window sill and in a hand-free stand, identical lighting',
      'a vintage camera lens on a dark table with a locked dial, gold rim light',
      'an empty comment box made of frosted light, waiting, gold glow behind'],
 motion=[('6 صور','6 كروت زجاج تنفتح مثل المروحة'),('عالم','كل كرت يتلوّن بلون غير (دافي، بارد، كرتون)'),('سطر ستايل','خط ذهبي ينزلق تحت الكروت، وكلها تتعدل لنفس الدرجة'),('أول صورة','الكرت الأول يرتفع، ويطلع منه خيط ذهبي لكل كرت بعده'),('الموضوع','محتوى الكرت يتبدل (منتج، مكان، حركة) والإطار ثابت'),('ثابتة','قرص الضو يدور وينقفل بطقة'),('سلسلة','خانة التعليق تنكتب «سلسلة»، والـ«ن» الزجاجية تحتها')],
 cover='الخلفية: صورة السطر 1 (6 صور بإضاءات مختلفة). العدسة تكبّر صورتين جنب بعض، وحدة دافية ووحدة باردة، ويبين الفرق. العنوان: «صورك من **6 عوالم**». السطر الرمادي: «سطر واحد يخليها حملة وحدة». الـ«ن»: محتارة، عين أكبر من الثانية.',
 cap='علّق «سلسلة» ويوصلك بالخاص 5 أسطر ستايل جاهزة، وطريقة رفع الصورة المرجع 📩\n\n6 صور بالذكاء الاصطناعي لحملة وحدة… وكل وحدة من عالم؟\nسطر ستايل ثابت بآخر كل برومبت، وأول صورة مرجع للباقي. غيّر الموضوع بس.\n\n#تصميم #ذكاء_اصطناعي #تصميم_جرافيك #مصمم_جرافيك #برومبت'),
dict(id='mon',date='2026-12-28',day='الإثنين 28',title='التدرّج طلع درج',kw='تدرج',kind='light',kind_ar='أخف: تفكيك على شاشة الفوتوشوب',pillar='تفكيك تصميم حقيقي',
 score=(20,19,14,14,9),why='Visible problem in frame 1, a 10-second fix designers keep.',
 hooks=[('النتيجة قدامك','تدرّج ناعم بالفوتوشوب… ينزل إنستغرام ويصير درج.'),('سؤال عن شغله','ليش خلفيتك فيها خطوط ما رسمتها؟'),('رقم','2 بالمية… تنقذ أي تدرّج.')],
 pick='الأول: الدرج يبين بالفريم، وما يحتاج شرح.',
 screen='تدرّج ← درج',
 L=[('الهوك','تدرّج ناعم بالفوتوشوب…','s',''),('الهوك','ينزل إنستغرام ويصير **درج**.','ss',''),
    ('التمهيد','خطوط واضحة بنص الخلفية، كأن اللون ينقطع.','f','Banding'),
    ('المعلومة','السبب: درجات اللون ما تكفي المسافة، والضغط **يكبّر** الفرق.','',''),
    ('التشويق','والحل مو تدرّج جديد… الحل طبقة صغيرة فوقه.','s',''),
    ('المعلومة','حط **نويز** خفيف، 1 لين 2 بالمية، فوق التدرج.','f','Filter › Noise › Add Noise · 1–2%'),
    ('التشويق','بس فيه خيار واحد، لو نسيته يطلع النويز ملوّن:','s',''),
    ('الخلاصة','فعّل «**أحادي اللون**».','','Monochromatic'),('الخلاصة','النويز يكسر الخطوط المستقيمة، فالعين تشوف التدرج **ناعم**.','ss',''),
    ('الختام','علّق «**تدرج**» ويوصلك بالخاص إعدادات النويز بالضبط، وطريقة التصدير اللي تحافظ على التدرج.','','')],
 file='إعدادات النويز بالضبط (الكمية، التوزيع، أحادي اللون)، ومتى تشتغل 16 بت، وطريقة التصدير اللي تحافظ على التدرج.',
 screen_plan='تسجيل شاشة الفوتوشوب: خلفية تدرّج كحلي لذهبي 1080×1440 ← سكرين شوت من إنستغرام مكبّر 300% (الدرج يبين) ← Filter › Noise › Add Noise بـ 1.5% وأحادي اللون ← قبل/بعد بنفس التكبير. الشاشة تكبر على الخطوط وقت كلمة «درج».',
 cover='صورة التدرّج مكبرة والخطوط باينة. العدسة على نص التدرج: داخلها ناعم (بعد النويز) وبرّاها درج. العنوان: «التدرّج طلع **درج**». الرمادي: «2 بالمية تصلحه». الـ«ن»: تغمض عين.',
 cap='علّق «تدرج» ويوصلك بالخاص إعدادات النويز بالضبط، وطريقة التصدير اللي تحافظ على التدرج 📩\n\nتدرّجك ناعم بالفوتوشوب… وينزل إنستغرام درج؟\nنويز خفيف 1–2% وأحادي اللون، والخطوط تختفي.\n\n#تصميم #فوتوشوب #تصميم_جرافيك #مصمم_جرافيك #photoshop'),
dict(id='tue',date='2026-12-29',day='الثلاثاء 29',title='الرمادي يوسّخ اللون',kw='درجة',kind='light',kind_ar='أخف: تفكيك على شاشة الفوتوشوب',pillar='تفكيك تصميم حقيقي',
 score=(21,19,14,13,9),why='Surprising claim with a before/after any designer can check on his own file.',
 hooks=[('ادعاء مفاجئ','النص الرمادي… يوسّخ أي خلفية ملونة.'),('سؤال عن شغله','ليش بوستك الأصفر يبين وسخ؟'),('البديل','لا تكتب بالأسود على خلفية ملونة.')],
 pick='الأول: ادعاء يوقف المصمم لأنه يستخدم الرمادي كل يوم. الثالث قريب من نوع هوك ريل الإثنين.',
 screen='الرمادي = غبار',
 L=[('الهوك','النص الرمادي…','s',''),('الهوك','**يوسّخ** أي خلفية ملونة.','ss',''),
    ('التمهيد','رمادي على أصفر يطلع كأنه غبار، والأسود الصافي قاسي.','f',''),
    ('المعلومة','الحل: خذ لون النص **من الخلفية نفسها**، بس أغمق وايد.','','Eyedropper'),
    ('التشويق','بس كم أغمق؟ فيه طريقة تمشي على كل الألوان.','s',''),
    ('المعلومة','بنافذة الألوان: خل اللون نفسه، ونزّل السطوع لين **الربع** أو أقل.','f','H = same · B ≤ 25%'),
    ('التشويق','وليش هالطريقة تطلع أفخم من الأسود؟','s',''),
    ('الخلاصة','لأن النص والخلفية صاروا **عائلة وحدة**، والعين ما تحس بشي دخيل.','ss',''),
    ('الختام','علّق «**درجة**» ويوصلك بالخاص 12 خلفية ملونة، مع درجة النص الصح لكل وحدة بالكود.','','')],
 file='12 خلفية ملونة (أصفر، برتقالي، أخضر، وردي فاتح، سماوي…)، ولكل وحدة كود الخلفية وكود درجة النص وكود السطر الثاني.',
 screen_plan='تسجيل شاشة الفوتوشوب: بوست أصفر لبراند وهمي («براند وهمي سويته للتوضيح») فيه عنوان رمادي ← نفس العنوان بالأسود ← القطارة على الأصفر ← نافذة الألوان: H ثابت وB ينزل لين 22% ← قبل/بعد جنب بعض. نفس الشي على خلفية سماوية بسرعة.',
 cover='بوست أصفر: نصه الأيمن رمادي (وسخ) والأيسر بدرجة من الأصفر. العدسة على الحد بينهم. العنوان: «الرمادي **يوسّخ** اللون». الرمادي: «خذ لون النص من الخلفية». الـ«ن»: تنفخ غبار.',
 cap='علّق «درجة» ويوصلك بالخاص 12 خلفية ملونة مع درجة النص الصح لكل وحدة 📩\n\nالرمادي على الأصفر غبار، والأسود قاسي.\nخذ لون النص من الخلفية نفسها: نفس اللون، والسطوع ربع أو أقل.\n\n#تصميم #ألوان #تصميم_جرافيك #مصمم_جرافيك #typography'),
dict(id='wed',date='2026-12-30',day='الأربعاء 30',title='الصورة صغيرة والبنر كبير',kw='بنر',kind='full',kind_ar='إنتاج كامل',pillar='الذكاء الاصطناعي بالتصميم',
 score=(22,20,17,14,9),why='Client quote every designer has heard; real money risk (reprint); AI with an honest limit.',
 hooks=[('كلام العميل بالحرف','«ما عندي غير هالصورة»… والصورة 800 بكسل، والبنر مترين.'),('تكلفة','بنر مترين طلع من المطبعة مبكسل… وانت اللي تنلام.'),('سؤال عن شغله','تعرف دقة صورتك على مقاس البنر؟')],
 pick='الأول: جملة العميل نفسها توقف المصمم، والأرقام تبين المشكلة بثانية.',
 screen='800 بكسل ← بنر مترين',
 L=[('الهوك','«ما عندي غير هالصورة»…','s',''),('الهوك','والصورة **800 بكسل**، والبنر مترين.','ss',''),
    ('التمهيد','لو كبّرتها عادي، تطلع من المطبعة **مبكسلة**… وانت اللي تنلام.','f',''),
    ('المعلومة','أول شي: افتح حجم الصورة، شيل صح إعادة التشكيل، وشوف الدقة على **المقاس الحقيقي**.','','Image Size · Resample ☐'),
    ('التشويق','وإذا طلعت قليلة؟ فيه حل… بس له شرط.','s',''),
    ('المعلومة','كبّرها بالذكاء الاصطناعي من **داخل الفوتوشوب**.','f','Super Zoom · Generative Upscale'),
    ('التشويق','والشرط اللي يفرق بين بنر نظيف وبنر فاضح:','s',''),
    ('الخلاصة','قرّب **100%** على الوجوه والكلام. الذكاء الاصطناعي يخترع تفاصيل، وانت تصلّحها قبل لا تسلّم.','ss',''),
    ('الختام','علّق «**بنر**» ويوصلك بالخاص جدول الدقة لكل مقاس من الكرت للبنر، وخطوات التكبير.','','')],
 file='جدول الدقة لكل مقاس (كرت، فلاير، بوستر، رول أب، بنر) والمسافة اللي ينشاف منها، وخطوات التكبير بالفوتوشوب، وشنو تفحص بعد التكبير.',
 gem=['a single small glowing photo print in the middle of a huge dark empty billboard frame',
      'a giant billboard frame at night, empty, lit by one gold lamp from below',
      'extreme close-up of a large printed banner where the image breaks into visible square pixels, gold light grazing it',
      'an old print loupe resting on a dark desk next to a measuring tape, gold rim light',
      'a closed vault door with a small gold keyhole glowing',
      'a small photo print slowly growing inside a dark frame, edges sharp, gold light sweep',
      'a magnifying glass hovering over a printed photo, the lens edge catching gold light',
      'close-up of large printed shapes under a print loupe, one half blurred and blocky, the other half crisp, gold rim light',
      'a rolled banner tube standing on a dark floor, gold light from the side',
      'an empty comment box made of frosted light, waiting, gold glow behind'],
 motion=[('800 بكسل','مربع صغير بالنص والرقم يعد لين 800'),('مبكسلة','البنر يكبر وتتفكك الصورة لمربعات'),('المقاس الحقيقي','مسطرة ذهبية تنسحب على عرض البنر، والدقة تطلع تحتها'),('داخل الفوتوشوب','الصورة تكبر بنعومة، والمربعات تذوب'),('100%','عدسة زجاج حقيقي تنزل على الوجه وتكسر اللي تحتها'),('بنر','خانة التعليق تنكتب «بنر»، والـ«ن» الزجاجية تحتها')],
 cover='الخلفية: صورة السطر 3 (بنر مكسّر بكسلات). العدسة بالنص: داخلها الصورة نظيفة، وبرّاها مربعات. العنوان: «الصورة صغيرة… و**البنر** كبير». الرمادي: «قبل لا تكبّرها، اعرف هالشي». الـ«ن»: عيونها مكبّرة ورا العدسة.',
 cap='علّق «بنر» ويوصلك بالخاص جدول الدقة لكل مقاس من الكرت للبنر، وخطوات التكبير 📩\n\n«ما عندي غير هالصورة»… والبنر مترين.\nشوف الدقة على المقاس الحقيقي، كبّرها بالذكاء الاصطناعي، وقرّب 100% قبل لا تسلّم.\n\n#تصميم #طباعة #ذكاء_اصطناعي #مصمم_جرافيك #فوتوشوب'),
dict(id='thu',date='2026-12-31',day='الخميس 31',title='لا تنسخ المرجع',kw='مرجع',kind='light',kind_ar='أخف: عفوي بالتلفون',pillar='شغل المصمم الحقيقي',
 score=(19,18,15,13,9),why='Everyday habit, honest talk; weaker visual hook, so the number hook carries it.',
 hooks=[('رقم','3 صور مرجع… تطلع منها تصميم ما يشبه ولا وحدة.'),('تكلفة','العميل لقى التصميم الأصلي بثانية… لأنك نسخته.'),('أمر مباشر','سكّر بنترست وانت تصمم.')],
 pick='الأول: الرقم يوعد بطريقة واضحة، ونوعه ما تكرر هالأسبوع.',
 screen='3 مراجع ← تصميم لك',
 L=[('الهوك','**3 صور** مرجع…','s',''),('الهوك','تطلع منها تصميم ما يشبه ولا وحدة.','ss',''),
    ('التمهيد','لما تاخذ من مرجع واحد، شغلك يطلع نسخة… والناس تعرفها.','f',''),
    ('المعلومة','من كل مرجع خذ **شي واحد بس**: من الأولى الألوان، ومن الثانية التوزيع.','',''),
    ('التشويق','والثالثة؟ منها تاخذ أهم شي.','s',''),
    ('المعلومة','من الثالثة خذ **الإحساس**: هادي، قوي، ناعم.','f',''),
    ('التشويق','وبعدها حركة وحدة تخلي التصميم لك:','s',''),
    ('الخلاصة','**سكّر** المراجع وانت تصمم، وافتحها بس بالآخر تتأكد.','ss',''),
    ('الختام','علّق «**مرجع**» ويوصلك بالخاص جدول تعبيه لكل مرجع: شنو تاخذ، وشنو ممنوع تاخذ.','','')],
 file='جدول من صفحة وحدة تعبيه قبل لا تبدي: لكل مرجع الشي الوحيد اللي بتاخذه، والأشياء الممنوعة (الشعار، الكلام، الترتيب كامل)، ومثال معبّى.',
 screen_plan='«عفوي» (قاعدة 6 نوفمبر E): نوري يصور بالتلفون إيده والشاشة، بدون ويهه، بدون مونتاج ونص على الشاشة. ياخذ الهوك و3 نقاط بس: (1) من كل مرجع شي واحد: ألوان، توزيع، إحساس. (2) مرجع واحد = نسخة. (3) سكّر المراجع وانت تصمم. ويختم بكلمة «مرجع».',
 cover='3 صور مرجع على الطاولة، والعدسة على التصميم الجديد بالنص. العنوان: «لا **تنسخ** المرجع». الرمادي: «خذ شي واحد من كل صورة». الـ«ن»: تغمز.',
 cap='علّق «مرجع» ويوصلك بالخاص جدول تعبيه لكل مرجع: شنو تاخذ، وشنو ممنوع تاخذ 📩\n\n3 مراجع، ومن كل واحد شي واحد بس: الألوان، التوزيع، الإحساس. وسكّرها وانت تصمم.\n\n#تصميم #مصمم_جرافيك #تصميم_جرافيك #إلهام #designer'),
dict(id='fri',date='2027-01-01',day='الجمعة 1',title='اطلب الملفات قبل لا تبدي',kw='بداية',kind='full',kind_ar='إنتاج كامل',pillar='شغل المصمم الحقيقي',
 score=(22,20,17,14,9),why='Painful real moment (two days lost); the file is a copy-paste message, very sendable.',
 hooks=[('تكلفة','يومين شغل… وبالآخر العميل يقول: «هذا مو لوقونا».'),('كلام العميل بالحرف','«هذا مو لوقونا»… بعد يومين شغل.'),('سؤال عن شغله','أول رسالة ترسلها للعميل شنو فيها؟')],
 pick='الأول: يبدي بالخسارة (يومين) وبعدها جملة العميل. نوع «كلام العميل» استخدمناه الأربعاء.',
 screen='يومين شغل… «مو لوقونا»',
 L=[('الهوك','يومين شغل…','s',''),('الهوك','وبالآخر العميل يقول: «هذا **مو لوقونا**».','ss',''),
    ('التمهيد','لأنك صممت على لوقو من سكرين شوت، وخط قريب من خطهم، ولون بالعين.','f',''),
    ('المعلومة','الحل: قبل أول خط، أرسل للعميل **رسالة وحدة** فيها كل اللي تحتاجه.','',''),
    ('التشويق','وأهم شي بالرسالة؟ الشي اللي العميل ما يدري إنه عنده:','s',''),
    ('المعلومة','اللوقو **فكتور**، مو صورة من الواتساب.','f','SVG · AI · PDF'),
    ('التشويق','والثاني يوفر عليك نص التعديلات:','s',''),
    ('الخلاصة','أكواد **الألوان**، واسم **الخط**. بدونها تخمّن، والتخمين يرجع لك تعديلات.','ss',''),
    ('الختام','علّق «**بداية**» ويوصلك بالخاص رسالة جاهزة تنسخها للعميل، فيها 8 أشياء تطلبها قبل لا تبدي.','','')],
 file='رسالة جاهزة تنسخها للعميل (بالكويتي، مؤدبة وقصيرة)، فيها 8 أشياء: اللوقو فكتور، أكواد الألوان، اسم الخط، الصور الأصلية، المقاسات، مكان النشر، الموعد، ومنو يعتمد.',
 gem=['an hourglass on a dark desk, sand almost finished, gold light',
      'a crumpled printout thrown on a dark desk next to a closed laptop, gold rim light',
      'a phone screenshot photo printed and pinned, blurry and low quality, on a dark wall',
      'a single sealed envelope on a dark table under one gold spotlight',
      'an open drawer in the dark with one glowing folder inside',
      'a perfectly sharp geometric shape cut from black paper next to a blurry jpeg print of the same shape',
      'a paint swatch fan half open on a dark table, one swatch catching gold light',
      'metal type letters in a wooden tray, gold light on one letter block',
      'a tidy dark desk with a checklist card and a pen, gold light, calm',
      'an empty comment box made of frosted light, waiting, gold glow behind'],
 motion=[('يومين','ساعة رملية تنقلب وتخلص'),('مو لوقونا','اللوقو يتشقق ويطيح'),('رسالة وحدة','فقاعة رسالة زجاج تطير وتنفتح، وتطلع منها خانات'),('فكتور','صورة مبكسلة تتحول لخطوط نظيفة بنقاط تحكم'),('الألوان','3 دواير ألوان تطلع ويتكتب تحتها كود'),('الخط','حرف كبير يتركب قطعة قطعة'),('بداية','خانة التعليق تنكتب «بداية»، والـ«ن» الزجاجية تحتها')],
 cover='الخلفية: صورة السطر 1 (الساعة الرملية). العدسة على لوقو مبكسل: داخلها نظيف فكتور. العنوان: «اطلب **الملفات** قبل لا تبدي». الرمادي: «رسالة وحدة توفر عليك يومين». الـ«ن»: ترفع حاجب.',
 cap='علّق «بداية» ويوصلك بالخاص رسالة جاهزة تنسخها للعميل، فيها 8 أشياء تطلبها قبل لا تبدي 📩\n\nيومين شغل… و«هذا مو لوقونا».\nقبل أول خط: اللوقو فكتور، أكواد الألوان، واسم الخط.\n\n#تصميم #مصمم_جرافيك #تصميم_جرافيك #فريلانسر #هوية_بصرية'),
dict(id='sat',date='2027-01-02',day='السبت 2',title='قسّم العنوان على الوقفة',kw='وقفة',kind='light',kind_ar='أخف: تفكيك على شاشة الفوتوشوب',pillar='تفكيك تصميم حقيقي',
 score=(19,19,13,14,9),why='Question hook with a test anyone can do aloud; quieter topic, high save value.',
 hooks=[('سؤال عن شغله','عنوانك ينقرا صح… ولا ينقرا بالغلط؟'),('النتيجة قدامك','نفس الكلمات… بس الكسرة غيّرت المعنى.'),('أمر مباشر','اقرا عنوانك بصوت عالي قبل لا تعتمده.')],
 pick='الأول: سؤال عن شغله هو، ونوعه ما تكرر هالأسبوع.',
 screen='ينقرا صح… ولا بالغلط؟',
 L=[('الهوك','عنوانك ينقرا صح…','s',''),('الهوك','ولا ينقرا **بالغلط**؟','ss',''),
    ('التمهيد','«ورشة تصميم» بسطر، و«الشعارات للمبتدئين» بسطر… العين توقف بنص المعنى.','f',''),
    ('المعلومة','القاعدة: اقرا العنوان **بصوت عالي**. وين ما توقف، هني ينكسر السطر.','',''),
    ('التشويق','بس فيه كلمات لو فرّقتها، يضيع المعنى كله:','s',''),
    ('المعلومة','الرقم ووحدته، وحرف الجر واللي بعده. **لا تفرّقهم**.','f',''),
    ('التشويق','وآخر فحص قبل لا تعتمد العنوان:','s',''),
    ('الخلاصة','اقرا كل سطر **بروحه**. لازم يعطيك معنى، حتى لو ما كملت.','ss',''),
    ('الختام','علّق «**وقفة**» ويوصلك بالخاص 10 عناوين قبل وبعد، تتمرن عليها.','','')],
 file='10 عناوين بوسترات (قبل الكسرة الغلط وبعدها)، وقائمة الكلمات اللي ما تنفصل عن بعض.',
 screen_plan='تسجيل شاشة الفوتوشوب: بوستر ورشة لبراند وهمي («براند وهمي سويته للتوضيح») عنوانه «ورشة تصميم / الشعارات للمبتدئين» ← نوري يكسر السطر بعد «الشعارات» ← مثالين سريعين: «3 / أيام» و«من / الصبح» يتصلحون ← آخر لقطة: كل سطر لحاله بالتوالي.',
 cover='بوستر الورشة، والعدسة على مكان الكسرة. العنوان: «قسّم العنوان على **الوقفة**». الرمادي: «اقراه بصوت عالي». الـ«ن»: تحط إيدها على أذنها.',
 cap='علّق «وقفة» ويوصلك بالخاص 10 عناوين قبل وبعد تتمرن عليها 📩\n\nاقرا عنوانك بصوت عالي: وين ما توقف، هني ينكسر السطر. والرقم ما ينفصل عن وحدته.\n\n#تصميم #تايبوغرافي #تصميم_جرافيك #مصمم_جرافيك #خط_عربي'),
]
STORIES=['الأحد: تصويت «تستخدم الذكاء الاصطناعي بصور شغلك؟» آي / لا',
'الإثنين: كواليس: تدرّج قبل وبعد النويز مكبّر، «تشوفون الفرق؟»',
'الثلاثاء: سؤال «أي لون خلفية يتعبك تلقى له لون نص؟»',
'الأربعاء: تصويت «العميل أرسل صورة صغيرة للبنر: تكبّرها ولا تطلب غيرها؟»',
'الخميس: سؤال «من وين تجيب مراجعك؟»',
'الجمعة: كواليس: أول رسالة يرسلها نوري للعميل قبل لا يبدي (الأسماء مخفية)',
'السبت: اختبار: عنوان مقسوم غلط، «وين تكسر السطر؟» خيارين']
M={'s':'⏸','ss':'⏸⏸','f':'⏩','':''}
def words(r):return sum(len(re.sub(r'[*«»…،.:؟]',' ',t).split()) for _,t,_,_ in r['L'])
def plan(r):
    sc=sum(r['score']);h,w,se,sa,c=r['score'];o=[f"# Reel · {r['date']} · {r['title']}  ({'full production (daily reel method)' if r['kind']=='full' else r['kind_ar']} · {r['pillar']})\n",
      f"> **Score: {sc} / 100** · hook {h}/25 · watch time {w}/25 · sends {se}/20 · saves {sa}/15 · call to action {c}/10 · {r['why']}",
      "> nori-dash scoring/rubric.md was not reachable in this run (repo not attached): scored on the earlier rubric categories. Re-check with the real rubric.",
      f"> Comment keyword «{r['kw']}» · the dashboard auto-reply rule and the file must exist before publishing.\n","## Idea",r['ideas_line'] if 'ideas_line' in r else '',"\n## 3 hooks (3 types)"]
    o+=[f"- **{a}:** {b}" for a,b in r['hooks']];o+=[f"\n**Picked:** {r['pick']}\n",f"**On-screen hook (frame 1):** {r['screen']}\n","## Script (reel 8 blocks) · one numbered line = one cut · ⏸ short · ⏸⏸ one second · ⏩ fast · **bold** = stress\n"]
    last=None
    for i,(b,t,m,en) in enumerate(r['L'],1):
        if b!=last:o.append(f"**({b})**");last=b
        o.append(f"{i}. {t} {M[m]}".rstrip())
        if en:o.append(f"   - on screen: `{en}`")
    o.append("\n## Clean voice-over (for recording)")
    o+=[f"{i}. {re.sub(r'[*]','',t)}" for i,(b,t,m,en) in enumerate(r['L'],1)]
    n=words(r);o.append(f"\n≈ {round(n/2.45)} s ({n} words).\n")
    o.append(f"## File (keyword «{r['kw']}»)\n{r['file']}\n")
    if r['kind']=='full':
        o.append("## Gemini prompts (one per line, NORI generates and sends them numbered)\nShared style suffix (from «دليل-نوري.md») is already at the end of each.\n")
        for i,g in enumerate(r['gem'],1):o.append(f"**{i}.**\n```\n{g}, {SUF}\n```")
        o.append("\n## 3D motion on key words (the hero; photos are only the backdrop)")
        o+=[f"- «{k}»: {v}" for k,v in r['motion']]
        o.append("- Real refractive glass on the cards and the lens; smooth overlapping transitions; white/gold word-timed captions; dark text inside light boxes; ending: comment box + gold «متابعة +» + glass «ن» centred at x≈540.")
    else:
        o.append("## What is on screen\n"+r['screen_plan'])
    o.append("\n## Cover («العدسة», designed separately, never a frame)\n"+r['cover']+"\nText right on one 96 px margin: «نوري | NORI» in gold + small line, the two-tone title, one grey line. Everything straight, inside the middle 3:4.")
    o.append("\n## Caption (one call to action)\n```\n"+r['cap']+"\n```\n")
    return '\n'.join(o)
IDEA={'sun':'AI photos for one campaign come out each from a different world. One fixed style line at the end of every prompt + the first approved image as reference for the rest; change only the subject, light/colour/lens stay fixed.',
'mon':'Banding: a smooth gradient shows steps after upload. 1–2% noise with Monochromatic on breaks the straight steps.',
'tue':'Grey text dirties a coloured background, pure black is harsh. Take the text colour from the background itself: same hue, brightness 25% or less.',
'wed':'Client sends a small photo for a big print. Image Size with Resample off shows the real resolution at the final size; AI upscale inside Photoshop; check faces and text at 100% because AI invents details.',
'thu':'3 references, one thing from each (colours, layout, feeling); close them while you design, open them only at the end.',
'fri':'Two days lost on a screenshot logo and guessed colours. One message before the first line: vector logo, colour codes, font name.',
'sat':'Break a headline where you pause reading it aloud; never split a number from its unit or a preposition from its noun; every line must make sense alone.'}
for r in R:
    r['ideas_line']=IDEA[r['id']];d=f"reels/{r['date']}-a";os.makedirs(d,exist_ok=True);open(f"{d}/plan.md",'w').write(plan(r));open(f"{d}/caption.md",'w').write(r['cap']+'\n')
# ---- the scripts page (template layout from reels/scripts-2026-12-20.html, words changed)
src=open('reels/scripts-2026-12-20.html').read();head=src[:src.index('<div class="bar">')];tail=src[src.index('<script>'):]
tabs=''.join(f'<button type="button" role="tab" id="t-{r["id"]}" aria-controls="{r["id"]}">{r["day"]}</button>' for r in R)
bar=f'<div class="bar"><div class="in"><div class="tabs" role="tablist" aria-label="الأيام">{tabs}</div>\n<div class="tools"><button type="button" id="up">كبّر الخط</button><button type="button" id="down">صغّر الخط</button><button type="button" id="rec" aria-pressed="false">وضع التسجيل</button></div></div></div>\n'
def li(i,t,m,en):
    t=html.escape(t,quote=False);t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    meta=('<em class="s">وقفة</em>' if m in('s','ss') else '<em class="f">سريع</em>' if m=='f' else '')+(f'<bdi dir="ltr">{html.escape(en)}</bdi>' if en else '')
    return f'<li><i>{i}</i><p>{t}</p><span class="meta">{meta}</span></li>'
secs=''
for r in R:
    n=words(r);body='';last=None;i=0
    for b,t,m,en in r['L']:
        i+=1
        if b!=last:
            if last:body+='</ol></div>'
            body+=f'<div class="blk"><h3>{b}</h3><ol>';last=b
        body+=li(i,t,m,en)
    body+='</ol></div>'
    note=f'<p class="warn">ريل عفوي: صوّر بالتلفون إيدك والشاشة، بدون ويهك. خذ الهوك والنقاط، وقولها بكلامك.</p>' if r['id']=='thu' else ''
    secs+=f'<section id="{r["id"]}" role="tabpanel"><header><h2>{r["title"]}</h2><p>كلمة التعليق «{r["kw"]}» · {len(r["L"])} كت · تقريباً {round(n/2.45)} ثانية · {r["kind_ar"]} · الدرجة {sum(r["score"])}</p></header>{note}{body}<footer><h3>الملف اللي يوصلهم</h3><p>{r["file"]}</p></footer></section>'
page=head+bar+'<main><p class="hint">كل رقم = كت. الذهبي = اضغط عليه بصوتك. الكلمة الإنجليزية بالمربع تنكتب على الشاشة بس.</p>'+secs+'</main>'+tail
open('reels/scripts-2026-12-27.html','w').write(page)
for r in R:print(r['id'],sum(r['score']),words(r))
