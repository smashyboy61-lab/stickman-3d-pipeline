# G2 Report — Previs package for "The Ruined King" (36.0 s, 1080x1920, 30 fps)

Gate status: **G2 delivered — waiting for "G2 approved"**. G3 (first 15 s with captions + audio) is **not** started. G1 tech test and the old 2D engine/videos are untouched.

## 1. Artifact index (all in `proof/g2/`)

| # | Deliverable | File(s) | Status |
|---|---|---|---|
| 1 | Story + beat sheet | `G2_STORY.md` | DONE |
| 2 | Shot list table (18 segments, 17 camera setups) | `G2_SHOTLIST.md` | DONE |
| 3 | Character sheets (3D renders, PNG) | `characters/hero_sheet.png`, `characters/rival_sheet.png`, `characters/guard_sheet.png`, `characters/old_king_sheet.png` (2160x3045 each) | DONE |
| 3b | 3-angle pose checks (feet planted / no floating) | `characters/{hero,rival,guard,old_king}_posecheck_3angles.png` | DONE |
| 4 | World / set list (5 sets, plates 1080x1920) | `G2_WORLD.md`, `sets/set1_ashen_gate_dawn.png` … `sets/set5_restored_citadel_dawn.png` | DONE |
| 5 | 6 previs stills 1080x1920 PNG (real 3D renders + final typography) | `still_1_wide_establishing.png`, `still_2_low_angle_hero.png`, `still_3_closeup_reaction.png`, `still_4_action_impact.png`, `still_5_overhead.png`, `still_6_pullback_payoff.png`; clean untexted plates in `_plates/` | DONE |
| 5b | Contact sheet | `g2_contact_sheet.jpg` (1748x2112) | DONE |
| 6 | Text / style frame + safe-area copy | `text_style_frame.png`, `text_style_frame_safeareas.png` | DONE |
| 7 | Audio + text plan, draft SRT | `G2_AUDIO_TEXT_PLAN.md`, `draft_captions.srt` (17 cues, 0.0–33.0 s) | DONE |
| 8 | Render budget | `G2_RENDER_BUDGET.md`, `_plates/render_budget.json` | DONE |
| – | Video / audio mix / caption burn-in | – | **MISSING — on purpose: G3/G4 work** |
| – | Narration WAV, music bed, final SFX mix | – | **MISSING — G4 deliverable** |

Source: `scripts/player_g2.html`, `scripts/render_g2.py`, `scripts/g2_kit.py`, `scripts/g2_chars.py`, `scripts/g2_set1.py`…`g2_set5.py`, `scripts/g2_sets.py`, `scripts/g2_text.py`, `scripts/compose_g2.py`, `scripts/g2_preview.py`; scenes `projects/g2/{characters,sets,manifests}/*.json`.

## 2. Characters (rendered in stick-it v4, 540x960 studio tiles, 92 tiles)
| ID | Name / role | Silhouette + costume | Colours | Weapon / prop |
|---|---|---|---|---|
| hero | **The Ruined King** (hero) | broken 3-point gold crown, windswept dark hair, round leather pauldrons, crimson tunic, long crimson cape | crimson `#9e1c22`, leather brown, gold, red gem | notched steel broadsword |
| rival | **King Aldric the Gilded** (rival, scale 1.12) | tall 5-point crown with purple gems, black moustache, spiked gold pauldrons, gold chain, purple cape, kilt plates | royal gold, purple `#682c9c`, plum, gold trim | jewelled sceptre with glowing purple orb |
| guard | **Iron Halberdier** (guards; theme `rival` steel-blue, theme `hero` crimson army) | round steel helmet + red plume + gold nose band, big pauldrons, cuirass, greaves | steel blue `#466c96`, dark steel, plume red, gold | tall halberd, blue kite shield with gold rim + red gem |
| old_king | **The First King** (ancient spectral king, scale 2.35 in S5) | tall 9-point floating crown, long pale beard, hollow glowing eyes, long teal spectral cape, tall (1.35× hero) | teal `#6ed6d8`, cyan-white, old gold, pale teal beard | twisted staff with gold crown head |

The G1 cyan band is retired — the hero now has the crimson king design. Expressions use eye + brow shapes (rig `faceCtrl`: calm = flat brows/soft eyes/closed mouth; angry = brows down-in, narrowed eyes, grit; afraid = brows up-out, wide eyes, small pupils, open mouth).
Pose check from 3 angles (`*_posecheck_3angles.png`): idle, run, attack and hit were rendered from front / side / back — feet planted on the ground in every pose, cast shadows visible, no crouch-on-invisible-chair pose, no floating limbs.

