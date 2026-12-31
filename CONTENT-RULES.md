# @nori.dsgn — weekly content rules

## FINAL DECISION (19 Dec 2026): there is no team
The «team» idea is cancelled: no agents, employees, roles, office or meetings. It is just NORI and Claude, plus a few scheduled tasks Claude runs (see meetings/2026-12-19-no-team.md). **No quality rule changes**: stage-2 style, real liquid glass, the reel 8-blocks method, the daily reel method, «العدسة» cover rules, the no-repeat check against content-log.md, every reel scored with nori-dash scoring/rubric.md (under 70 = rewrite), the full rules check before archiving, and all educational/dialect/banned-word rules stay exactly as written below. Wherever an older line below says a role (scorer, writer, reviewer, researcher…) does something, read it as «every piece goes through that check».

Read this, `README.md` and `BRAND.md` before designing anything.

## NORI's rule (20 Dec 2026): comment-keyword files go to Google Drive automatically — newest
- Google Drive (nori.dsgn@gmail.com) is connected. For every comment keyword, Claude uploads the file itself: one folder per file inside «NORI · ملفات كلمات التعليق», named `<publish date> · <keyword> · <file name>`, folder shared «anyone with the link» (viewer).
- Claude puts that folder link in the dashboard auto-reply rule (seed.json patches.dm_rules: `link_url` + `"active": true`) and switches it on. Everything is automatic; NORI no longer adds links or turns rules on (replaces the 14 Dec rule «NORI makes the PDF reply rule himself»).
- **The private message never asks for a story mention or tag (NORI, 31 Dec 2026).** It holds a greeting, what the file is, what is inside, and the link. Nothing else.
- Before switching on: open the folder link signed out and check the file is there.
- Never delete anything from Drive.

## NORI's rules (13 Dec 2026, decision note meetings/2026-12-13-schedule-and-usage.md) — newest, override everything below
- **Concepts come from NORI only.** Claude never proposes a concept post; the Tue concept «طيّة» is dropped.
- **3 carousels a week: Tue, Thu, Sat at 18:30 Kuwait**, in the stage-2 style with the REAL liquid-glass effect (refracts what is behind it, never frosted). Old-style carousels are not used; the 19 Dec «60 · 30 · 10» draft was rejected.
- **No repeated ideas:** every idea is compared (its points, not its title) with content-log.md before it is scored. A repeat is rewritten as a new idea and gets no score.
- **The dashboard schedules and auto-replies, replacing ManyChat and Metricool (Metricool was dropped completely on 14 Dec: nobody uses it, for scheduling or for numbers).** Finished posts go to the dashboard as drafts (seed.json patches: media, caption, publish_at, status "review") and wait for NORI's approval. Never "schedule": true without his word. Numbers come from the dashboard («مين جاب شنو»), which Claude reads from `numbers.json` on the `numbers` branch of nori-dash (see its README.md).
- Rhythm stays: 1 reel a day (3 full production + 4 lighter), no Claude → Figma reels, no two slots a day. Dashboard slot ids: `<day>_a` = the reel, `tue_b` / `thu_b` / `sat_b` = carousels.
- Scheduled tasks were re-timed so the weekly usage lasts with a 10% reserve (table in that decision note): (superseded on 19 Dec 2026: only the scheduled tasks listed in the decision above remain).

## NORI's rule (30 Nov 2026): seamless carousels with NORI Carousel — the designer prepares, NORI finishes

**NORI Carousel** (`tools/nori-carousel/`) is our Windows app for seamless carousels: one design that runs across all slides, so the swipe feels like one panorama. It runs only on NORI's PC. **The designer cannot open it**: the designer prepares a ready package, NORI opens it in the app, checks it and exports. Full user guide: `docs/nori-carousel-workflow.md`.

