# G4 Report — full 36.0 s (shots 1–17 + end card) — v3 FINAL MASTER (audio-fixed)

## Final status

- **FINAL MASTER = v3 = `G4_full_36s_1080x1920.mp4`** (69,120,873 bytes, 1080 frames, 36.000 s, 1080x1920, 30.0 fps CFR). Audio-fixed; video stream bit-identical to v2. Use this file only.
- Re-rendered range: global **f774–905** only (S5 local 114–245). Unchanged: **f0–773** and **f906–1079** (shots 1–14, shot 17, end card), reused from the accepted frames.
- Final loudness, measured on the MP4 (ebur128=peak=true on the AAC): **-14.2 LUFS** integrated, true peak **-2.0 dBFS**, LRA 3.1 LU.
- Audio DC offset on MP4 (astats): **-9e-06** (limit 0.001); flat factor 0.0; true peak -2.030625 dBFS; 1728000 samples.
- Video stream SHA-256: v3 = 57d52eff0d1276b212a537310bd372628caf84d501fd72984c4d6f11f8aa6a68 == v2 = 57d52eff0d1276b212a537310bd372628caf84d501fd72984c4d6f11f8aa6a68 -> **identical: True**.
- Shot 3 VO: text "It was destroyed." (caption "destroyed."), dur 0.678 s, active 0.46 s, 1 speech run; placeAt 3.86 s (slot 3.8-5.6 s).
- Superseded archives (do not use): `archive/G4_full_36s_v1_superseded.mp4` (v1), `archive/G4_full_36s_v2_superseded.mp4` (v2). Final copy also at `final/G4_full_36s_1080x1920.mp4`.
- GitHub mirror (docs/JSON only, MP4/PNG stay local): `smashyboy61-lab/stickman-3d-pipeline` branch `main` — v2 commits acc0688, 27fcbe9, 474e402, 3a2e46d; v3 commits 5711257, 7896646, 0a8956a; the final-master docs commit is the latest commit on main (also in `G4_QA.json` → `final_master.mirror`).

## Audio fix v3 (audio-only; video stream untouched)

- Shot 3 VO re-synthesized (Kokoro sid 17, lex us, length-scale 0.84): "Destroyed!" (0.35 s, 0.16 s active) rejected; "Destroyed" (no period) rejected by TTS (OOV); "It was destroyed." accepted (0.678 s, 0.55 s active raw / 0.46 s after HPF, one run). Caption stays "destroyed."; placeAt 3.86 s.
- 25 Hz 2nd-order Butterworth high-pass (sosfiltfilt, axis=0) applied to every VO line and to the final mix; DC offset removed (line 3 +0.02986 -> ~0).
- Master gain trimmed -0.1 dB at mux: WAV master -14.0 LUFS / -1.9 dBFS -> MP4 -14.2 LUFS / -2.0 dBFS true peak, LRA 3.1.
- Remux used `-c:v copy`: video stream SHA-256 identical to v2 (see above). AAC 48 kHz stereo 192 kbps, faststart, 36.000 s, 1080 frames.
- `mix_norm.wav` written with the same content as final `mix.wav`.

## G4 fix pass v2 (accepted G4 + 2 targeted fixes: shot 15 staff, shot 16 blast core)