## 3. Measured QA numbers
| Check | Result |
|---|---|
| Previs stills size / format | 6 × **1080x1920 PNG** (RGB) |
| Character sheets | 4 × **2160x3045 PNG**; tiles 540x960; pose-check sheets 4 × 1012x2514 |
| Style frames | **1080x1920 PNG** ×2 (plain + safe grid 90/120/320) |
| Caption font size | **78 px** (rule ≥ 56 px), Segoe UI Bold, sentence case, 1–3 words per cue |
| Title / end-card sizes | 62 / 96 / 57 px title lines (inside 900 px width, asserted); end card 230 px (style frame 150 px) |
| Safe area | all text inside 90 px sides / 120 px top / 320 px bottom — see `text_style_frame_safeareas.png` |
| Spelling gate | `compose_g2.py` prints `spelling gate: OK — all on-screen strings are in the approved list` (manual read also clean) |
| Shot count / setups | 18 segments (17 shots + end card), **17 distinct camera setups**, cuts every 1.2–2.6 s, no two consecutive shots with the same framing |
| Set scenes | 5 JSON scenes built from primitives/groups: 16–21 top-level nodes each, 1–14 actors, 4–5 dynamic lights, ~200 mapped PBR materials |
| Capture fps 1080x1920 (streaming, end-to-end) | s4 **3.74 fps**, s5 **2.89 fps** (in-page 3.97 / 3.28) — **no set below 2 fps** |
| Still-job fps (PNG, per job) | s1 1.43 · s2 1.31 · s3 2.12 · s4 0.92 · s5 0.73 (single-frame pipeline, not used for video) |
| Character tiles fps 540x960 | 4.0–5.5 fps |
| Estimated full render (1080 frames) | **≈ 7.5–9 min** incl. loads + post encode |
| Engine | byvasu/stick-it v4.0.0 `d938462` (MIT); quality ACES exposure 1.16, SSAO on; GPU ANGLE / Intel HD Graphics D3D11 |
| Export targets (G3/G4) | yuv420p TV range, 1080x1920, 30 fps CFR, H.264 High, AAC 48 kHz stereo, faststart, −14.0 LUFS ±0.5, TP ≤ −1.5 dBTP |

## 4. Checks run
- `scripts/g2_sets.py` → builds all 5 set JSONs (s1 18 nodes/1 actor, s2 21/1, s3 21/3, s4 16/7, s5 17/14).
- `scripts/render_g2.py projects/g2/manifests/sets.json --only s1|s2|s3|s4|s5` → all `[OK]`; plates + bench written.
- `scripts/g2_preview.py` montages reviewed for every plate (3 review rounds; fixes in `_patch_sets1.py`, `_patch_sets2.py` and follow-up patches).
- `scripts/compose_g2.py` → all artifacts written, safe-area asserts pass, spelling gate OK; outputs viewed (contact sheet, style frames, character sheets, pose checks, expression crops).
- Known console note: one 404 line in the harness console (favicon), harmless. One `ERR_CONNECTION_REFUSED` happened once when s3 ran right after s2; s3 re-rendered OK alone — the batch runner retries on the next G3 pipeline run.

## 5. Gate status
**G2 ONLY — STOP.** Not done and not started: frame-by-frame capture of the 17 shots, caption/chip animation, narration TTS, music/SFX mix, the 15 s G3 cut and the 36 s G4 master. Waiting for "G2 approved".

## 6. Known weaknesses (honest list)
- The tower "under construction" in S4 reads as a dark stepped ziggurat rather than scaffolding; the impact moment (shot 9) is weaker than shot 16, and still 4 uses shot 16.
- The storm vortex in S5 is made of chunky cloud spheres/torus rings — it reads stylized/balloon-like up close (shot 17).
- The distant colossus fortress in S3 shot 12 is a flat grey silhouette with teal window lights; it works as a background read but has little detail.
- Character expressions are limited to eyes + brows + mouth shapes; there are no eyelid meshes, so "angry" vs "calm" is a modest change at phone size.
- The `ambient_motes` particles near camera read as large soft bokeh discs in a few plates (S4, S5).
- Captions in the stills are static: pop-in/slide animation is planned for G3/G4, not shown in G2.
- `render_budget.json` holds only the last benched scene (s4); s1–s3, s5 figures in G2_RENDER_BUDGET.md come from the console logs of their runs.
- The end-card frame is a layout mock (text over the S5 plate), not a rendered 3D end-card shot.
- The draft SRT is not yet listened to against a recorded voice; cue timings may shift ±0.1 s in G3/G4 after TTS.

**Next approval needed: "G2 approved"** → then G3 (first 15 s: shots 1–9, 30 fps capture, captions + chips, narration + music/SFX first pass, MP4 with the required export settings).
