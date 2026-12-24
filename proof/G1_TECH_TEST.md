# G1 — SETUP + 5–8 SECOND 3D TECH TEST (stick-it v4, true 3D)

Date: 2026-12-24 · Status: READY FOR YOUR APPROVAL (G1 only; G2/G3/G4 not started)

## Engine used

| | |
|---|---|
| Engine | **byvasu/stick-it** v4.0.0 — https://github.com/byvasu/stick-it |
| Commit | `d9384626eb42e3de51387ef55942b8374d6bec72` (main, 2026-12-25) |
| License | MIT (Copyright (c) 2026 Vasu (byvasu)) |
| Local path | `C:\Users\yahya\Documents\stickman-3d\stick-it` |
| Renderer | `scripts/render_3d.py` (Playwright -> Chrome 159 headless, 1 worker, `--gpu hardware`, libx264) |
| Scene source | `projects/g1-tech-test.json` |

### Proof lines (from `stick-it/packages/engine-3d/`, commit d938462)

- `rig3d.js:71-74`: `function makeOutlinedMesh(geo, mat, outlineMat, castShadow = true) { const mesh = new THREE.Mesh(geo, mat); mesh.castShadow = castShadow; mesh.receiveShadow = true;`
- `rig3d.js:314` — head is 3D sphere: `makeOutlinedMesh(new THREE.SphereGeometry(0.16, 18, 16), skinMat, outlineMat)`
- `rig3d.js:198,201,211` — torso: `CylinderGeometry(0.118, 0.104, 0.24, 14)`, `CylinderGeometry(0.148, 0.118, 0.30, 14)`, `CapsuleGeometry(0.075, 0.42, 6, 12)`
- `rig3d.js:560-563` — limbs: `makeArm(1,'L'); makeArm(-1,'R'); makeLeg(1); makeLeg(-1)` (articulated 3D groups)
- `locomotion3d.js:27` — `export function solveTwoBoneIK3D(root, target, l1, l2, poleDir = { x: 0, y: 0, z: 1 })`
- `stage3d.js:346-347` — `shadowMap.enabled = true; shadowMap.type = THREE.PCFSoftShadowMap;`
- `stage3d.js:_evalCameraPose` — real camera: pos, lookAt, focal length -> FOV, orbit, spline, followTarget/followOffset, trackTarget, dollyZoom.

### 2D tool replaced

