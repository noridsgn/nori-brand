# Trial 22 Dec 2026 · «لقيت الغلط؟»
First trial on the «المختبر» quiz template (NORI, 21 Dec 2026). 26 s, 1080×1920, 30 fps, SFX only (no voice).
- Q1 easy: café poster «سِراج», placeholder text left in the bottom bar («اكتب النص هنا»).
- Q2 medium: juice ad «نبع», bottle photo flipped so the label reads backwards.
- Q3 hard: art shop «مِداد», faux italic on the Arabic word «وصلت». Answer only in comments: «مايل» (correct) / «الحجم» / «اللون».
- Ideas checked against content-log.md: the first proposal (stretched logo, orphan word, spacing) was all used before, so it was replaced.
Build: `node render.js quiz.html frames 26 30 2 3` → `python3 aud.py` → ffmpeg (tmix of 2 sub-frames). Cover: `node cov.js && python3 lens.py cover_bg.png lens.png cover_bg.png 1 0.75 && node cov.js 1`.
