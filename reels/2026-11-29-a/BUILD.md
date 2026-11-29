# Reel «القص يخرب الصورة» · built Sun 29 Nov 2026 (slot sun_a; plan.md kept)

- **Video:** `reel-crop.mp4` · 1080×1920 · 30 fps · 28.78 s · −14 LUFS
- **Cover:** `cover.png` (the bottle photo with a gold crop frame, «القص يخرب الصورة» centred in the 3:4 safe area)
- **Caption:** `caption.md` (the plan's caption, as asked)
- **Status:** Metricool draft for Sun 29 Nov 21:00 (draft: true), waiting for NORI's approval.

## No filming (NORI 29 Nov)
NORI sent his voice only. The "footage" is designed: a clean phone with the post of the fictional juice shop «قشرة» (scrolls in, blurs out, comes back for the before/after and the end) and a design-app crop window. Both product photos are drawn by us (`src/photos.html` → `photo-bottle.png`, `photo-hand.png`), no stock.

## What he said (on-screen text follows this, not the plan)
الصورة حلوة، بس القص يخربها · أول شي: المنتج يطالع يمين؟ خل الفراغ يمين، وحط الكلام فيه · ثاني شي: لا تقص الإيد من نصها، يا تبينها كلها، يا قصها واضح · ثالث شي: يا تقرّب وايد، يا تخلي فراغ، القص اللي بالنص يبين غلط · نفس الصورة ونفس الكلام… بس القص صار الصح · انت تقرّب ولا تخلي فراغ؟ اكتب لي بالتعليقات

Changed from the plan: hook «دفعت على التصوير، وقصّة غلط خرّبت كل شي» → «الصورة حلوة، بس القص يخربها»; «صار صح» → «صار الصح»; «اكتبها بالتعليقات» → «اكتب لي بالتعليقات» (button too).
ASR unsure: «غلط» (heard «خلط» twice), shown as «غلط».

## Build
`src/`: vo.wav (cleaned with reels/2026-11-02/src/voice-process.sh) → `cut.py` (pauses > 0.3 s → 0.24 s) → `tools/asr.py` on voice-tight.wav → `build.py` (word times into reel.src.html) → `tools/render.js reel.html <dir> 28.78 30 2 2` → tmix 60→30 fps + `mix.py` (sfx.json: snip on each crop move, error on the wrong crops, check on the right ones, swipe, chime on «صح», click on the button).
Scenes: phone feed lands on the bad post (bottle cut by the edge, text behind it) → red cut line «القص» + «قص غلط» → crop window: arrow from the neck, crop slides so the space is in front, text drops in (green) → hand photo: edge cuts the fingers (red ✕) → whole hand ✓ → clear cut at the forearm ✓ → 3 crops: close ✓ / airy ✓ / half-way ✕ → phone again, before/after swipe, «صح» in gold (the one gold element) → question + two choices + button, NORI mark.

## v2 (29 Nov, 21:00 · NORI: alignment, background, animation)
- **Video:** `reel-crop-v2.mp4` · **Cover:** `cover-v2.png` (v1 files kept).
- New style from NORI's references (reels/references/2026-11-29-animation.md): one big board under a moving camera (never cuts), words fly in from the side with motion blur, mind-map 1 → 2 → 3 joined by lines, hand-drawn strokes (red scribble, red ellipse, green ticks, green arrow), a full-gold circle wipe for «القص صار صح» (the one gold element), back to dark for the question.
- New background `tools/reel-glass.js` from NORI's 5 background refs: defocused warm/cool light, a prism light leak, halftone dot screen, grain, brushed-metal sheen. All generated; his images are not used.
- Alignment: every element is placed by its measured centre (`at()`), pairs symmetric around x=540, ticks on a fixed spot outside the card corner.
- Source: `src/reel-v2.src.html` → `build.py reel-v2.src.html reel-v2.html` → `tools/render.js` → same mix.wav.

## v3 (29 Nov, 23:50 · NORI's brief: his photos, his backgrounds, calm, ن thumb-sized)
- **Video:** `reel-crop-v3.mp4` · **Cover:** `cover-v3.png`. Source `src/v3/` (reel.src.html, comp.py, cover.html).
- NORI's real photos (sent in chat): hand holding the cup (point 1 mirrored so it faces right; point 2 as is), the cup on a ledge (hook, point 3, final).
- NORI's backgrounds `tools/bg/` one at a time, soft 1.1 s dissolve + slow drift, never a cut: rays-warm → rays-black → gradient-warm → grain-gold (his orange one recoloured to our gold) → halftone.
- Calm and straight: no tilts, no camera flights; thin base line, small label, the 3 points as a list top-right (active one gold), crop-tool view (photo dimmed, crop frame), ✓ / ✕ as thin strokes. Plex only. No music (NORI adds it).
- «ن» thumb-sized (scale .26), lives on the base line and walks / hops: looks at the cut, shakes red on «يخربها», points right and walks with the crop, hops onto the cut line on «نصها», visits each of the 3 crops, laughs on «صح», hops at the button.
