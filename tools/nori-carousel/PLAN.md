# NORI Carousel — Plan

## Milestones (Phase 1)

1. **Scaffold** — Electron + electron-vite + React + TypeScript, git, scripts.
2. **Core model** — project/layer types, aspect presets, slicing math, export naming, history (undo/redo). Unit tests.
3. **Editor** — Konva stage showing the whole strip, slide dividers, layers (image/video/text/shape), transform (move/scale/rotate/flip), multi-select, snapping, safe-zone overlay, zoom/pan, shortcuts.
4. **Panels** — tools (left), properties + layers (right), top bar; new-project dialog; auto-slice.
5. **Text & video** — shared Canvas-2D text renderer (Arabic shaping via Chromium, RTL, letter spacing that keeps joining), font picker (installed fonts + .ttf/.otf), video trim with thumbnail strip, mute/loop/audio-export toggle.
6. **Preview** — phone frame, swipe/drag, arrows, dots, playing videos.
7. **Export** — full-res Canvas 2D renderer per slide → JPG 95 / PNG; video slides composited by ffmpeg (static layer groups as PNG + video overlays on a shared t=0 timeline); progress + cancel; output folder.
8. **Persistence** — `.nori` zip (project.json + assets), autosave to work dir every 60 s, crash recovery.
9. **Quality** — export self-test (dimensions + seam continuity), error handling, README, build `.exe`.

## Phase 2 (later)
Brand kit, templates, PSD import (ag-psd), camera frames, Arabic UI, stitched preview export.
