# G2 — Render Budget (measured on this machine)

**Machine / renderer:** Windows PC, GPU = `ANGLE (Intel, Intel(R) HD Graphics, Direct3D11)` via Chrome headless (`--use-gl=angle --use-angle=d3d11`), harness `scripts/player_g2.html` + `scripts/render_g2.py` (engine: byvasu/stick-it v4.0.0, commit `d938462`). Quality: ACES tone mapping, exposure 1.16, SSAO on, PBR procedural + normal + roughness + AO maps (~200 mapped materials per set), post-FX bloom.

## Measured capture rates (1080x1920, final lighting)

| Scene | Actors / dynamic lights | Scene load | **Streaming capture bench (in-page fps)** | **End-to-end fps** (frame → JPEG bytes → host) | Single-still jobs (PNG encode, fps) |
|---|---|---|---|---|---|
| s1 Ashen Gate | 1 / 4 | 5–6 s | not benched | not benched | **1.43 fps** |
| s2 Broken Crown Courtyard | 1 / 4 | 5–6 s | not benched | not benched | **1.31 fps** |
| s3 Aldric's Golden Terrace | 3 / 4 | 6.4 s | not benched | not benched | **2.12 fps** |
| s4 Rune Forge Yard | 7 / 5 | 6–9 s | **3.97 fps** (earlier run 4.95) | **3.74 fps** (earlier run 4.63) | **0.92 fps** |
| s5 Restored Citadel | 14 / 5 | 9.7–12.4 s | **3.28 fps** (earlier run 3.91) | **2.89 fps** (earlier run 3.05) | **0.73 fps** |
| Character tiles 540x960 (4 chars) | 1 / 3 | 3–4 s | – | **4.0–5.5 fps** | – |
| G1 tech test 1080x1920 (reference) | 2–3 / 3 | ~5 s | – | **4.37 fps** | – |

Raw machine log of the last bench: `proof/g2/_plates/render_budget.json` (s4 run). All numbers above are measured on this machine, not estimated.

**Why still jobs are slower than the stream:** each still job includes a seek to an exact frame + a full-quality PNG encode + base64 transfer + disk write; streaming capture (what G3/G4 will use) sends JPEG per frame without PNG encode.

## Estimated full render (36.0 s = 1080 frames @ 30 fps)

| Step | Estimate |
|---|---|
| Capture 1080 frames at the measured end-to-end rate, worst set (s5 2.89 fps) | 1080 / 2.89 = **374 s (6.2 min)** |
| Capture at the average of s4+s5 (3.3 fps) | **327 s (5.5 min)** |
| Scene loads: 5 sets × ~9 s | ~45 s |
| Post: captions/chips overlay + H.264 encode 1080p30 (~30–60 fps on CPU) | ~60–90 s |
| Loudness pass + AAC + mux + faststart | ~15 s |
| **Total planned full render (G4)** | **≈ 7.5–9 min** (one pass, no re-renders) |
| G3 (first 15 s, shots 1–9 = 450 frames, sets s1+s2+s3+s4) | ≈ **2.5–3.5 min** + post |

## Shots that could drop below 2 fps capture — and the plan
No set scene measured below 2 fps end-to-end (minimum = s5 **2.89 fps**). Watch list:

| Risk shot | Why | Mitigation if measured < 2 fps |
|---|---|---|
| Shot 17 (big pull-back, s5, 14 actors + vortex + explosion at 28.12 s) and shot 16 (tower hit) | Highest actor + light + particle count; explosion adds a 36× blast light + smoke puffs | 1) Keep only **one shadow-casting light** (key); set the other points/spots to no-shadow. 2) **Instance** the 12 guards (same rig/mesh, shared geometry + one material set) and the 6 obelisks. 3) Drop SSAO or bloom for those 2 shots only. 4) Fade out `ambient_motes` and vortex cloud spheres during the explosion frames. 5) Last resort: render those frames at 720x1280 and upscale to 1080x1920 in post. |
| Any shot after adding more dynamic lights | Each extra PointLight/SpotLight with shadow re-renders the shadow map | Cap dynamic lights at 5 per set (already done: 4–5 per set). |
| Shot 9 / 16 impact frames with `explosion_3d` | Particle + light spike | Radius ≤ 1.8, pre-warm one frame, shake 0.35–0.5×. |
| Character turnaround sheets (G2 only) | 92 tiles at 540x960 | Already rendered; not part of the video budget. |

## Speed-up levers (in order of value)
1. **Streaming capture** instead of per-job stills (3–4× faster per frame; G3/G4 pipeline).
2. **Fewer shadow lights** (1 shadow-casting key per set).
3. **Instancing** repeated guards / obelisks / blocks (shared geometry).
4. **Bake static lighting** into emissive/PBR materials for background towers and walls.
5. **720p preview passes** (0.44× pixel count → ~2× fps) for timing approval, then one final 1080p pass.
6. Parallel capture: two Chrome instances on two sets at once (measure first).

## G2 actual time spent (for the record)
- 4 character scenes (92 tiles, 540x960): ≈ 6 min capture + 1 rebuild after pose/cam tweaks.
- 5 set scenes, 24 review plates at 1080x1920: ≈ 3 min capture; 3 patch/re-render rounds ≈ 6 min.
- Typography + composition (`compose_g2.py`): ≈ 25 s.
