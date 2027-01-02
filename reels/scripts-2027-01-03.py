# Week 3–9 Jan 2027: reel plans (reels/<date>-a/plan.md) + «سكربتات الأسبوع» page (reels/scripts-2027-01-03.html)
# One source for both. Run: python3 reels/scripts-2027-01-03.py  (from the repo root). Functions copied from scripts-2026-12-27.py.
import re,os,html
SUF='cinematic photo, vertical 9:16, dark moody black background, desaturated monochrome with a single warm gold accent light (#E6B84C), high contrast, soft film grain, minimal composition, no text, no letters, no logos, no people'
R=[
dict(id='sun',date='2027-01-03',day='الأحد 3',title='خلّ مكان للكلام قبل لا تولّد',kw='فراغ',kind='full',kind_ar='إنتاج كامل',pillar='الذكاء الاصطناعي بالتصميم',
 score=(20,19,15,14,9),why='A problem every AI user meets in frame 1 (the title covers the product); one prompt line fixes it; the file is copy-ready.',
 idea='An AI photo with no room for the headline. Decide where the text goes before generating: name the empty area in the prompt, ask for the final ratio from the start, the subject faces the text.',
 hooks=[('موقف يصير لك','صورة الذكاء الاصطناعي حلوة… بس ما فيها مكان لكلمة وحدة.'),('أمر مباشر','قبل لا تولّد الصورة، قرر وين بيروح العنوان.'),('سؤال عن شغله','ليش العنوان دايماً يغطي أحلى شي بالصورة؟')],
 pick='الأول: موقف يعرفه أي واحد يولّد صور، والمشكلة تبين بأول فريم (العنوان فوق المنتج).',
 screen='حلوة… بس وين العنوان؟',
 L=[('الهوك','صورة الذكاء الاصطناعي **حلوة**…','s',''),('الهوك','بس ما فيها مكان **لكلمة وحدة**.','ss',''),
    ('التمهيد','تحط العنوان، يغطي المنتج. تصغّره، ما ينقرا.','f',''),
    ('المعلومة','الغلط مو بالتصميم. الغلط إنك ولّدت الصورة **قبل** لا تقرر وين الكلام.','',''),
    ('التشويق','والحل سطر واحد تزيده بالبرومبت…','s',''),
    ('المعلومة','قول له وين **الفراغ**: الثلث اليمين فاضي، سما صافية، بدون أغراض.','f','empty right third, clean sky for text'),
    ('التشويق','وفيه شي ثاني لازم تقوله من البداية، وإلا بتقص بعدين:','s',''),
    ('الخلاصة','**المقاس**. اطلبها طولية من أول، مو مربعة وتقصها.','','4:5 · 9:16'),
    ('الخلاصة','وخل المنتج **يطالع** صوب الكلام، مو برّا الصورة.','ss',''),
    ('الختام','علّق «**فراغ**» ويوصلك بالخاص 6 أسطر برومبت جاهزة تحجز مكان العنوان.','','')],
 file='6 أسطر برومبت جاهزة تحجز مكان الكلام (يمين، يسار، فوق، تحت، حول المنتج، شريط بالنص)، والمقاس الصح لكل مكان نشر، و3 أمثلة قبل وبعد.',
 gem=['a beautiful product photo on a dark table, the frame completely full of objects, no empty space anywhere, gold rim light',
      'a thick dark paper card dropped on top of a glass bottle, covering it, dramatic gold light',
      'a tiny paper card lost in a crowded dark still life, barely visible',
      'an empty dark studio backdrop being cleared, one object pushed to the left edge, gold light on the empty right side',
      'a single handwritten-looking blank paper strip on a dark desk next to a fountain pen, gold light',
      'a dark minimal scene with a glass bottle on the left third and a huge clean empty dark sky on the right, soft gold glow',
      'a pair of brass scissors about to cut a square photo print, dark table, gold light',
      'a tall vertical empty frame standing on a dark floor next to a square frame, gold edge light',
      'a glass perfume bottle turned so its label side faces an empty space on the right, gold side light',
      'an empty comment box made of soft light, waiting, gold glow behind'],
 motion=[('حلوة','صورة منتج زجاجية تطلع كاملة وتلمع'),('لكلمة وحدة','عنوان ذهبي ينزل ويدور على مكان، ويخبط بحواف الأغراض'),('قبل','الصورة ترجع لورا مثل شريط، وتتحول لقريد فاضي'),('الفراغ','الثلث اليمين من القريد يضوي ذهبي ويفضى'),('المقاس','مربع يتمدد لمستطيل طولي بطقة'),('يطالع','المنتج يلف صوب الكلام، والعنوان يستقر بالفراغ'),('فراغ','خانة التعليق تنكتب «فراغ»، والـ«ن» الزجاجية تحتها')],
 cover='الخلفية: صورة السطر 6 (زجاجة يسار وفراغ كبير يمين). العدسة على الفراغ، وداخلها العنوان مرتاح. العنوان: «خلّ مكان **للكلام**». الرمادي: «قبل لا تولّد الصورة». الـ«ن»: تأشر على الفراغ.',
 cap='علّق «فراغ» ويوصلك بالخاص 6 أسطر برومبت جاهزة تحجز مكان العنوان 📩\n\nصورتك بالذكاء الاصطناعي حلوة… بس العنوان ما له مكان؟\nقول بالبرومبت وين الفراغ، واطلب المقاس من أول، وخل المنتج يطالع صوب الكلام.\n\n#تصميم #ذكاء_اصطناعي #تصميم_جرافيك #مصمم_جرافيك #برومبت'),
dict(id='mon',date='2027-01-04',day='الإثنين 4',title='صغّرته وكبّرته… وخرب',kw='ذكي',kind='light',kind_ar='أخف: تفكيك على شاشة الفوتوشوب',pillar='تفكيك تصميم حقيقي',
 score=(20,18,14,13,9),why='The blur is visible in frame 1 and every designer has done it; the fix is one right-click.',
 idea='Scaling a normal layer down throws pixels away for good. Convert to Smart Object before touching the size; even a Smart Object breaks above its original size.',
 hooks=[('النتيجة قدامك','صغّرت اللوقو… ورجّعته نفس الحجم، وصار ضباب.'),('سؤال عن شغله','ليش اللوقو يخرب بعد ما تعدّل حجمه مرتين؟'),('أمر مباشر','لا تصغّر أي طبقة قبل كلك يمين واحد.')],
 pick='الأول: الضباب يبين بالفريم قبل أي كلمة.',
 screen='نفس الحجم… وضباب',
 L=[('الهوك','صغّرت اللوقو… ورجّعته **نفس الحجم**.','s',''),('الهوك','وصار **ضباب**.','ss',''),
    ('التمهيد','ما لمست شي ثاني. بس صغّرت وكبّرت.','f',''),
    ('المعلومة','السبب: لما تصغّر طبقة عادية، الفوتوشوب **يرمي** بكسلات. وما يرجعها.','',''),
    ('التشويق','والحل قبل لا تلمس الحجم أصلاً:','s',''),
    ('المعلومة','كلك يمين على الطبقة، وحوّلها **سمارت أوبجكت**.','f','Convert to Smart Object'),
    ('التشويق','بس فيه حد، حتى السمارت أوبجكت ما يعدّيه:','s',''),
    ('الخلاصة','صغّر وكبّر قد ما تبي، بس **لين حجمها الأصلي**. أكبر من جذي، يكسّر.','',''),
    ('الخلاصة','فخل كل لوقو وصورة تدخل الملف **سمارت** من أول.','ss',''),
    ('الختام','علّق «**ذكي**» ويوصلك بالخاص 5 أشياء لازم تكون سمارت أوبجكت، وطريقة تعدّل داخلها.','','')],
 file='5 أشياء لازم تكون سمارت أوبجكت (اللوقو، صور المنتج، الموك أب، الفلاتر، النص اللي بتشوّهه)، وطريقة تعدّل داخلها، وليش اللوقو الفيكتور يكبر بدون حد.',
 screen_plan='تسجيل شاشة الفوتوشوب: بوستر لبراند وهمي («براند وهمي سويته للتوضيح») واللوقو طبقة عادية ← Ctrl+T صغّره 20% وEnter، بعدين رجّعه 100% ← زووم 300% على الضباب ← Ctrl+Z وكلك يمين › Convert to Smart Object ← نفس الحركة، واللوقو حاد ← آخر لقطة: تكبيره أكبر من الأصل ويبين الكسر.',
 cover='اللوقو مكبّر وضبابي. العدسة على نصه: داخلها حاد (سمارت) وبرّاها ضباب. العنوان: «صغّرته وكبّرته… **وخرب**». الرمادي: «كلك يمين واحد ينقذه». الـ«ن»: تعصر عيونها.',
 cap='علّق «ذكي» ويوصلك بالخاص 5 أشياء لازم تكون سمارت أوبجكت، وطريقة تعدّل داخلها 📩\n\nصغّرت اللوقو ورجّعته… وصار ضباب؟\nالطبقة العادية ترمي بكسلات. حوّلها سمارت أوبجكت قبل لا تلمس الحجم.\n\n#تصميم #فوتوشوب #تصميم_جرافيك #مصمم_جرافيك #photoshop'),
dict(id='tue',date='2027-01-05',day='الثلاثاء 5',title='اعرفها بالظلام',kw='ظلام',kind='full',kind_ar='إنتاج كامل',pillar='تفكيك تصميم حقيقي',
 score=(21,20,15,14,9),why='A surprising true story in the hook, a test anyone can do in 5 seconds on his own logo.',
 idea='The silhouette test: the classic contour bottle was briefed to be known by touch in the dark. Fill your logo or pack solid black: a blob means small details that only live in colour; let the edges speak.',
 hooks=[('ادعاء مفاجئ','فيه زجاجة انصممت عشان تعرفها… وانت بالظلام.'),('سؤال عن شغله','لو لوّنت لوقوك أسود كامل… بتعرفه؟'),('رقم','أكثر من 100 سنة، ونفس الاختبار يفضح أي لوقو.')],
 pick='الأول: قصة صج وغريبة توقف أي واحد، حتى اللي مو مصمم.',
 screen='تعرفها… بالظلام؟',
 L=[('الهوك','فيه زجاجة انصممت عشان تعرفها…','s',''),('الهوك','وانت **بالظلام**.','ss',''),
    ('التمهيد','قبل أكثر من 100 سنة، طلبوا زجاجة تنعرف باللمس، حتى لو **انكسرت**.','f',''),
    ('المعلومة','أقوى اختبار لأي لوقو: لوّنه **أسود كامل**، وشوف الشكل بروحه.','','Silhouette test'),
    ('التشويق','وإذا صار بقعة ما تنعرف، السبب غالباً واحد:','s',''),
    ('المعلومة','**تفاصيل** صغيرة وايد، ما تبين إلا بالألوان.','f',''),
    ('التشويق','والحل مو إنك تشيلها كلها. الحل بمكان واحد:','s',''),
    ('الخلاصة','خل **الحواف** هي اللي تتكلم: زاوية، قصّة، منحنى ما يشبه غيره.','',''),
    ('الخلاصة','لأن العين تشوف الشكل **قبل** الألوان والكلام.','ss',''),
    ('الختام','علّق «**ظلام**» ويوصلك بالخاص اختبار الظل خطوة خطوة، مع 6 أشكال قبل وبعد.','','')],
 file='اختبار الظل خطوة خطوة بالفوتوشوب (تعبئة سودا بطبقة وحدة)، و6 أشكال لوقوهات وعلب وهمية قبل وبعد، و3 أسئلة تعرف فيها إذا الحافة تتكلم.',
 gem=['an unlabeled curved glass bottle standing in total darkness, only a thin gold rim light tracing its outline',
      'a dark room, a glass bottle silhouette barely visible, gold light leaking from one side',
      'broken pieces of a curved glass bottle on a dark floor, one curved shard catching gold light',
      'a solid black cut-out shape of a bottle standing in front of a soft gold backlight',
      'a shapeless black blob of ink on dark paper, gold light from above',
      'a tiny intricate engraved pattern on a dark metal plate, the details disappearing into shadow',
      'a sharp geometric paper cut-out with one distinctive notch, lit by a gold edge light',
      'three black paper silhouettes on a dark wall, one of them with a unique curved edge glowing gold',
      'a lens focusing on the outline of a dark object, the inside out of focus, gold rim light',
      'an empty comment box made of soft light, waiting, gold glow behind'],
 motion=[('بالظلام','الشاشة تطفي، ويبقى خيط ذهبي يرسم حافة زجاجة وهمية'),('انكسرت','الزجاجة تتكسر قطع، وكل قطعة تبين من منحناها'),('أسود كامل','لوقو وهمي ملوّن يتعبى أسود من تحت لفوق'),('تفاصيل','الخطوط الصغيرة داخل اللوقو تذوب وتصير بقعة'),('الحواف','حافة وحدة مميزة تضوي ذهبي، والشكل يرجع ينعرف'),('قبل','الشكل يطلع أول، وبعده الألوان والكلام يتركبون عليه'),('ظلام','خانة التعليق تنكتب «ظلام»، والـ«ن» الزجاجية تحتها')],
 cover='الخلفية: صورة السطر 1 (زجاجة بالظلام بخيط ذهبي). العدسة على نص الزجاجة وتكسر الحافة. العنوان: «اعرفها **بالظلام**». الرمادي: «اختبار يفضح أي لوقو». الـ«ن»: مغمضة عيونها وتبتسم.',
 cap='علّق «ظلام» ويوصلك بالخاص اختبار الظل خطوة خطوة، مع 6 أشكال قبل وبعد 📩\n\nلو لوّنت لوقوك أسود كامل، بتعرفه؟\nإذا صار بقعة، التفاصيل الصغيرة هي المشكلة. خل الحواف تتكلم.\n\n#تصميم #هوية_بصرية #شعار #تصميم_جرافيك #مصمم_جرافيك'),
dict(id='wed',date='2027-01-06',day='الأربعاء 6',title='القطارة تكذب',kw='كود',kind='light',kind_ar='أخف: تفكيك على شاشة الفوتوشوب',pillar='تفكيك تصميم حقيقي',
 score=(20,18,14,14,9),why='A question about his own feed; the fix is a setting he did not know plus a habit.',
 idea='The brand colour drifts between posts because it is picked with the eyedropper from a JPG or screenshot. Sample Size 5×5 average; best: a Swatches group with the brand codes, always taken from there.',
 hooks=[('سؤال عن شغله','ليش لون البراند بكل بوست… يطلع غير شوي؟'),('ادعاء مفاجئ','القطارة بالفوتوشوب تعطيك لون غلط.'),('النتيجة قدامك','3 بوستات، نفس الأحمر… وكل واحد غير.')],
 pick='الأول: سؤال عن حسابه هو، والثاني نفس نوع هوك الثلاثاء.',
 screen='نفس الأحمر؟',
 L=[('الهوك','ليش لون البراند بكل بوست…','s',''),('الهوك','يطلع **غير شوي**؟','ss',''),
    ('التمهيد','نفس الأحمر، بوست أفتح وبوست أغمق.','f',''),
    ('المعلومة','السبب: تاخذ اللون بالقطارة من **صورة** أو سكرين شوت، والضغط غيّر البكسلات.','','Eyedropper'),
    ('التشويق','والقطارة نفسها فيها إعداد غلط من أول ما تفتح الفوتوشوب:','s',''),
    ('المعلومة','تاخذ **بكسل واحد** بس. خلها تاخذ المتوسط، 5 في 5.','f','Sample Size: 5 by 5 Average'),
    ('التشويق','بس هذا مو الحل الأخير. الحل الأخير ما يحتاج قطارة أبد:','s',''),
    ('الخلاصة','حط **أكواد** البراند بمجموعة ألوان بالفوتوشوب، ومنها تاخذ دايماً.','','Swatches › New Group'),
    ('الخلاصة','كود واحد، بكل ملف، **بكل مرة**.','ss',''),
    ('الختام','علّق «**كود**» ويوصلك بالخاص طريقة تسوي مكتبة ألوان البراند، وتنقلها لأي جهاز.','','')],
 file='طريقة تسوي مجموعة ألوان البراند بالفوتوشوب، وتصدّرها ملف وتفتحها بأي جهاز، وإعداد القطارة الصح، وليش ما تاخذ اللون من سكرين شوت.',
 screen_plan='تسجيل شاشة الفوتوشوب: 3 بوستات لبراند وهمي («براند وهمي سويته للتوضيح») جنب بعض، الأحمر مختلف شوي (الأكواد تطلع تحت كل واحد) ← القطارة على سكرين شوت، والكود يتغير مع كل طقة ← شريط الأدوات فوق: Sample Size › 5 by 5 Average ← Swatches › New Group «براند» وفيها 4 أكواد ← البوستات الثلاث تتلوّن من المجموعة وتتطابق.',
 cover='3 مربعات حمر جنب بعض بدرجات مختلفة شوي. العدسة على الحد بينهم ويبين الفرق. العنوان: «القطارة **تكذب**». الرمادي: «لون البراند من الكود بس». الـ«ن»: حاطة نظارة وتدقق.',
 cap='علّق «كود» ويوصلك بالخاص طريقة تسوي مكتبة ألوان البراند، وتنقلها لأي جهاز 📩\n\nلون البراند يطلع غير شوي بكل بوست؟\nالقطارة من صورة تكذب. خذ اللون من مجموعة أكواد ثابتة بالفوتوشوب.\n\n#تصميم #فوتوشوب #هوية_بصرية #تصميم_جرافيك #مصمم_جرافيك'),
dict(id='thu',date='2027-01-07',day='الخميس 7',title='اطبعه بحجمه قبل لا تعتمده',kw='تجربة',kind='full',kind_ar='إنتاج كامل',pillar='شغل المصمم الحقيقي',
 score=(20,19,14,15,9),why='A costly mistake every designer fears (a full print run ruined); one cheap habit prevents it; high save value.',
 idea='The screen lies about size. Print one copy at 100% on any printer; hold it the way the customer will; ask the printer for one proof before the full run.',
 hooks=[('أمر مباشر','لا تعتمد أي تصميم للطباعة… قبل لا تطبع واحد.'),('موقف يصير لك','بالشاشة كل شي واضح… بالورق الرقم صار نملة.'),('سؤال عن شغله','آخر كرت صممته، مسكته بإيدك قبل الطباعة؟')],
 pick='الأول: أمر واضح، ونوعه ما تكرر هالأسبوع.',
 screen='لا تعتمده… قبل لا تطبع واحد',
 L=[('الهوك','لا تعتمد أي تصميم للطباعة…','s',''),('الهوك','قبل لا **تطبع واحد**.','ss',''),
    ('التمهيد','بالشاشة مكبّر 200%، كل شي واضح. بالورق، الرقم صار **نملة**.','f',''),
    ('المعلومة','الشاشة تكذب بالحجم. اطبع نسخة **بحجمها الحقيقي**، 100%، بأي طابعة عندك.','','Print · Actual size 100%'),
    ('التشويق','وبعدها اختبار ما تسويه إلا والورقة بإيدك:','s',''),
    ('المعلومة','امسكها مثل ما الزبون بيمسكها: الكرت **بإيدك**، والبوستر على الجدار من بعيد.','f',''),
    ('التشويق','وآخر شي، هذا اللي يوفّر عليك طبعة كاملة:','s',''),
    ('الخلاصة','اطلب من المطبعة **بروفة** وحدة قبل الكمية، وقارن اللون بعينك.','',''),
    ('الخلاصة','تكلفك نسخة… وتنقذ **ألف**.','ss',''),
    ('الختام','علّق «**تجربة**» ويوصلك بالخاص قائمة الفحص على الورقة، من حجم الخط لين البروفة.','','')],
 file='قائمة فحص على الورقة (حجم الخط والأرقام، الهوامش، القص، الألوان، الإملاء)، وطريقة الطباعة بحجمها الحقيقي من الفوتوشوب، وشنو تطلب من المطبعة بالبروفة.',
 gem=['a glowing computer monitor in a dark room showing a zoomed-in sharp business card, gold screen light',
      'a tiny business card propped against a coffee cup, its small numbers too tiny to read, dark background, gold light',
      'a magnifying glass over a tiny printed number on a white card, dark table',
      'a home printer in a dark room pushing out one single printed card, gold light from the slot',
      'a freshly printed card resting on a ruler on a dark desk, gold light',
      'a printed poster taped on a dark wall seen from a distance down a corridor, gold light',
      'a single proof print pinned next to a colour swatch fan on a dark board',
      'a dark desk with one proof card placed on top of a tall stack of blank cards',
      'a huge stack of printed cards tied with string, saved, warm gold light',
      'an empty comment box made of soft light, waiting, gold glow behind'],
 motion=[('تطبع واحد','زر طباعة ذهبي ينضغط، وورقة وحدة تطلع'),('نملة','الكاميرا تبعد من الشاشة للورقة، والرقم ينكمش لين يصير نقطة'),('بحجمها الحقيقي','مسطرة زجاج تنمد جنب الكرت وتقيسه 100%'),('بإيدك','الكرت يلف بالهوا كأنه بإيد، والبوستر يبعد على الجدار'),('بروفة','ورقة وحدة تطلع قدام كومة أوراق كبيرة'),('ألف','الكومة تنربط بخيط ذهبي وتنحفظ'),('تجربة','خانة التعليق تنكتب «تجربة»، والـ«ن» الزجاجية تحتها')],
 cover='الخلفية: صورة السطر 2 (كرت صغير جنب فنجان). العدسة على الرقم الصغير وتكبّره ويبين إنه ما ينقرا. العنوان: «اطبعه **بحجمه**». الرمادي: «قبل لا تعتمد أي تصميم للطباعة». الـ«ن»: ماسكة ورقة وتقرب عيونها.',
 cap='علّق «تجربة» ويوصلك بالخاص قائمة الفحص على الورقة، من حجم الخط لين البروفة 📩\n\nبالشاشة واضح… وبالورق ما ينقرا؟\nاطبع نسخة بحجمها الحقيقي، وامسكها مثل الزبون، واطلب بروفة قبل الكمية.\n\n#تصميم #طباعة #تصميم_جرافيك #مصمم_جرافيك #فوتوشوب'),
dict(id='sat',date='2027-01-09',day='السبت 9',title='الأبيض الرفيع ينطمس',kw='رفيع',kind='light',kind_ar='أخف: تفكيك على شاشة الفوتوشوب',pillar='تفكيك تصميم حقيقي',
 score=(19,18,13,14,9),why='A print surprise shown before/after; quieter than the week\'s other hooks, strong save value.',
 idea='Thin white text on a dark print fills in: white is unprinted paper and the ink spreads around it. Medium or heavier for small white text; lines under about 0.25 pt may not print.',
 hooks=[('النتيجة قدامك','كلام أبيض رفيع على خلفية غامقة… ينطبع ويختفي.'),('سؤال عن شغله','ليش الكلام الأبيض بالمطبوع طلع أثقل… ولا ما طلع؟'),('أمر مباشر','لا تكتب بالأبيض الخفيف على ورق غامق.')],
 pick='الأول: قبل وبعد يبين بأول فريم، ونوعه ما انستخدم من الإثنين.',
 screen='بالشاشة ← بالورق',
 L=[('الهوك','كلام أبيض رفيع على خلفية غامقة…','s',''),('الهوك','ينطبع… و**يختفي**.','ss',''),
    ('التمهيد','بالشاشة حاد ونظيف. بالورق، الحبر **يزحف** على الحروف ويسكّرها.','f',''),
    ('المعلومة','الأبيض بالطباعة مو لون. هو ورق **ما انطبع**، والحبر حواليه ينتشر.','',''),
    ('التشويق','والحل أول شي بالخط نفسه:','s',''),
    ('المعلومة','لا تستخدم الوزن الخفيف للكلام الصغير بالأبيض. خذ **الوسط** أو أثقل.','f','Light ✕ · Medium ✓'),
    ('التشويق','بس الرفيع مو بس بالكلام. فيه مكان ثاني يختفي فيه:','s',''),
    ('الخلاصة','**الخطوط** والإطارات. أي خط أرفع من ربع بوينت، ممكن ما يطلع.','','≥ 0.25 pt'),
    ('الخلاصة','قاعدة وحدة: اللي بالأبيض على غامق، **ثقّله** شوي.','ss',''),
    ('الختام','علّق «**رفيع**» ويوصلك بالخاص أقل أحجام وأوزان تنطبع صح، بالكلام والخطوط.','','')],
 file='جدول أقل أحجام وأوزان تنطبع صح (كلام أسود على أبيض، وأبيض على غامق، وخطوط وإطارات)، وطريقة تشوف الخطوط الرفيعة بملفك قبل لا ترسله.',
 screen_plan='تسجيل شاشة الفوتوشوب: كرت غامق لبراند وهمي («براند وهمي سويته للتوضيح») فيه سطر أبيض بالوزن الخفيف وإطار رفيع ← صورة محاكاة للطباعة جنبه (الحروف مسكّرة والإطار مقطع) ← الوزن يتغير من Light لـ Medium ← الإطار من 0.1 لـ 0.5 بوينت ← قبل وبعد.',
 cover='كرت غامق مكبّر والحروف البيضا الرفيعة مسكّرة. العدسة على السطر: داخلها الوزن الوسط واضح. العنوان: «الأبيض الرفيع **ينطمس**». الرمادي: «ثقّله شوي قبل الطباعة». الـ«ن»: تنفخ على الحبر.',
 cap='علّق «رفيع» ويوصلك بالخاص أقل أحجام وأوزان تنطبع صح، بالكلام والخطوط 📩\n\nالكلام الأبيض الرفيع يختفي بالطباعة؟\nالأبيض ورق ما انطبع، والحبر يزحف عليه. خذ الوزن الوسط أو أثقل.\n\n#تصميم #طباعة #تايبوغرافي #تصميم_جرافيك #مصمم_جرافيك'),
]
STORIES=['الأحد: تصويت «تكتب بالبرومبت وين بيروح الكلام؟» آي / لا',
'الإثنين: كواليس: نفس اللوقو قبل وبعد السمارت أوبجكت مكبّر، «تشوفون الفرق؟»',
'الثلاثاء: سؤال «لوّن لوقوك أسود كامل وأرسله: نعرفه؟»',
'الأربعاء: اختبار: 2 مربعات حمر، «نفس اللون؟» آي / لا',
'الخميس: تصويت «تطبع نسخة تجربة قبل الكمية؟» دايماً / أحياناً',
'الجمعة: كواليس: الأداة اللي بريل اليوم بإيد نوري على التلفون',
'السبت: سؤال «شنو أغرب شي طلع غلط بالطباعة؟»']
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
IDEA={r['id']:r['idea'] for r in R}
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
    note=f'<p class="warn">ريل عفوي: صوّر بالتلفون إيدك والشاشة، بدون ويهك. خذ الهوك والنقاط، وقولها بكلامك.</p>' if r['id']=='zzz' else ''
    secs+=f'<section id="{r["id"]}" role="tabpanel"><header><h2>{r["title"]}</h2><p>كلمة التعليق «{r["kw"]}» · {len(r["L"])} كت · تقريباً {round(n/2.45)} ثانية · {r["kind_ar"]} · الدرجة {sum(r["score"])}</p></header>{note}{body}<footer><h3>الملف اللي يوصلهم</h3><p>{r["file"]}</p></footer></section>'
page=head+bar+'<main><p class="hint">كل رقم = كت. الذهبي = اضغط عليه بصوتك. الكلمة الإنجليزية بالمربع تنكتب على الشاشة بس.</p>'+secs+'</main>'+tail
open('reels/scripts-2027-01-03.html','w').write(page)
for r in R:print(r['id'],sum(r['score']),words(r))
