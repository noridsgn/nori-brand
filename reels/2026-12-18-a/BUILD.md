# «تعديل رقم 9» · Fri 18 Dec 2026 · v1, approved by NORI, scheduled Fri 18 Dec 10:00 Kuwait on Instagram, TikTok and YouTube
- `reel-tadeel9.mp4` 1080×1920, 30 fps, 36.2 s · `cover.png/.jpg` («العدسة», title «العميل مو غلطان») · `caption.md` · `guide/` (6-page PDF + layered PSD template).
- Script: the 15 Dec rewrite (gist + keyword «تعديل»); `plan.md` is the old plan, kept as archive.
- Voice: NORI's recording (58.6 s), no words cut; cleaned, pauses cut, ×1.08, about −13 LUFS. Music is NORI's to add.
- He changed the script while recording; captions and file follow him: «قصده», «اليديد», «يم بعض», «مو مبيّن», and the file is now «قالب العرض يم بعض، مع الأسئلة اللي تقفل التعديلات» (was: ready messages).
- Fictional stationery brand «ورقتين» (the plan said «قرطاس»). Product photos: our own Blender renders (`product.py`, bpy 5.3 from pip). `poster.js` draws the poster for the reel, the guide and the template.
- Rebuild: `npm i`, `voice.py`, `cut.py`, `words.py`, `build.py`, `node render.js`, `sfx.py sfx.wav`, `mix.sh`. Cover: `product.py 1080 1920 48 grey cv_grey.png c`, `shot.py cv_lens.html cv_blue.png 1080 1920`, `glass.py cv_blue.png glass.png .30 .30 96 1400`, `comp.py cv_grey.png glass.png lens.png`, `node cov.js`.
- v2 (17 Dec 23:38): «يم بعض» instead of «ينب بعض» everywhere. Lesson: an odd word from the ASR is checked with NORI before it goes on screen.
