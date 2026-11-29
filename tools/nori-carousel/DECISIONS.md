# Decisions

**Konva (react-konva) for the editor, plain Canvas 2D for export.**
Konva gives hit-testing, drag, a ready transformer (scale/rotate handles, Shift = keep ratio, rotation snaps) and layered redraws, which saves a lot of code for the editor. Export uses one small Canvas 2D renderer (`render.ts`) at full resolution. Text goes through the same `drawText()` in both, so Arabic looks the same in the editor and the export.

**Layers live on the strip.** All coordinates are in strip pixels: slide *i* covers `x = i·W … (i+1)·W`. A slide is exported by translating the strip by `−i·W`, so every slide edge falls on a whole pixel. That gives no seams and no blur.

**Text: Chromium's canvas text stack.** It handles HarfBuzz shaping, bidi and mixed Arabic/English. Letter spacing uses `ctx.letterSpacing`, so runs are still shaped as a whole and Arabic joining is kept. Direction can be Auto (from the first strong character), LTR or RTL. Alignment can be Start, Left, Center, Right or End.

**Fonts.** Installed fonts come from the Local Font Access API (`queryLocalFonts`); main grants only that permission. You can also load `.ttf`/`.otf` files. They are copied into the project and registered with `FontFace`, and the family name is read from the font's `name` table. If a font is missing, the app warns you and uses Segoe UI/Arial instead.

**Proxies.** Images are decoded once (EXIF orientation applied) and kept as ≤2048 px `ImageBitmap` proxies for editing. Export decodes them again at full resolution. Measured with 10 slides and six 4K images: about 16.7 ms per frame while dragging, so 60 fps.

**Video export with ffmpeg compositing.** For each video slide:
- The renderer draws the static layers between video layers as transparent full-slide PNGs. The first PNG includes the background.
- ffmpeg stacks those PNGs with the video layers in their real z-order. Each video is scaled, flipped, faded, rotated and placed by its center.

Every slide's timeline starts at t=0 with the same trims, so frames line up across neighbouring slides. Output is H.264 High, yuv420p, BT.709-tagged, 30 fps, AAC 48 kHz stereo (silent track if there is no audio), with faststart. Duration is the longest video on the slide, capped at 60 s. A video shorter than the slide either loops (it is pre-trimmed, then `-stream_loop`) or holds its last frame (`tpad`).

**"Touched by a video"** means the rotated bounding box of a visible video layer overlaps the slide.

**Project file `.nori`** is a zip containing `project.json` and `assets/`. Media files are stored without compression, fonts are deflated. Saving writes to `*.saving` and then renames it, so an existing file is never half-overwritten. Opening extracts into a working folder under `%APPDATA%\NORI Carousel\work`. Missing assets show as red placeholders with a **Relink…** button.

**Autosave / recovery.** Every 60 s, if there are unsaved changes, the app writes `project.json` to the working folder plus `recovery.json`. A clean close deletes the marker. If it is still there at the next start, the start screen offers **Recover / Discard**.

**Undo.** Snapshot history of immutable project objects, keeping 200 steps. Slider drags, typing and arrow nudges are merged into one step.

**Export folder.** `%USERPROFILE%\Pictures\NORI Carousel\<name>_<YYYY-MM-DD>\` (the real Pictures folder, so it follows OneDrive redirection). If that folder exists, " (2)" is added instead of overwriting. A cancelled or failed export deletes its half-written folder.

**`webSecurity: false`.** The app is offline and only loads its own UI. This lets the renderer read project assets via `file://` (video seeking, canvas export).

**Instagram safe zone overlay.** A dashed box marks an 8% margin to keep text inside. Shaded side bands show what the 3:4 profile-grid crop hides on 4:5 / 1:1 posts.

**Electron is pinned to 45.2.3.** Smart App Control is on (enforce mode) on the build PC. It blocked the unsigned `electron.exe` of 45.5.0, which was only days old and had no reputation yet; 45.2.3 is allowed. For the same reason the packaged exe is not edited (`signAndEditExecutable: false`), so it keeps Electron's default icon. Editing it would change its hash and Smart App Control would block it. A proper fix is code-signing with a real certificate.

**Keyboard.** V move, T text, R/U rectangle, E ellipse, H hand (or hold Space), Ctrl+J duplicate, Ctrl+T free transform (handles are always on the selection), arrows nudge 1 px, Shift+arrows 10 px, Ctrl+[ ] z-order, Ctrl+Shift+[ ] to back/front, Ctrl+L lock, Ctrl+, hide, Ctrl+A select all, Ctrl+D deselect, Ctrl+Z / Ctrl+Shift+Z / Ctrl+Y, Ctrl+0 fit, Ctrl± zoom, Ctrl+; dividers, P preview, K play/pause, Ctrl+S / Ctrl+Shift+S, Ctrl+O, Ctrl+N, Ctrl+E export, Ctrl+I import, Del delete, Alt while dragging = no snapping.

**Packaging: `asar: false`, no installer.** With asar on, electron-builder writes an integrity hash into the exe on every build. That gives the exe a new fingerprint each time, and Smart App Control blocked it. With asar off, `NORI Carousel.exe` is byte-identical to the approved Electron binary. Smart App Control also blocks `makensis.exe`, so only the folder and zip targets are built.

**Long paths.** Windows can't start a program whose path is longer than ~260 characters. If the bundled `ffmpeg.exe` path is too long (the app sits in a deep folder), it is copied once to `%APPDATA%\NORI Carousel\bin\` and run from there.
