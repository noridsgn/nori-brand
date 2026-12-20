# 20 Dec 2026 — Decision: the file library on the site, managed from the dashboard (NORI)

## Why
Followers kept asking where to find the old files (the ones sent by comment keyword). NORI asked an expert (voice notes, 17 Dec); the expert's answer: a hidden admin page that controls the site, where a title + link (or an uploaded file) is added and shows on the home page, backed by a database.

## What NORI decided (20 Dec)
1. **The admin page is a section in our dashboard**, not a new Supabase project: the dashboard is already locked to NORI, already has a database, and already holds every keyword file in the auto-reply rules.
2. **The files show in a section on the home page of noridsgn.com** (this changes «the site is for concept projects only»: concepts + the files section).
3. **A file shows right away**, the moment its video is out (no waiting week).
4. Sections are NORI's own, and every file is tied to the video it came from, so a visitor knows which video a file belongs to.

## What was built
- nori-dash: view «الموقع» (globe button): sections, files, add/edit/hide/pin, link each file to its video, upload a PDF/ZIP. Files come in by themselves from the auto-reply rules. Public feed: dash.noridsgn.com/pub/files.json. Details: nori-dash README «أدمن الموقع».
- nori-site: home page section «الملفات» (`#files`) reading that feed, built on branch `files-section`; **live on main since 20 Dec 18:55** (NORI said «انشره الحين»; checked on the live page: 11 files, covers load).

## Rules that follow
- Every comment-keyword file prepared with a rule also gets its section and one-line note (nori-dash seed `patches.files`).
- The keyword must appear in the caption inside «» exactly as in the rule: that is how a file finds its video by itself.
- What NORI edits by hand in «الموقع» is never overwritten.
