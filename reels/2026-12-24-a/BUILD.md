# فاصلة إنجليزية بجملة عربية · 2026-12-24 (lighter reel, drawn screen)

**Video score: 77 / 100** · hook 21/25 · watch time 19/25 · sends 14/20 · saves 14/15 · CTA 9/10 (earlier rubric categories; nori-dash rubric not reachable). Over the 25–35 s rule: 43.5 s.

- NORI chose (20 Dec): screens drawn in motion (no screen recording), voice ×1.08.
- Voice: voice-raw.m4a → voice-clean.m4a (cleaned, pauses → 0.33 s) → voice-final.m4a (×1.08, −14 LUFS); captions word-timed from voice-final.m4a.words.json, words fixed where ASR misheard (see src/w24.js).
- Build: `node src/render.js src/r24.html out.mp4 <DUR> 30` → `python3 src/sfx.py 24` (SFX from sfx/, 12–18 dB under the voice) · H.264 veryfast CRF 18, AAC, 1080×1920 30 fps.
- QA: frames 0/0.5/1/2/3 s then every 3 s checked, one long silence only on the end card, −14 LUFS.
- Cover: «العدسة» (src/cover.py), designed separately from a clean still of the scene.
