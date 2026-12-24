# TOOLS.md — 3D stickman pipeline (switched 2026-12-24)

All third-party tools are cloned next to this file. Their checkouts are ignored by git;
the exact commit is pinned below. Episode sources and proofs live in `projects/` and `proof/`.

## Installed engine (true 3D)

- **byvasu/stick-it** — https://github.com/byvasu/stick-it
  - Version: 4.0.0 (README badge / CHANGELOG)
  - Commit: `d9384626eb42e3de51387ef55942b8374d6bec72` (main, 2026-12-25, "Feature Keep the Door Open and simplify the README")
  - License: MIT (`stick-it/LICENSE`, Copyright (c) 2026 Vasu (byvasu))
  - Local path: `C:\Users\yahya\Documents\stickman-3d\stick-it`
  - Mode used: `packages/engine-3d/` (Three.js + Rapier3D). Characters are built by `rig3d.js` from real 3D geometry: `SphereGeometry` head, `CylinderGeometry`/`CapsuleGeometry` torso and limbs, 5-finger capsule hands, 3D eyes, clothing, ink outline mesh, `castShadow = true`, `receiveShadow = true`.
  - Camera: `stage3d.js` `_evalCameraPose` (pos/lookAt/fov, orbit, spline, followTarget + followOffset -> camera dolly/track, trackTarget, dollyZoom).
  - Renderer: `scripts/render_3d.py` (Playwright + installed Chrome 159, headless, frames -> FFmpeg).
  - Python env: `C:\Users\yahya\Documents\stickman-3d\pyenv` (Python 3.12.16, numpy, scipy, pillow, imageio-ffmpeg, playwright).

## Evaluated and rejected (did not pass the 3D Proof Test)

- **12valor/3d-stickman-animation-engine** (primary from the brief)
  - Commit: `24ada8f9cbd23d0c3882da3f1ccc1987e8cecfbc` (main, 2026-12-21)
  - License: MIT (`3d-stickman-animation-engine/.claude/skills/claude-3d-animated-shorts/LICENSE`)
  - Local path: `C:\Users\yahya\Documents\stickman-3d\3d-stickman-animation-engine`
  - Installed and smoke-tested OK (120 frames, 432x768 preview). BUT the Styx characters are camera-facing textured cards: `styx/local/kit.mjs` `Character` sets `rotation: [0, yaw, 0]` with `yaw = atan2(cam.x - p[0], cam.z - p[2])`, and parts come from 2D textures (`headTex`, `bodyTex`, limbs via `Part` planes). `litCharacters: true` only adds spherical/cylindrical normals to those cards (`styx/characters.mjs` `applyLitStyxShaders`).
  - Proof: `proof/primary-styx-orbit.mp4` + `proof/primary-styx-orbit-sheet.jpg` (camera circles 360 degrees, the figure stays face-on the whole circle), `proof/primary-styx-smoke.mp4`.
  - Result: fails 3D Proof Test (a): it never shows side or back volume and billboards to the camera. Switched to stick-it.

## Ignored in git

- `3d-stickman-animation-engine/`, `stick-it/` (third-party checkouts, pinned above)
- `pyenv/`, `proof/**/frames/`, `proof/**/_raw.mp4`, `proof/**/_ref/pv_*`, `proof/g2/characters/tiles/`, `*.log`

## Re-render commands (from the `stick-it` folder)

```bash
../pyenv/Scripts/python.exe scripts/validate.py ../projects/g1-tech-test.json
../pyenv/Scripts/python.exe scripts/render_3d.py ../projects/g1-tech-test.json --out ../proof/tech-test-3d --format mp4 --gpu hardware --workers 1 --encoder x264 --no-audio
```

## G2 harness (stick-it v4, not modified)

- `scripts/player_g2.html` — G2/G3 page that imports `stage3d.js` from `/stick-it/packages/engine-3d/` and exposes `window.G2` (shoot jobs with camera override, face modes calm/angry/afraid/smirk/smile/gasp/grit, hide/show, bench). Served from the project root by `scripts/render_g2.py` (Playwright + installed Chrome, ANGLE D3D11).
- `scripts/render_g2.py` — manifest runner: `{report, scenes:[{name, scene, jobs:[{frame,out,face,camera}], bench}]}`; `--only <name>`.
- `scripts/g2_kit.py` — 3D building kit (beveled boxes, cylinders, torus, emissive strips, towers, banners, braziers, floating kingdoms, lights, sky, actors).
- `scripts/g2_chars.py`, `scripts/g2_set1.py`…`g2_set5.py`, `scripts/g2_sets.py` — builders for `projects/g2/characters/*.json` and `projects/g2/sets/*.json`.
- `scripts/g2_text.py` — the single source of typography (title, notification chips, captions 78 px, end card, safe-area grid 90/120/320) + `ALL_TEXT` spelling-gate list. Reuse in G3/G4.
- `scripts/compose_g2.py` — composes the 6 previs stills, 4 character sheets + 3-angle pose checks, text/style frames, contact sheet, set plates and `proof/g2/draft_captions.srt`.
- `scripts/g2_preview.py out.jpg cols tile_w imgs…` — montage preview helper.
