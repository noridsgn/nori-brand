# «المستوى الثاني» — Thursday 10 Dec 2026 transition reel (start of stage 2)

Approved by NORI on 9 Dec («خلاص تمام اعتمد»). This reel is the reference for the **daily reel method** of stage 2 (see the project guide «دليل-نوري.md» → «طريقة الريلز اليومية»).

## Files
- `reel-level2.mp4` — final, 1080×1920, 30 fps, 49.3 s, voice + code SFX, −14 LUFS (music added by NORI in Instagram). Web-size encode (crf 21).
- `cover.png` — approved stage-2 cover «العدسة» (lens): full-bleed reel photo, big liquid-glass lens in the centre bending the door light, text right on a 96 px margin («نوري | NORI», «المستوى الثاني», «اللي بعد الأساسيات»), the «ن» below (amazed). Source: `src/cover4.html` + `src/shot4.js`, «ن» composited with characters/nun.
- `caption.md`, `script.md`, `gemini-prompt.md`.
- `2026-12-10-c.m4a` — NORI's recording, cleaned (EQ, long pauses cut to ~0.36 s; longer pauses kept after «بعدها؟», «يبدي», «بالريلز», «للحين»).
- `src/` — the motion engine: `index.html` (three.js + real transmission glass + 2D text layer), `render.js` (headless Chrome, swiftshader, 5-subframe motion blur), `sfx.py` (synthesised SFX), `build.py` (phrase table + time map from the recording), `tmap.json`/`wn.json` (word timings), `img/` (NORI's 16 Gemini photos used as the living backdrop).
- `src/tests/` — the 5 s liquid-glass sample and the 10 s motion test («اذا تصميمك حلوة… لا تطوف») that started stage 2.

## How it was built (versions)
- v1 3D motion on the first script → v2 smooth transitions + tightened pauses + dark text in light boxes → v3 photos only (rejected: «صور جامدة») → v4/v5 **v2 motion + photos as backdrop** on the new, re-recorded script (approved).
- Expert feedback applied: energetic voice, hook for scrollers, no deep details, script in NORI's own words.

## Status
Scheduled on Metricool: Thu 10 Dec 15:00 Kuwait (id 460928283). NORI may boost it as an ad if it does not take off in the first 2 hours.