**When to use it**
- Only when the swipe itself carries the idea: a path or timeline that continues, a before → after that flows, one big object or scene that is revealed slide by slide, a concept presentation shown as one long board.
- Not by default. A normal carousel stays a normal carousel. Don't make two seamless carousels in a row (Creativity rules below).
- Fits the Saturday educational carousel and Tuesday concept posts. All other rules still apply: max 5 slides (concepts exempt), educational, one idea, no repeated points.

**What the designer delivers** (in `posts/<date>/<id>/seamless/`)
1. `panorama.png`: the full design at exactly **(slides × 1080) × 1440** px, sRGB. 3 slides = 3240×1440, 4 = 4320×1440, 5 = 5400×1440. Built in HTML like our other posts and rendered at exact pixels.
2. `panorama-notext.png`: the same panorama without the text, so NORI can retype or move text in the app.
3. `text.md`: every text block: slide number, position (x, y in panorama pixels), the exact Kuwaiti text, font (IBM Plex Sans Arabic / Inter + weight), size, colour, direction RTL.
4. Video, if any: the `.mp4` clips plus, in `text.md`, which slides each clip covers, its position and trim (start–end seconds), loop yes/no, sound yes/no. Max 60 s.
5. `01.png … 0N.png`: the designer's own exact cut of the panorama (slide i = x from (i−1)×1080 to i×1080). These are for NORI's approval page (ordered gallery with in-page download buttons) and as a fallback, not the final export.
6. `HANDOFF.md`: the short steps for NORI (below), filled in with this post's numbers.

