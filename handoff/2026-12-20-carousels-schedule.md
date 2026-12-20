# NORI 20 Dec: «جدول» the 3 carousels (approval given in chat)
NORI moved the carousels this week to **Sun 20, Tue 22, Thu 24 Dec at 18:30 Kuwait (15:30Z)** and said «جدول» (= approval, decisions of 14 Dec).
The 19 Dec run had no nori-dash access, so this is NOT scheduled yet. A session with nori-dash must apply it **before Sun 20 Dec 18:30 Kuwait**:
1. seed.json → patches: the 3 posts below on slots sun_b / tue_b / thu_b (merge, delete nothing), "schedule": true.
2. dm_rules: the 3 keyword rules below, switched off; NORI adds the Google Drive links and turns them on.
3. The older tue_b/thu_b/sat_b drafts in handoff/2026-12-19-dashboard-week.md are replaced by this file (sat_b stays empty: no carousel on Saturday this week).
4. Media URLs on noridsgn.com/content/ were pushed but not checked from the cloud run: open one before scheduling.
Files for the keywords: posts/2026-12-22/waraq/guide, posts/2026-12-24/batrn/guide, posts/2026-12-26/mulsaq-v2/guide.

```json
{
 "posts": {
  "sun_b": {
   "kind": "carousel",
   "status": "review",
   "schedule": true,
   "media": [
    "https://noridsgn.com/content/2026-12-22/waraq-1.jpg",
    "https://noridsgn.com/content/2026-12-22/waraq-2.jpg",
    "https://noridsgn.com/content/2026-12-22/waraq-3.jpg",
    "https://noridsgn.com/content/2026-12-22/waraq-4.jpg",
    "https://noridsgn.com/content/2026-12-22/waraq-5.jpg"
   ],
   "caption": "علّق «ورق» ويوصلك بالخاص دليل أنواع الورق، ولأي شي ينفع كل واحد 📩\n\nنفس الملف… 3 نتايج. اسحب وشوف شنو يسوي الورق بألوانك ←\n• اللامع: الحبر يقعد فوق الورق، والألوان حادة\n• المطفي: الحبر ينشرب، اللون يغمق والخط الرفيع يتوسع\n• الكرافت: البني ياكل الألوان الفاتحة\n\nانت على أي ورق تطبع أكثر؟ قول بالتعليقات 👇🏻\nاحفظ البوست لأول طلب طباعة، وتابعنا لدروس التصميم كل أسبوع.\n\n«طين» براند وهمي سويته للتوضيح.\n\n#تصميم #طباعة #مصمم_جرافيك #تصميم_جرافيك #printdesign #packagingdesign",
   "publish_at": "2026-12-20T15:30:00Z"
  },
  "tue_b": {
   "kind": "carousel",
   "status": "review",
   "schedule": true,
   "media": [
    "https://noridsgn.com/content/2026-12-24/batrn-1.jpg",
    "https://noridsgn.com/content/2026-12-24/batrn-2.jpg",
    "https://noridsgn.com/content/2026-12-24/batrn-3.jpg",
    "https://noridsgn.com/content/2026-12-24/batrn-4.jpg",
    "https://noridsgn.com/content/2026-12-24/batrn-5.jpg"
   ],
   "caption": "علّق «باترن» ويوصلك بالخاص خطوات الباترن بالفوتوشوب، وشلون تحفظه وتعبّي فيه أي مساحة 📩\n\nورق تغليف كامل… من قطعة وحدة من لوقوك. اسحب ←\n• خذ جزء بسيط من اللوقو، مو اللوقو كامل\n• زيح كل صف ثاني نص خطوة\n• حجمين ولونين بس، من ألوان البراند\n\nلوقوك فيه قطعة تنفع باترن؟ قول بالتعليقات 👇🏻\nاحفظه للمشروع الجاي، وتابعنا لدروس التصميم كل أسبوع.\n\n«قند» براند وهمي سويته للتوضيح.\n\n#تصميم #هوية_بصرية #باترن #مصمم_جرافيك #تصميم_جرافيك #patterndesign",
   "publish_at": "2026-12-22T15:30:00Z"
  },
  "thu_b": {
   "kind": "carousel",
   "status": "review",
   "schedule": true,
   "media": [
    "https://noridsgn.com/content/2026-12-26/mulsaq-v2-1.jpg",
    "https://noridsgn.com/content/2026-12-26/mulsaq-v2-2.jpg",
    "https://noridsgn.com/content/2026-12-26/mulsaq-v2-3.jpg",
    "https://noridsgn.com/content/2026-12-26/mulsaq-v2-4.jpg",
    "https://noridsgn.com/content/2026-12-26/mulsaq-v2-5.jpg"
   ],
   "caption": "علّق «ملصق» ويوصلك بالخاص ملف تجهيز ملصق العلبة: المقاسات والمناطق الآمنة 📩\n\nعلى العلبة المدورة، العين تشوف ثلث التصميم بس. اسحب ←\n• الاسم وسطر واحد بالثلث الأمامي\n• أي كلام قريب من الحافة يلتوي ويختفي\n• الباركود والمكونات ورا\n\nآخر علبة صممتها، كان كلامها بالنص؟ قول بالتعليقات 👇🏻\nاحفظه قبل لا تطبع أي ملصق، وتابعنا لدروس التصميم كل أسبوع.\n\n«نبع» براند وهمي سويته للتوضيح.\n\n#تصميم #تغليف #ملصقات #مصمم_جرافيك #تصميم_جرافيك #labeldesign",
   "publish_at": "2026-12-24T15:30:00Z"
  }
 },
 "dm_rules": [
  {
   "keyword": "ورق",
   "file": "دليل أنواع الورق.pdf",
   "link": "(NORI adds the Drive link)",
   "enabled": false
  },
  {
   "keyword": "باترن",
   "file": "خطوات الباترن بالفوتوشوب.pdf",
   "link": "(NORI adds the Drive link)",
   "enabled": false
  },
  {
   "keyword": "ملصق",
   "file": "ملف تجهيز ملصق العلبة.pdf",
   "link": "(NORI adds the Drive link)",
   "enabled": false
  }
 ]
}
```
