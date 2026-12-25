# G4 Report — full 36.0 s (shots 1–17 + end card)

## Deliverables (proof/g4/)

- `G4_full_36s_1080x1920.mp4` — 1080x1920, 30.0 fps CFR, 1080 frames, 36.000 s, h264 High yuv420p tv/bt709, AAC 48000 Hz 2 ch 191 kbps, faststart=True, 68.74 MB, video 15.07 Mbps.
- `G4_captions.srt` (17 cues 0.0–33.0 s, end card has no cue) + `G4_caption_list.md`.
- `G4_contact_sheet_36.jpg` (36 tiles, 1 frame/s: f0, 30, …, 1050).
- `G4_poster_1080x1920.png` (shot 17 pull-back, title lockup + end-card lockup, spelling from the approved list).
- `stills/`: 11 full-res PNG stills (G4_still_01_shot9_impact.png, G4_still_02_shot10.png, G4_still_03_shot11.png, G4_still_04_shot12.png, G4_still_05_shot13.png, G4_still_06_shot14.png, G4_still_07_shot15.png, G4_still_08_shot16_preblast.png, G4_still_09_shot16_blast.png, G4_still_10_shot17.png, G4_still_11_endcard.png).
- `g4_shot9_flash_strip.png` (f456 / f457 / f458 / f462 / f480).
- `plates_s5/`: before/after — ghost, vortex, shot 16, shot 17, shot 12.
- `audio/`: vo.wav, music.wav, sfx.wav, mix.wav (48 kHz stereo, 36.0 s) + lines/ + lines.json; `frames/` raw G4 renders; `_capture.json`, `G4_overlay_meta.json`, `_shot9_fx.json`, `g4_qa_video.json`.

## QA numbers (measured on the final MP4, G4_QA.json)

- Frames: 1080 H.264 packets, uniform PTS delta 0.0333 s (CFR=True), duration 36.000 s.
- Loudness (ebur128=peak=true on final AAC): integrated -14.3 LUFS (target -14.0 ±0.5), true peak -1.9 dBFS (limit -1.6), LRA 3.9 LU (min 3). The WAV master was -14.0 / -2.0 / 4.0; the AAC encode raised the true peak to -1.6 dBFS, so the master was pulled down 0.3 dB at mux (proof/g4/_audio_trim.json) -> -14.3 LUFS / -1.9 dBFS.
- Audio master details (proof/g4/audio/, 36.0 s, 48 kHz stereo): D minor 104 BPM arc — mystery 0-11 s (pad + horn), wonder riser 11-20.4 s (arp + kick entering 17 s), tension drop 20.4-22 s (drone), heroic 22-25.8 s, storm peak 25.8-33 s (biggest at shots 16-17: brass + choir + layered drums + tom roll into 33.0), resolve on a D major chord at 33.0 s under the end card; longest quiet run 0.074 s (no gap > 0.3 s); last 300 ms cosine fade to silence. VO: Kokoro sid 17, 17 lines one per shot, hard stop 5 ms before each cut, 126-250 wpm, all fit inside their shot.
- Freeze: identical runs ≥ 2 frames = 0; longest run 1 frame(s); min frame diff 0.44 (135x240 luma).
- Scene detect (thr 0.10): 23 cuts = 19.2 per 30 s → [2.0, 3.8, 3.833, 5.6, 7.4, 9.4, 11.0, 13.0, 15.0, 15.233, 15.567, 17.0, 17.033, 18.8, 20.4, 22.0, 24.0, 25.6, 25.8, 27.8, 28.1, 30.2, 33.0].
- GPU renderer: `ANGLE (Intel, Intel(R) HD Graphics (0x00000152) Direct3D11 vs_5_0 ps_5_0, D3D11)`.
- Capture fps per set: s2 3.71 fps (54 f, 14.56 s), s3 4.76 fps (48 f, 10.09 s), s4 2.55 fps (162 f, 63.61 s), s5 2.06 fps (330 f, 160.53 s), ec 2.08 fps (90 f, 43.32 s) — total 292.1 s; compose+encode 191.6 s; render wall time 483.7 s (shots 1–8 reused from the approved G3 frames).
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
- First King ghost (shots 15–17): dark teal core (0.36) + #0f9e97 emissive 0.28, additive BackSide fresnel rim shell, bright hollow eyes, aura shell from t ≥ 3.6 s, ragged cloth (11 strips), staff upright at his side, stands on the dais at scale 2.4; framed against a dark indigo panel between two small side rose windows (no ring tangling).
- Shot 16: explosion_3d fireball (radius 4.2) + 6 turbulence puffs + 5-column smoke stack + 3 ember bursts + 8 falling tower blocks + thin gold shock ring (0.4 → 12 m in 13 frames) + white-hot core for 2 frames + 2.0 s engine spark bursts; stock flat ring hidden (vfxFix).
- Shot 17: tower roof hidden at the blast, charred jagged broken top + smoke + embers; wider final pull-back ends at [0.3, 15.5, 36.5] so the damaged tower and the ghost share the frame.
- Shot 12: colossus fortress rebuilt with 3 depth layers, varied roofs/spires/gatehouse and teal window clusters.
- Shot 2: lighter pants, warm low kicker, closer low camera; legs read as two limbs in stride.

## Weaknesses (self-reviewed at 100 % and 25 %)

1. Shot 16 at ~0.1 s after the blast (f843–845) the white-hot core is a distinct white sphere sitting inside the gold ring, so for 2–3 frames the blast reads slightly like a ringed ball before the fireball grows into turbulent puffs.
2. Shot 17 pull-back: the vortex canopy sits at the very top of frame and its cloud chunks read as dark rocks at 25 % size; the damaged tower's charred top is dark against the storm clouds, so the smoke column reads better than the broken silhouette.
3. Shot 15: the ghost's staff is close to the lens at the left edge, and at 25 % the shaft is a thick vertical pole; the two side rose windows keep the central silhouette clean but the keep wall behind the ghost is now mostly empty wall.

## Gate
G4 complete, self-QA run. Not uploaded or published anywhere. Awaiting final approval.
