# «قلم رصاص قبل الفوتوشوب» — moved from Sun 13 Dec to **Mon 14 Dec 2026**

The Sunday reel didn't post (the usage limit ran out). NORI asked (13 Dec, 22:00) for the video to be built **without his voice first**; he sends the voice later and the captions get re-timed to it.

## Files
- `reel-qalam-draft.mp4`: 1080×1920, 30 fps, 25.5 s. Full motion (pencil drawing the sketches, 5 min vs 1 hour bars, 3 stamp-size boxes, repeat warning, 3 different layouts, paper moves away, gold ring, Photoshop result, comment box + gold follow button + glass «ن»). Code SFX only (pencil scratches synthesised + CC0 sfx), no voice, no music. **Draft timing.**
- `cover.png`: «العدسة» cover: the sketch sheet full-bleed, real refraction lens (OpenCV remap, `src/lens.py`) on the chosen sketch, text right on the 96 px margin, the «ن» below.
- `src/reel.html` (frame(t); `LINES` holds the caption timing), `src/sfx.py`, `src/cover_bg.html`, `src/cover.html`, `src/lens.py`, `src/nun-alpha.png`.

## When NORI's voice arrives
1. Clean the voice, cut long pauses to ~1/3 s, −14 LUFS.
2. `tools/asr.py` → word times; replace `LINES[].a/b` and each word's `t` with the real ones (captions follow what he actually said), and shift the scene keys in `frame()` to the new line starts.
3. Re-time `sfx.py` events (it takes a timing.json), render with `tools/render.js` (sub 1 — the 2-subframe blend doubled the pencil), mux voice + SFX.
4. Scorer pass, host MP4 + JPG cover in nori-site/content/2026-12-14/, dashboard draft on `mon_a` (status "review"). No Metricool. No "schedule": true without NORI.