- Re-rendered ONLY S5 local frames 114–245 = global **774–905** (shot 15 = f774–833, shot 16 = f834–905): 132 raw frames at 2.05 fps in 64.49 s. Shots 1–14, shot 17 and the end card reuse the existing frames (global 0–773 and 906–1079); the audio mix and trims are unchanged (same `audio/mix.wav`, `_audio_trim.json`).
- `archive/G4_full_36s_v1_superseded.mp4` = old v1 film, **SUPERSEDED** (archive only, do not use; same 1080x1920 / 36.0 s / AAC specs).
- **FIX 1 — shot 16 blast core (f834–905; core f841–880).** The 3D engine fireball / smoke puffs / debris / scorch, the 3D grey puffs and the 3D blast_core are hidden (`g4_video.py` `applyVfxFix` + `g4_anim.s5_anim`); the blast is built in 2D post (`g4_video.post_shot16`) in strict layer order back → front: (1) 17 dark-grey lumpy smoke blobs — outer top, then a smoke column drifting up-right to f905; (2) 6 overlapping irregular orange puffs (lumpy polar outline, scale 0.60–1.30, opacity 0.85, slight random rotation per frame); (3) the white-hot core: opaque white-gold with bloom, pure white at the centre, never grey or dark, no hole at any frame. f841 = small white-hot point (r 11 px), f843–850 expanding to r = 205 px, holds to f863, f868–880 collapses to orange-gold and breaks into 170 orange embers. No dark red/maroon orb mesh remains (the engine fireball + debris are hidden). The existing gold shock arc (3D `blast_ring`, 0.4 → 12 m in 13 frames) and the engine spark bursts/embers (seeds 621/622/631/632, same startSec/timing) are kept; the shock ring emissive was lowered 3.2/3.6 → 1.7/1.9 so it stays gold and is never paler than the core. The 8 falling tower blocks (`fblock1..8`, spin) keep falling from f843 and rest through f905. A soft cut at y = 292 px keeps every puff/glow below the compact chip (y 140–278).
- **FIX 2 — shot 15 staff (f774–833).** The old rig-attached staff is removed from the S5 ghost; a slim standalone staff (`staff_g4`, 1.79 m: −0.86 m butt … +0.934 m finial top, shaft r 0.039 → 0.029 m) is anchored on the ghost's right hand (harness `staffGrip`) and kept parallel to the image plane (`camAlign`, tilt 0.0° at every frame). Ghost right arm re-posed to shoulder x −0.95 rad, abduction 0, elbow −0.25 rad (`g4_anim.S15_RIG`), so the hand grips at chest height. Shot 15 lens 26 → 24 mm (FOV 49.55° → 53.13°, +3.6°) to fit the staff inside the frame. Ghost face, hero, chip and caption are unchanged. Measured on frames 774/790/806/820/833: staff x 250–276 px, top tip y 749 → 581 (inside frame, 25 px below the left rose window ring at the tightest frame), butt y 1386 → 1448 (20 px above the caption block top 1468, 40 px left of it), grip y 1018–1080, width 24–33 px at the hand and 20–27 px at the top (was ~60–110 px), tilt 0.0°.
- Updated: `stills/G4_still_07_shot15.png` (f800), `stills/G4_still_09_shot16_blast.png` (f849); `stills/G4_still_08_shot16_preblast.png` moved from f842 to f839 (f842 now carries the first white-hot point); new `g4_shot15_staff_strip.png` (f774/790/806/820/834) and `g4_shot16_core_strip.png` (f841/843/845/848/853/862/880); `plates_s5/ghost_after.png` (f800) and `plates_s5/shot16_after.png` (f849, with the 2D blast FX); contact sheet regenerated (tiles f780/810/840/870/900 changed).

## Deliverables (proof/g4/)

- `G4_full_36s_1080x1920.mp4` — 1080x1920, 30.0 fps CFR, 1080 frames, 36.000 s, h264 High yuv420p tv/bt709, AAC 48000 Hz 2 ch 191 kbps, faststart=True, 69.12 MB, video 15.16 Mbps.
- `G4_captions.srt` (17 cues 0.0–33.0 s, end card has no cue) + `G4_caption_list.md`.
- `G4_contact_sheet_36.jpg` (36 tiles, 1 frame/s: f0, 30, …, 1050).
- `G4_poster_1080x1920.png` (shot 17 pull-back, title lockup + end-card lockup, spelling from the approved list).
- `stills/`: 11 full-res PNG stills (G4_still_01_shot9_impact.png, G4_still_02_shot10.png, G4_still_03_shot11.png, G4_still_04_shot12.png, G4_still_05_shot13.png, G4_still_06_shot14.png, G4_still_07_shot15.png, G4_still_08_shot16_preblast.png, G4_still_09_shot16_blast.png, G4_still_10_shot17.png, G4_still_11_endcard.png).
- `g4_shot9_flash_strip.png` (f456 / f457 / f458 / f462 / f480), `g4_shot15_staff_strip.png` (f774 / f790 / f806 / f820 / f834), `g4_shot16_core_strip.png` (f841 / f843 / f845 / f848 / f853 / f862 / f880).
- `G4_full_36s_1080x1920.mp4` = **FINAL MASTER (v3, audio-fixed)**; `archive/G4_full_36s_v1_superseded.mp4` = superseded v1; `archive/G4_full_36s_v2_superseded.mp4` = superseded v2; video stream identical to v2.
- `plates_s5/`: before/after — ghost (f800 updated), vortex, shot 16 (f849 updated), shot 17, shot 12.
- `audio/`: vo.wav, music.wav, sfx.wav, mix.wav (48 kHz stereo, 36.0 s) + lines/ + lines.json; `frames/` raw G4 renders; `_capture.json`, `G4_overlay_meta.json`, `_shot9_fx.json`, `g4_qa_video.json`.

## QA numbers (measured on the final MP4, G4_QA.json)

