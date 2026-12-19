# Carousels 22 · 24 · 26 Dec 2026 (stage-2 3D + liquid glass)
- `tex.py` builds the print textures (HTML → PNG, the HTML is in `tex/`) · `sc.py W H SPP mode out` renders the Blender scenes (`pip install bpy`; modes: bags coat unc kraft card sheets box boxbag can_bad can_side can_good can_back; card + sheets are rotated 180° after render) · `car.py` lays out the slides with Playwright and real refracting glass (`comp.glass`).
- ~1 min per 1080×1440 render at 40 spp on 2 cores.