- Old: in-house `door-under-bed/render/engine.mjs` (painter's-algorithm canvas on `@napi-rs/canvas`) with `drawStick` flat 2D figures billboarded to camera. Used by `kingdom-destroyed`, `slime-b4*`, `level-zero*`, `boot-rng*`, `the-*`, `door-under-bed`. Not deleted; kept.
- Primary from brief (`12valor/3d-stickman-animation-engine`, commit `24ada8f9…`, MIT) was installed and smoke-tested: its Styx character is a camera-facing card (`kit.mjs` `Character`: `rotation: [0, yaw, 0]`, `yaw = Math.atan2(cam.x - p[0], cam.z - p[2])`; body/head/limbs are 2D textures on planes). The 360° orbit proof `proof/primary-styx-orbit.mp4` shows the figure stays face-on for the full circle -> FAILS proof test (a). Switched to stick-it.

## Clip: `proof/tech-test-3d.mp4`

1080x1920, 30 fps CFR, 8.0 s, 240 frames, H.264 High, 13.99 MB, 13 986 kbps, no audio (tech test is silent by design).

| Shot | Time | Camera | Move | What it shows |
|---|---|---|---|---|
| s1_orbit360 | 0.0–2.8 s | `cam_orbit` | Orbit, radius 4.2 m, 15° -> 375° (full 360° in 2.8 s), 30 mm | One 3D character on a glowing ring: front -> side -> back -> front with volume, outline, cape swing |
| s2_walk_shadow | 2.8–5.6 s | `cam_walk` | Follow-cam dolly track around actor: offset [1.5, 0.8, 3.4] -> [-1.1, 1.35, 2.6], 32 mm | Same character walks 4.8 m (`walk_ik` foot-locked gait), cast shadow on plinth and cobblestone |
| s3_whip | 5.6–6.3 s | `cam_whip` | Fast orbit whip, -380°/s for 0.7 s (266° arc), 26 mm | Fast 3D move into the celebration pose |
| s4_pullback | 6.3–8.0 s | `cam_pullback` | 4-point 3D spline crane pull-back (1.15 -> 3.9 m height, z 1.3 -> 6.5 m), 24 mm | Wide pull-back reveal of courtyard, arch, lamps, trees, skyline |

## 3D Proof Test — measured on this clip

| # | Check | Result | Evidence |
|---|---|---|---|
| a | Character stays volumetric through 360° orbit, never a card | **PASS** | `stills/g1_000.jpg` (front), `g1_032.jpg` (side), `g1_064.jpg` (back, cape on the back); real sphere/cylinder/capsule meshes |
| b | Real cast shadows on ground/characters | **PASS** | `tech-test-3d/still_shadow_walk.jpg` (leg shadow on plinth), `g1_064.jpg` (ground shadow); sun `castShadow: true`, PCFSoft shadow map |
| c | Feet planted, no skating/floating/sinking | **PASS** | `qa_report_3d.json`: footSlide.ok=true maxDriftMeters=0 (tol 0.035); groundContact.ok=true maxGapMeters=0; interpenetration.ok=true |
| d | Camera physically moves in Z | **PASS** | orbit radius 4.2 m with 360° travel; follow-cam translates in X and Z; whip orbit 3.1 m radius; spline moves Y 1.15 -> 3.9 m and Z 1.3 -> 6.5 m |
| e | Key/fill/rim + AO | **PASS** | key warm directional `#ffd39a` 2.6 (shadows); fill cool directional `#6fa8ff` 0.5 + hemisphere; rim 2 warm point lamps `#ff9a3c` 3.8; spot accent 3.0; ACES Filmic, SSAO on, 59 PBR materials with normal/roughness/AO maps |
| f | Real 3D set, not painted backdrop | **PASS** | 23 3D nodes: cobblestone terrain, 6 beveled-box pillars + arch, 2 street lamps, 4 tiered-canopy trees, 2 shrub clusters, plinth, emissive ring, sky dome, hills, distant skyline, 70 motes |

## Measured QA numbers

- ffprobe: `1080x1920`, `30/1` fps, `8.000 s`, `240` frames, `h264 High yuvj420p (pc range)`, `13 986 kbps`, `13.99 MB`, no audio stream.
- Engine QA: `passed=true`, `visualOk=true`; axis180 ok, frustum ok, cameraOcclusion ok, contacts ok; renderQuality: ACES Filmic, exposure 1.08, ssao true, mappedMaterials 59/59/59/59; visualCritic: richNodeCount 21, rawTopLevelBoxCount 0, flatLowerVoidRatio avg 0.031, no blank frames (luma 76.5 / 71.4 / 59.1 at frames 0 / 120 / 239).
- GPU renderer string: `ANGLE (Intel, Intel(R) HD Graphics (0x00000152) Direct3D11 vs_5_0 ps_5_0, D3D11)` — hardware WebGL via D3D11, 1 worker, 4.37 fps capture, 65.4 s wall time (54.9 s GPU worker time).
- Scene-cut check (threshold 0.15): timestamps `0.033, 0.067` (start-up luminance ramp, not cuts), `2.8`, `5.6`, `6.3` -> 3 real cuts = 4 camera setups. 18.8 cuts per 30 s equivalent.
- Freeze check: 0 identical runs >= 2 frames; longest near-static stretch = 1 frame (0.03 s); min diff 1.13, median 20.8.
- Loudness: not measured (silent clip; audio comes at G3).
- Captions: none in G1.

## Deliverables for this gate

- `proof/tech-test-3d.mp4` — 1080x1920 30 fps tech test (8.0 s)
- `proof/tech-test-3d-contact-sheet.jpg` — 6-frame contact sheet (frames 0, 32, 64, 104, 175, 222)
- `proof/tech-test-3d-poster.jpg` — poster frame
- `proof/stills/g1_000.jpg`, `g1_032.jpg`, `g1_064.jpg`, `g1_104.jpg`, `g1_175.jpg`, `g1_222.jpg` — 6 full-resolution stills, 4 different shots
- `proof/tech-test-3d/qa_report_3d.json`, `proof/tech-test-3d/qa_video.json`
- `proof/primary-styx-orbit.mp4`, `proof/primary-styx-orbit-sheet.jpg`, `proof/primary-styx-smoke.mp4` — why the primary engine was rejected
- `projects/g1-tech-test.json`, `scripts/qa_video.py`, `scripts/verify.sh`, `TOOLS.md`

## Known weaknesses in this G1 clip

1. Ground shadows read weak on the dark cobblestone in the walk shot (the cast shadow is clearest on the lighter plinth).
2. The background skyline is a modern city, not a fantasy kingdom; it will be replaced by the kingdom set at G2.
3. Walk start/end are soft (sine ease) so the first and last ~0.4 s of shot 2 read as a slow lean before full stride.
4. `yuvj420p` full-range from the stick-it encoder; the final G4 export will be converted to standard `yuv420p` with AAC audio and loudness normalized.

## Gates not started

- G2 story + shot list + 6 previs stills: NOT STARTED
- G3 15-second proof (hook + captions + audio): NOT STARTED
- G4 full render + QA report: NOT STARTED
