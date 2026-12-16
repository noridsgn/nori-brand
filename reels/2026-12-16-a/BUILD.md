# «بوسترك مثل الكل؟» (was «الـ AI ما يكتب عربي») · Wed 16 Dec 2026 · v1, scheduled 18:00 Kuwait (NORI: «سووه وجدوله»)
- `reel-poster.mp4` 1080×1920, 30 fps, 38.6 s · `cover.png` («العدسة») · `caption.md` · guide in `guide/` (6 pages, keyword «بوستر»).
- **Old hook dropped:** AI tools now write Arabic correctly (Nano Banana 3, Dec 2026). NORI's recording already says so, so the title, cover and caption follow his words. `plan.md` is the old plan, kept as archive.
- Voice: NORI's recording (57.6 s), no retakes; cleaned, pauses cut, ×1.06, −14 LUFS. Music is NORI's to add.
- On-screen text = his words («السر إنك ما تخليه يكتب العنوان», «وترتيبك», «وانت سويت التصميم»).
- Idea: ONE poster is the hero. AI look → a wall of twins → lens finds no brand → title struck out → prompt bar → the headline has no place → new picture forms with empty space → you / anyone else → brand font, one margin, guides → layers come apart and lock → guide pages → comment bar.
- Pictures: rendered by us in Blender (`candle.py`), not by an AI tool; the reel says «البوسترات سويناها للتوضيح». Fictional brand «شمعة».
- Rebuild: `npm i`, `voice.py`, `cut.py`, `build.py` (scene.js + parts of 2026-12-15-a), `node render.js`, `sfx.py sfx.wav`, `mix.sh`, `cov2.py`.
- **Cover v2 (NORI, 16 Dec: «قبل احس واقعية اكثر»):** `cover-v2.png`. v1 was a 2D warp with a blurry milky rim. v2 is a solid glass lens path-traced in Blender (`src/glass.py`) in front of the real poster wall (`comp.py`, `cov3.py`): thin dark rim, bent edges, real colour split, one window reflection. Use this glass for the next «العدسة» covers.