- Frames: 1080 H.264 packets, uniform PTS delta 0.0333 s (CFR=True), duration 36.000 s.
- Loudness (ebur128=peak=true on final AAC): integrated -14.2 LUFS (target -14.0 ±0.5), true peak -2.0 dBFS (limit -1.6), LRA 3.1 LU (min 3). WAV master -14.0 LUFS / -1.9 dBFS; mux trim -0.1 dB -> MP4 -14.2 LUFS / -2.0 dBFS.
- Audio master details (proof/g4/audio/, 36.0 s, 48 kHz stereo): D minor 104 BPM arc — mystery 0-11 s (pad + horn), wonder riser 11-20.4 s (arp + kick entering 17 s), tension drop 20.4-22 s (drone), heroic 22-25.8 s, storm peak 25.8-33 s (biggest at shots 16-17: brass + choir + layered drums + tom roll into 33.0), resolve on a D major chord at 33.0 s under the end card; longest quiet run 0.074 s (no gap > 0.3 s); last 300 ms cosine fade to silence. VO: Kokoro sid 17, 17 lines one per shot, hard stop 5 ms before each cut, 126-250 wpm, all fit inside their shot.
- Freeze: identical runs ≥ 2 frames = 0; longest run 1 frame(s); min frame diff 0.442 (135x240 luma).
- Scene detect (thr 0.10): 22 cuts = 18.3 per 30 s → [2.0, 3.8, 3.833, 5.6, 7.4, 9.4, 11.0, 13.0, 15.0, 15.233, 15.567, 17.0, 17.033, 18.8, 20.4, 22.0, 24.0, 25.6, 25.8, 27.8, 30.2, 33.0].
- GPU renderer: `ANGLE (Intel, Intel(R) HD Graphics (0x00000152) Direct3D11 vs_5_0 ps_5_0, D3D11)`.
- Capture fps per set: s2 3.71 fps (54 f, 14.56 s), s3 4.76 fps (48 f, 10.09 s), s4 2.55 fps (162 f, 63.61 s), s5 2.06 fps (330 f, 160.53 s), ec 2.08 fps (90 f, 43.32 s), s5_patch 2.05 fps (132 f, 64.49 s) — original capture 292.1 s; fix pass re-render (s5_patch 132 f) 64.49 s; compose+encode 224.2 s; total render wall time 580.8 s (shots 1–14, 17, end card reused from the approved G3/G4 frames; original G3 capture times are part of the s2/s3/s4 totals).
- End card: f990–1079 (33.0–36.0 s), fade in 0.267 s, text ['PART 2?', 'Like & subscribe', 'for more kingdom stories'], bbox [90, 430, 990, 990].

### Cut timestamps (frame-accurate)

| shot | frame | sec | caption |
|---|---|---|---|
| 1 | 0 | 0.0 | at sixteen, |
| 2 | 60 | 2.0 | mine was |
| 3 | 114 | 3.8 | destroyed. |
| 4 | 168 | 5.6 | zero towers |
| 5 | 222 | 7.4 | everyone laughed |
| 6 | 282 | 9.4 | so I trained |
| 7 | 330 | 11.0 | I found it |
| 8 | 390 | 13.0 | a rebuild system |
| 9 | 450 | 15.0 | level ten |
| 10 | 510 | 17.0 | level fifty |
| 11 | 564 | 18.8 | level one hundred |
| 12 | 612 | 20.4 | they saw me |
| 13 | 660 | 22.0 | my kingdom rose |
| 14 | 720 | 24.0 | someone noticed |
| 15 | 774 | 25.8 | too powerful |
| 16 | 834 | 27.8 | he's awake |
| 17 | 906 | 30.2 | it's coming |
| endcard | 990 | 33.0 |  |
| end | 1080 | 36.0 |  |

### Captions (17 cues) + chips

