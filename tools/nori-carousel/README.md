# NORI Carousel

A Windows desktop app for **seamless (connected) Instagram carousels**: one design that runs across 2–20 slides, so swiping feels like one panorama. It handles images, video, Arabic/English text and shapes. It works offline and needs no account.

## Run in development
```
npm install
npm run dev
```

## Tests
```
npm test             # unit tests: slicing math, export naming, save/load, undo, ffmpeg graph
npm run test:export  # exports a test project through the real pipeline and checks sizes + seams
```

## Build the .exe
```
npm run dist
```
The output goes to `release\`:
- `win-unpacked\NORI Carousel.exe`: runs directly, no install needed.
- `NORI Carousel-0.1.0-x64.zip`: the same folder as a zip. Unzip it anywhere, for example `C:\Apps\NORI Carousel\`.

There is no installer yet. Smart App Control (on in enforce mode on this PC) blocks the unsigned NSIS installer tools and changes to the exe. For the same reason the exe is kept byte-identical to Electron 45.2.3, which Windows accepts, and `asar` is off. See DECISIONS.md. Code-signing would allow an installer and a custom icon.

## Features (Phase 1)
- **New project:** slide count 2–20; 4:5 (1080×1350), 1:1 (1080×1080) or 3:4 (1080×1440); solid or 2-stop gradient background.
- **Layers on the whole strip:**
  - images (JPG/PNG/WEBP) and video (MP4/MOV), with drag & drop from Explorer
  - text with Arabic/RTL shaping, mixed scripts, installed fonts plus .ttf/.otf, size, weight, colour, tracking, line height, alignment and direction
  - rectangles and ellipses with fill, stroke and corner radius
- **Editing:** move, scale (Shift keeps proportions), rotate, flip H/V, opacity, duplicate, delete, lock/hide, z-order, multi-select (Shift/Ctrl-click or marquee) and group move.
- **Layers panel:** rename by double-clicking, drag to reorder, visibility, lock.
- **Guides:** slide dividers; snapping to slide edges and centres and to other layers (hold Alt to bypass); Instagram safe-zone overlay.
- **Auto-slice:** drop one wide image and it is fitted (fill or fit) and split across N slides, or Auto picks N from the image ratio.
- **Undo/redo:** 200 steps.
- **Zoom/pan:** Ctrl+scroll, Space+drag, fit to screen.
- **Shortcuts:** Photoshop-style.
- **Preview:** phone frame with swipe/drag, arrow keys and dots; videos play.
- **Video:** trim on a thumbnail strip, sound on/off in the editor, loop, audio on/off for export.
- **Export:** files numbered 01, 02, … into `Pictures\NORI Carousel\<project>_<date>\`, then the folder opens.
  - Image slides: JPG q95 sRGB or PNG.
  - Video slides: MP4 H.264/yuv420p/AAC, 30 fps, exact pixels, frames aligned across slides.
  - Progress bar and Cancel.
- **Project files:** `.nori` save/open, autosave every 60 s, crash recovery.