**Design rules for a seamless panorama**
- Every slide follows the fixed identity on its own: watermark top-left of **each** slide (30px high, 80px from that slide's edges), safe margin **80px inside each slide**, one gold element per slide.
- **Slide 01 works alone**: the hook must be readable before anyone swipes. Each slide must make sense alone, because people see one slide at a time.
- Nothing important sits on a seam: no word, face, logo or key number within **60px** of a slide edge (x = 1080, 2160, …). Shapes, light, lines and backgrounds should cross the seams; that is the effect.
- Text that crosses a seam on purpose must be a design element (e.g. a huge word as background), never a sentence people need to read.
- No background change at a seam (no hard colour jump), unless the jump is the idea.

**Steps for NORI** (copy into `HANDOFF.md` and the dashboard work page)
1. Open **NORI Carousel** → **⫼ Auto-slice a wide image…** → choose `panorama.png` (or `panorama-notext.png` if he wants to retype the text).
2. Size **3:4**, slides = the number in `HANDOFF.md`, mode **Fill**.
3. If he used `panorama-notext.png`: add the text from `text.md` with **T** (direction RTL; load the font from `fonts/` if it is not installed). Add the video clips with **Ctrl+I** if there are any.
4. **P** to preview the swipe: seams continuous, slide 01 readable alone, text inside the safe area.
5. **Ctrl+E** → JPG (or MP4 for video slides). The files land in `Pictures\NORI Carousel\<project>_<date>\` as 01, 02, …; upload them to Instagram **in that order**.

**After NORI approves and exports**
- Archive the final exported files in `posts/<date>/<id>/` next to the package, and add the content-log row.
- Never schedule anything before NORI approves the final files. Never say a carousel was "exported with NORI Carousel" unless NORI did it.
- Don't change the tool's code as part of content work. Never commit `node_modules`, `out` or `release`.

## NORI's rules (29 Nov 2026, after the Sun reels) — override everything below

- **Alignment is the lesson, so it must be perfect in our own reels.** Every element sits on a clear grid: centred things exactly on x=540, pairs symmetric, labels and badges attached to their object on a fixed spot (never "somewhere near the corner"), equal gaps. No chip or badge floating at a random offset, no empty band under a window. Check every line's frame for alignment before showing NORI.
- **New background from now on (the concrete wall + light pools of 26 Nov is retired).** Modern, with a glass effect, blur and light noise. NORI is sending exact examples: follow them.
- **Animation must level up, not repeat.** NORI is sending Instagram reels whose animation he likes; study them and merge what fits our dark theme and identity before the next build. Don't reuse the same pop/whip/fade set reel after reel.

## NORI's rule (19 Dec 2026): no light streaks on printed products
- Any 3D product with printed words (can, bag, box, label) is rendered **matte with soft, broad light**. No hard white streaks or strip reflections crossing the print: they hurt the eye and cut the text (NORI on the «ملصق» can: «مؤذية»). Check every slide for this before sending.

## NORI's rule (15 Dec 2026): carousel style, inspired by @saoudalajme, in our identity

- One strong, realistic image fills every slide (real 3D or a real photo), never flat boxes. Each slide shows the example working, not only words.
- Our touch: 3D objects, real liquid glass, black + gold, IBM Plex Sans Arabic, the glass «ن» on the last slide. Never his orange, his layouts or his words.
- Short: headline of 2 to 4 words, 2 lines of text at most, 5 slides max. The last slide is worth saving and ends with the comment keyword + file.
- References: posts/2026-12-15/damj · posts/2026-12-17/idaa · posts/2026-12-19/tibaa (generator: posts/_generator/stage2-3d).

## NORI's rule (15 Dec 2026): «الزبدة والملف» — mandatory for every reel script, overrides everything below

NORI has repeated this several times and it kept being missed. A script that breaks it is rewritten before NORI sees it.

- **The gist only:** one complete, useful idea per reel. Never walk through all «3 خطوات». Steps, details and prompts live in the guide file.
- **Every reel ends with «علّق «كلمة» ويوصلك [the exact file] بالخاص».** One easy word, and say what is in the file. Never end on a question («آي ولا لا», «اكتب الرقم») instead.
- The same word is in the voice, on screen, in the first caption line and in the dashboard auto-reply rule. The file is ready before publishing.
- **Hook = a result or situation anyone understands**, not a tool name or a term. Write 3 hooks of 3 different types, pick the strongest; no repeated hook type in the same week.
- 25–35 s, 60–85 words. Still on «reel 8 blocks».
- **Script layout:** one numbered line per cut, Arabic block names, and no English word inside an Arabic line (it scrambles the reading order). Write it as it is said («كنترول جي»); on-screen English goes in its own separate line.
- Honest: no «جربت» and no number unless it really happened; the file holds exactly what was promised.
- Competitor research ranks a reel by views ÷ that account's own median (3x or more = study it). Take the idea and structure, never the words or look.
- Our own numbers: separate organic from ad views (Insights → Ad) before calling a reel a hit.

## NORI's rules (15 Dec 2026, later the same day)

- **Every script is delivered in the «سكربتات الأسبوع» page format**, never as plain text in chat. Template: templates/scripts-page.html (keep the layout, change the words).
- **One Instagram trial reel every day**, on top of the daily reel: simple, one fixed template, no paid generation. It tests the hook of the next day's reel. Source: reels/trials/2026-12-15-18/src/trial.html.

## NORI's rule (29 Nov 2026): reel scripts must be strong and easy to say — overrides everything below

- **No more «شوف…» / «شفت…» hooks.** NORI: the same «شوف هذا» opener has repeated since the account started. Never open a reel with شوف/شفت/هالبوست, and don't reuse the «X… بس Y» shape every time.
- **The hook is a reason to stay**, said in the first 2 seconds: what it costs him (his ad looks cheap, the client picks the wrong logo), a surprising claim, a number, or a question about his own work. Change the hook type every reel; check the last 2 weeks of hooks in reels/*/plan.md before writing.
- **Plain spoken Kuwaiti that a designer says out loud.** No technical or medical words that are heavy on the tongue («رسغ»، «مفصل»), no phrases that tangle («النص نص»). Read every line out loud before saving it; if you stumble, rewrite it.
- **Each line earns the next:** a small open loop (e.g. «والثالث، اللي محد يسويه…») keeps people watching. ~~The CTA asks for something easy to comment (a number, a yes/no).~~ Replaced 15 Dec 2026: the CTA is always a comment keyword that delivers a guide file (see below).

## NORI's rule (23 Nov 2026): our work supports the DESIGNER, not the marketer or the merchant — overrides everything below

- The TOPIC must be design: type, colour, layout, identity/logo, photos, print, tools, the designer's work with a client.
- No marketing topics: ad copywriting, offers, sales tactics. «لا تقول شنو فيه… قول شنو يسوي لك» (Mon 23 Nov) was rejected for exactly this.
- Talking to a shop or brand owner is fine as long as the topic itself is design (NORI, 23 Nov: Wed «صورة الستوك» and Thu «الترند باللوقو» stay as they are).
- Every post in the dashboard week plan must be linked to its full idea (what it is, the points, what the designer gets) so NORI understands it from the dashboard alone. Before any new idea, check the dashboard ideas (upcoming + used) and this log; compare the points inside, not just titles.

## NORI's rules (6 Nov 2026 decisions) — newest, override everything below where they conflict

A. **Educational shift (Kuwait Decree Law 10/2026 on digital commerce).** Until 31 Jan 2027 the account leans **educational** (about 70% teaching / 30% his work), not the old 70/30 marketing split. From **1 Feb 2027** it is **100% educational** until NORI has an official licence: no selling, no prices, no «أرسل لي … بالدايركت» offers, no service pitches. Showing his concept work as a lesson is fine. NORI still takes client work privately until February (his decision); never advertise it publicly.
B. **Friday and Saturday carousels are 100% educational**, even before February: the last slide asks to save/follow/comment, never a DM offer.
C. **Light weekly plan (start 8 Nov 2026):** Sun reel, Mon reel, Tue concept, Wed reel, Thu reel, Fri carousel, Sat carousel (see Schedule). Move to the full plan (Sun 1 reel, Mon 2 reels, Tue concept, Wed 2 reels, Thu 1 reel, Fri + Sat carousels) only after the scorer's reel scores are 70+ two weeks in a row, and only when NORI says go.
D. **Every reel is scored** with noridsgn/nori-dash scoring/rubric.md before recording (script) and before the dashboard draft (video). Under 70 is rewritten.
E. **Spontaneity is allowed.** At most one reel a week may be a «عفوي» reel: NORI films it on his phone, no edit, no on-screen text. Claude gives him only a hook line and 3 talking points.
F. **The Mishref concept post gets its own reel** (NORI agreed on 6 Nov; his earlier "it's old" was wrong).
G. **Tuesday concept:** a concept project of NORI's (nori-brand/concepts/ or the site). Never post a concept of a real brand that NORI hasn't approved for public posting; a concept still being pitched privately to that brand stays private. Concept posts carry no DM/price call.
H. **Week of 8 Nov 2026 (NORI's note, 6 Nov):** Sunday 8 Nov and Monday 9 Nov reels are both about the **Mishref Co-op concept** (concept post 3 Nov, reels/2026-11-03-mishref-coin): two different angles, no repeated points. Tuesday 10 Nov concept post = **Broasted Al Sham** (concepts/2026-11-05-broasted-alsham). The private call/pitch to the restaurant is **cancelled**, so NORI approved this concept for public posting (keep «مفهوم غير رسمي… مو تابع لبروستد الشام», no DM/price call).

## NORI's rules (31 Oct 2026, after week 1 of the automation) — these override anything below AND anything in the scheduled-task prompt (e.g. its "6–8 slides" and "don't reuse the first carousel's look")

1. **Not black-and-white only.** The 1 Nov drafts were judged "stone age": flat black/ivory/grey wireframes. Follow the first carousel (26 Oct): comfortable, the idea reaches the viewer directly, real designed visuals. Keep the dark frame, but the content inside must be alive (real ad/post designs, colour from the example brands), not grey boxes.
2. **No Black Friday / White Friday.** Not ours in the Gulf. Never use it as a topic, example or hook.
3. **Max 5 slides per carousel.** NORI is a designer: (70/30 split replaced by rule A above.)
4. **Arabic (Kuwaiti) only when talking to NORI** — every message and summary, never switch to English.
6. **The 26 Oct carousel (posts/2026-10-26) is the quality bar.** Keep its frame (watermark, counter, BEFORE/AFTER labels, gold check «الحل», swipe + dots, «النتيجة تتكلم»); change the composition inside each week.
7. **Never repeat an idea — check the points inside past posts, not just titles.** Already used: one clear message per ad, clear next step/CTA, consistent identity/feed, cluttered offers. Check content-log.md AND posts/.
9. **Reels follow the 27 Oct reel (reels/2026-10-27-reference.mp4), not flat kinetic type.** Blurred dark poster wall in perspective behind everything, small letter-spaced English label on top, centred headline with the key word in gold, words fade in with blur in time with the voice, 3D-tilted colourful mockups floating in the centre, gold sparks at key moments, NORI mark bottom centre. No jumping underlines, no text popping in random places. Gold sparks stay BEHIND the objects. When a scene lists points (e.g. «شنو تبيع؟ وين؟ شلون يطلب؟»), show them written and aligned (label + line), never as floating chips. Voice must be bright and clear, not muffled: use reels/2026-11-02/src/voice-process.sh. Reel A 2 Nov v1 was rejected for exactly that (reels/2026-11-02/rejected-v1).
12. **Sync reels to the words, not the pauses:** run tools/asr.py on the cleaned voice and time every gold word, transition and key animation to its word's start.
11. **Stay on our dark theme and keep improving it.** A light «UI-demo» style (Pause 1.0 Flash test, reels/2026-11-02/rejected-experiment-ui-style) was rejected: "مو جونا". Don't switch styles; evolve the dark cinematic one.
10. **No location.** NORI works with clients everywhere, not only Kuwait: never write «بالكويت»/Kuwait in bios, captions, CTAs or as a hashtag (#الكويت). Kuwaiti dialect stays; the market is open.
8. **Archive everything in GitHub as you go:** nori-brand/posts/<date>/ (PNGs + HTML), reels in nori-brand/reels/<date>/.
5. **The site is for concept projects only.** Weekly post media may sit on noridsgn.com/content/<date>/ only as a temporary, unlinked host for publishing (NORI OK'd this until a better host is found). Never link it from any page. **Exception (NORI, 20 Dec 2026):** the home page also carries the «الملفات» section: every comment-keyword file, in sections NORI defines, each tied to the video it came from (its cover and link), shown as soon as that video is out. Managed from the dashboard (dash → «الموقع»); see meetings/2026-12-20-files-library.md.


## Schedule (Asia/Kuwait) — light plan from 8 Nov 2026

| Day | What |
| --- | --- |
| Saturday 16:42 | Prep run for the coming Sun–Sat: two carousel ideas + designs (Fri/Sat), four reel scripts, Tuesday concept post |
| Sunday | Reel 1 |
| Monday | Reel 2 |
| Tuesday | Concept post |
| Wednesday | Reel 3 |
| Thursday | Reel 4 |
| Friday | Carousel (100% educational) |
| Saturday | Carousel (100% educational) |

Reels can share an idea with a carousel, but never repeat its layout. Two ideas per week minimum; no idea or inner point repeats.

## Identity — fixed on every post

- Background `#0E0E0E`, text ivory `#F2F0EB`, secondary `#8A8A8A`.
- **One gold element per design** (`#C9A45C`).
- IBM Plex Sans Arabic for Arabic, Inter for English and numbers.
- Watermark top-left, 30px high. Safe margin 80px. Canvas **1080×1440**.
- Voice: Kuwaiti dialect, short, talks about results. Never use non-Kuwaiti words (e.g. «سوا» → «مع بعض»).

## Carousel structure — fixed (from the first carousel, 26 Oct 2026)

1. **Hook slide**: a problem the client feels (money, time, results).
2. **Body slides**: before/after or steps, one point per slide.
3. **Practical application slide**: show it applied for real. People liked this most.
4. **Last slide**: question for comments + DM call to action.

Total: **5 slides max** (see NORI's rules above).

Caption: hook line, «اسحب…», question for comments, DM line, one English line, hashtags.

## Creativity — changes every time

- New idea and topic every week; check `content-log.md` and never repeat a topic.
- New composition: where the gold element sits, how the comparison is shown, how text is laid out.
- Never copy a previous post or a reference. Take the idea, not the look.
- Add something save-worthy (a checklist, a rule, a number to remember): the first carousel got reach and follows but few saves.

## Reels

- Kinetic Arabic typography / motion, same identity rules.
- Prepare everything: script, voice-over text, storyboard, timings. NORI records the voice-over and sends it; then edit and finish.
- **Headline lines in reels must breathe** (NORI 7 Dec: glued lines are a design mistake and tire the eye): line-height ≈ 1.48 at 62 px (tools/reel-kit/kit.css default now). Check the space between lines on every 3–4 line headline.
- **When a reel shows «the right way», the example itself must be right** (NORI 7 Dec: the headline moved into the safe area but sat off the circle; it must sit in the exact centre of its shape).
- **The «ن» in reels sits centred (x≈540, y≈1565) between the content and the account name, never in the Instagram buttons zone on the right** (NORI 7 Dec: earlier reels used H=(930,…) and it sat on the buttons).
- **Sound effects: use `sfx/` (Saoud SFX Pack + Ihsan Free SFX Pack, all CC0; Ihsan files start with `ihsan_`).** Pick from `sfx/README.md` (ready picks per moment + full index). SFX sit 12–18 dB under the voice-over; only on key moves, not every animation.

## Approval

Nothing publishes without NORI's approval. Carousels go to the dashboard as drafts for review.

- Kuwaiti words only, no Saudi words: «تلفون» not «جوال».

## Stage 2 (from 10 Dec 2026)
- **Daily reel method** (approved 9 Dec, reference reels/2026-12-10-c): script in NORI's words on «reel 8 blocks» (hook for scrollers, clear open loops, no deep details) → NORI records standing, energetic → one Gemini photo per line (copy-ready prompts, shared style suffix) used as the **backdrop**, while the hero is 3D motion that **reacts to each key word** → real refractive glass, glass «ن» in the ending → smooth overlapping transitions (no hard cuts) → white/gold word-timed captions, dark text inside light boxes → code SFX, −14 LUFS. Photos alone = rejected (v3).
- **Stage-2 cover «العدسة»** (approved 9 Dec): full-bleed reel photo, big liquid-glass lens in the centre, text right on one 96 px margin (brand label, two-tone title, one grey line, nothing else), everything straight, the «ن» complete below with a new pose each time. Rejected: frosted-glass panels, tilted cards, info chips, the static dot background. When NORI says «كفر», the team designs it on these rules without asking step by step.
- **Stage-2 rhythm (NORI's decision 11 Dec 2026, note meetings/2026-12-11-stage-2-plan.md) — overrides the 4-reels-a-day plan of 7 Dec:** **1 reel every day** (7 a week). **3 a week in full production** (the daily reel method above) **+ 4 lighter reels** (a real design broken down on screen, or a spontaneous phone reel). All 7 go through «reel 8 blocks» and the scorer; a strong reel = a strong hook and idea, not heavier production. Pillars to start with: **real design breakdowns · AI in design · real designer work** (the client-project series is promised in the 10 Dec caption and comes back later, when NORI decides). Daily engagement comes from **one Story a day** (poll, question, behind the scenes), not from extra reels.
- **Captions: never #الكويت** (rule 10). Slipped through on 30 Nov and 10 Dec: every caption's hashtags are checked before the dashboard draft.
- **Numbers for a boosted reel come from Insights inside the Instagram app**: exports like the dashboard's can count organic only (11 Dec: «المستوى الثاني» showed 338 organic views; the app showed 19,263 views, 81 follows with the ad).