| shot | frames | caption | caption bbox | chip bbox (h) |
|---|---|---|---|---|
| 1 | 0–59 | at sixteen, | [340, 1469, 739, 1561] | [90, 452, 990, 644] (192 px) |
| 2 | 60–113 | mine was | [357, 1469, 723, 1552] | — (dropped) |
| 3 | 114–167 | destroyed. | [335, 1469, 745, 1570] | [90, 140, 990, 278] (138 px) |
| 4 | 168–221 | zero towers | [314, 1476, 765, 1552] | — (dropped) |
| 5 | 222–281 | everyone laughed | [201, 1469, 879, 1570] | — (dropped) |
| 6 | 282–329 | so I trained | [321, 1469, 758, 1552] | — (dropped) |
| 7 | 330–389 | I found it | [357, 1468, 722, 1552] | [90, 140, 990, 240] (100 px) |
| 8 | 390–449 | a rebuild system | [228, 1469, 851, 1570] | [90, 140, 990, 278] (138 px) |
| 9 | 450–509 | level ten | [373, 1469, 708, 1552] | — (dropped) |
| 10 | 510–563 | level fifty | [355, 1468, 726, 1570] | — (dropped) |
| 11 | 564–611 | level one hundred | [198, 1469, 883, 1552] | — (dropped) |
| 12 | 612–659 | they saw me | [300, 1469, 780, 1570] | — (dropped) |
| 13 | 660–719 | my kingdom rose | [208, 1469, 872, 1570] | — (dropped) |
| 14 | 720–773 | someone noticed | [214, 1469, 866, 1552] | — (dropped) |
| 15 | 774–833 | too powerful | [289, 1468, 791, 1569] | [90, 140, 990, 278] (138 px) |
| 16 | 834–905 | he's awake | [328, 1469, 752, 1552] | [90, 140, 990, 278] (138 px) |
| 17 | 906–989 | it's coming | [326, 1469, 754, 1570] | — (dropped) |

Safe areas 90/990 sides, 120 top, 1600 bottom — all caption/chip/end-card boxes inside: True. Compact chips only shots 15 and 16 (138 px tall, y 140–278); chips dropped on shots 9–14, 17 and the end card. SRT matches all 17 captions by shot number: True.

### Shot 9 fix evidence (f457 centre 638,352)

- f456: thin gold falling bolt (anticipation), f457: LOCAL radial flash, radius 420 px (glow sigma 200 px, zero outside 420 px), exposure gain ≤ +11 % at centre falling to 0 at the edges, 1 frame; bloom ring r 165/225 px; f458 residual 20 % of the glow + ring. Shake f457: dx 4.09 px, dy 5.59 px, roll 0.119° → 0 at f466. Ground annulus f457–464: r 0.3 → 3.5 m, alpha 0.95 → 0; 44 soft dust sprites (low, warm grey); 16 chunk puffs 0.15 s; 9 gold spark streaks; embers to f509.
- 3D side (g3_anim.py): 16 chunks 0.08–0.34 m, spin 80–540 deg/s random axis, fan 120–420° + 3 straight-up outliers, lifetime 0.50–0.90 s; beacon scale 0.3 → 1.0 over f457–462 ease-out; grey disc never shown.

## S5 watch list (visible in frames, before/after in plates_s5/)

- Storm vortex (shot 17): cloud-chunk canopy + rotating spiral streak layers + 7 lightning arcs, rotating 30°/s from t; no smooth balloon blobs.
- First King ghost (shots 15–17): dark teal core (0.36) + #0f9e97 emissive 0.28, additive BackSide fresnel rim shell, bright hollow eyes, aura shell from t ≥ 3.6 s, ragged cloth (11 strips), stands on the dais at scale 2.4; framed against a dark indigo panel between two small side rose windows (no ring tangling). Shot 15–16 staff: slim spectral staff (24–34 px) held at chest height, screen-vertical (tilt 0.0°), fully inside the frame below the left rose window and above the caption.
- Shot 16: 2D blast over the 3D plate — white-hot core (f841 point → f843–850 expanding → f868–880 collapse into 170 orange embers) in front, 6 lumpy orange puffs (scale 0.6–1.3, opacity 0.85) behind it, 17 dark-grey smoke blobs at the outer top / drifting up-right, 8 falling tower blocks with spin, 3D gold shock ring (0.4 → 12 m in 13 frames), engine spark bursts + embers (unchanged timing); no dark orb, no ring-brighter-than-core, no hole in the middle; blast below y = 292 px (chip clear).
- Shot 17: tower roof hidden at the blast, charred jagged broken top + smoke + embers; wider final pull-back ends at [0.3, 15.5, 36.5] so the damaged tower and the ghost share the frame.
- Shot 12: colossus fortress rebuilt with 3 depth layers, varied roofs/spires/gatehouse and teal window clusters.
- Shot 2: lighter pants, warm low kicker, closer low camera; legs read as two limbs in stride.

## Known weaknesses (final master v3, accepted)

1. Shot 16: the 3D gold shock arc at f850–856 is a large pale-gold ring that sweeps across the top of the frame behind the chip card (unchanged 3D ring timing). For those frames the biggest bright shape up top is the arc, not the fireball.
2. Shot 17: the staff is thicker than the slim staff in shots 15–16 (the old thick staff is baked into the reused shot 17 frames).
3. Shot 17: the storm vortex still reads as layered discs in some frames.

## Gate
v3 FINAL, audio-fixed. Video stream bit-identical to v2. Not uploaded or published anywhere. No further renders.
