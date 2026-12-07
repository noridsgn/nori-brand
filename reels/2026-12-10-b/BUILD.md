# Voice reel «إنستغرام خرّب جودة تصميمك» · built Mon 7 Dec 2026 for Wed 9 Dec 12:00 (folder keeps its old date)
3-Dec method: NORI's voice + full animation, thumb «ن» centred (540, 1565, between content and account name, never on the buttons), black #0C0C0E + noise + one texture (bg-grain-gold). Gold = the PNG pill only (+ the end button). Video 1080×1920, 53.3 s, ~4.6 Mbps · cover `cover.png` (ن squinting, right of centre) · caption `caption.md` · voice `2026-12-10-b.m4a` (cleaned + long pauses cut, no words cut).
- **What he said (on-screen text follows it):** رفعت التصميم والكلام كله طلع مغبّش · إنستغرام يصغّر أي صورة أعرض من 1080، ولو فوق هذا يضغطها بعد · أول شي صدّر بالمقاس اللي يبيه، 1080 في 1440 للبوست · طبعاً هذا في آخر تحديث · ثاني شي التصميم اللي فيه كلام وايد صدّره PNG مو JPG عشان الحروف تطلع حادة · والثالث خل الألوان sRGB · ملف CMYK الألوان تطلع فيه غلط بالتلفون، وقلنا عن قبل إهو للطباعة · فالخلاصة كلام وايد PNG، ما فيه كلام وايد وفيه أشكال JPG · بس لا تنسى دايماً يكون sRGB · أرسل هالفيديو حق صاحبك اللي دايماً ينزّل البوست مغبّش
- He ended on «أرسل…», so the end button is «أرسله لصاحبك» (plan's CTA = send), not «اكتبها بالتعليقات».
- Scenes: «نقطة» post sharp in the design app → blurry on Instagram (red ring) → 4000 px box shrinks to 1080, vise squeeze + compression → Export dialog 1080 × 1440, 3:4 → «آخر تحديث» chip → PNG vs JPG text tiles → Color Profile sRGB ✓ / CMYK ✕ + two mini posts → summary card → send card.
- Photo: NORI's Gemini image (prompt in `gemini-prompt.md`), post built in `src/assets/post.html`; blurry / compressed / CMYK-dull versions made from it with PIL.
- Voice: light clean (highpass 80, afftdn, de-ess) then `src/cut.py` (pads 0.16 s before each chunk so soft first letters stay). SFX from sfx/ via tools/reel-kit/mix.py, under the voice; music: NORI adds it.

## v2 (7 Dec, NORI review)
- Headline lines were glued together: line-height 1.28 → 1.48, 62 px, block starts at y=276 (also the new tools/reel-kit/kit.css default).
- On-screen words re-checked word by word against his voice (second ASR pass): removed words he never said.
- 12-10-b: «ولو» → «لو», «صدّره» → «صدّرها», «فالخلاصة» → «في الخلاصة» (his words); PNG/JPG tiles moved 30 px down to keep the headline space; cover title line space 1.15 → 1.4.
- v3 (8 Dec, NORI): he said «لا، وفوق هذا يضغطها بعد» (not «لو»); «فالخلاصة» restored (v2 had changed it to «في الخلاصة» by mistake).
