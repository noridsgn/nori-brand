# «أشهر سهم بالعالم» · Sun 20 Dec 2026 · v1, draft in the dashboard (sun_a, review), waiting for NORI
- `reel-sahm.mp4` 1080×1920, 30 fps, 41.4 s, 21 MB · `cover.png/.jpg` («العدسة»: photo 01, lens over the arrow, title «أشهر سهم / محد رسمه», line «تفكيك لوقو») · `caption.md`.
- Score (nori-dash scoring/rubric.md): **77/100** · hook 22/25 · watch 19/25 · sends 16/20 · value 11/15 · CTA 9/10 · no deductions. Weak points: 41 s (rule is 25–35 s) and many designers already know the FedEx arrow.
- Voice: `voice-clean.m4a` ×1.08 (not `voice-final`): NORI wanted «لا لا، مو هذا… هذا هذا» kept. His idea (20 Dec): «سهم» first reads as a stock (trading card, candles grow, green arrow), «لا لا مو هذا» kills it, «هذا هذا» shows the real arrow. «انت بس» at the end is cut (he agreed). Captions follow what he said; «يزيد اللوغو مع عقده» (ASR) is written «يزيد اللوقو، ما يعقّده».
- Motion idea taken from a reference NORI sent (card turns into another card, candles grow one by one), in our black + gold. Not its look.
- The two letters are drawn by us as plain shapes (not the logo file); «ورقة» is a fictional brand for the clever/tired comparison.
- Photos: NORI's Gemini account, prompts 01, 03, 05, 09 of plan.md (`src/img/g*.jpg`).
- Keyword «فراغ»: the file (8 logos + exercise) and the auto-reply rule are NOT made yet. Must exist before publishing.
- Rebuild in `src/`: `npm i`, `python3 words.py`, `python3 build.py`, `node render.js`, `python3 sfx.py sfx.wav`, `bash mix.sh`. Cover: `python3 glass.py cv_wall.png glass.png .30 .30 64 700`, `python3 comp.py cv_wall.png glass.png lens.png`, `node cov.js`.
