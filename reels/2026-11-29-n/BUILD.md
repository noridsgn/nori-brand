# «ن» reel «كلمة يتيمة بآخر العنوان» · built Sun 29 Nov 2026 (slot sun_b; plan.md kept)

- **Video:** `reel-lonely-word-v2.mp4` (v1 had the title touching the poster sub-line; fixed before showing) · 1080×1920 · 30 fps · 32.82 s · −14 LUFS
- **Cover:** `cover.png` (the ن sitting on an empty line next to the lonely red «المنيو», «كلمة يتيمة» centred in the 3:4 safe area)
- **Caption:** `caption.md` (the plan's caption, as asked)
- **Status:** Metricool draft for Sun 29 Nov 22:00 (draft: true), waiting for NORI's approval.

## What he said (on-screen text follows this, not the plan)
كلمة وحدة بس… وإعلانك صار شكله مو حلو · لما العنوان يخلص بكلمة بروحها تحت، العين تعلق فيها وتنسى الباجي كله · الحل الأول: إنك تنقل الكلمة من فوق لتحت، وخل السطرين نفس الطول تقريباً · الثاني: وسّع الصندوق شوي، أو صغّر الخط درجة واحدة · والثالث، اللي محد يسويه: غيّر الكلمة نفسها · كم مرة نزّلت تصميم وفيه كلمة بروحها تحت؟ اكتب الرقم بالتعليقات

Changed from the plan: «صار شكله رخيص» → «صار شكله مو حلو» (weaker hook); «لحالها» → «بروحها» (×2); «الباقي» → «الباجي كله»; «انقل كلمة» → «إنك تنقل الكلمة»; «درجة وحدة» → «درجة واحدة».

## Build
`src/`: vo.wav (cleaned with voice-process.sh) → `cut.py` (pauses > 0.3 s → 0.24 s) → `tools/asr.py` → `build.py` → `tools/render.js` (HTML layer, 2 sub-frames) → `comp.py` (the ن on top, keyed to word starts, body driven by his voice) → `mix.py` + `sfx.json`.
The title is real text: every word is placed from the browser's own line breaks (`measure()`), so each fix reflows for real.
Scenes: poster of fictional «سفرة», «خصومات على كل / المنيو» → poster dims on «مو حلو» → «المنيو» goes red, the ن pokes it (red, alarm) → an eye sticks on it, the rest fades → fix 1: the ن pushes, «كل» drops to line 2, green length bars equal, ن تمام → fix 2: box widens (px readout), ن stretches its arms; then size 64 → 58 pt, ن shrinks → fix 3: «خصومات» → «خصم», one balanced line, gold underline (the one gold element), ن laughs → question + 0 / 3 / +10 + button, ن hops.

## v3 (29 Nov, 21:00 · NORI: alignment, background, animation)
- **Video:** `reel-lonely-word-v3.mp4` · **Cover:** `cover-v2.png` (older files kept).
- Same new style as reels/2026-11-29-a v2: board + camera, flying words, the camera pushes in on the lonely word with a red hand-drawn ellipse, mind-map 1 → 2 with green length bars / readouts / ticks, fix 3 on a full-gold circle wipe («خصومات» → «خصم», one line), dark question with 0 / 3 / +10.
- Background `tools/reel-glass.js` (NORI's refs). The ن composited by the same `comp.py` (same keys and spot).
- Source: `src/reel-v2.src.html`.

## v4 (29 Nov, 23:40 · NORI's brief: his photos, his backgrounds, calm, ن thumb-sized)
- **Video:** `reel-lonely-word-v4.mp4` · **Cover:** `cover-v3.png`. Source `src/v3/`.
- The «سفرة» poster uses NORI's real wrap photo; the title is real text re-broken by the browser for each fix.
- Backgrounds `tools/bg/`: prism → blur-warm → rays-black → grain-gold → rays-warm, one at a time with soft dissolves.
- «ن» thumb-sized on the base line: hops up and pokes the lonely word (red), pushes «كل» down, stretches for the wider box, shrinks for the smaller size, laughs at the fix, hops at the button.

## R2 (30 Nov · NORI's final, published)
- **Video:** `SUFRA_R2_1080.mp4` (NORI's final, 1080×1920, 30 s; the 720p phone export was removed on NORI's request 30 Nov, still in git history at 371643e) · **Cover:** `cover-r2.png` (new, designed separately: his poster photo with the text redrawn crisp, red ellipse on «المنيو», «كلمة وحدة / خرّبت شكل الإعلان كله / 3 حلول بسيطة»; script `src/cover-r2.py`).
- **Caption:** `caption.md` rewritten to follow his recording («مو حلو», «بروحها», «الباجي»).
- **Metricool:** Instagram Reel, Mon 30 Nov 19:00 Kuwait, on NORI's request in chat.
