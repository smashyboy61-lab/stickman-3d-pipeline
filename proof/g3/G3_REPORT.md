# G3 Report — 0.0–17.0 s (shots 1–9)

## Deliverable
- `proof/g3/g3_preview_0-17s.mp4` — 1080x1920, 30 fps CFR, 510 frames, H.264 High, yuv420p, TV range, BT.709, AAC 48 kHz stereo, faststart.
- Audio stems: `proof/g3/audio/{vo,music,sfx,mix}.wav` (48 kHz stereo, 17.0 s); VO Kokoro sid 17 (am_onyx US male), 175–190 wpm, one line per shot; D minor 104 BPM (mystery 0–11 s, wonder riser 11–17 s); SFX cues shots 1–9.
- Animated text: title slam frames 0–5, caption pop 90→100 % in 4 frames, chip slide 24 px / 6 frames + seal pulse, `[RARE!]` pop. Full chip only shot 1; compact chips shots 3, 7, 8; chips dropped on shots 2, 4, 5, 6, 9.
- Evidence: `g3_contact_sheet_0-17s.jpg` (34 frames @ 0.5 s), 10 full-res stills, fix plates, `g3_captions.srt`, `g3_overlay_meta.json`, `g3_qa.json` (this report's numbers), `g3_qa_video.json`.

## QA numbers (from g3_qa_video.json)
- Frames: 510 @ 30.0 fps, duration 17.000 s.
- Codec/profile/pix_fmt: H.264 / High / yuv420p; color range tv; BT.709 (primaries/transfer/space).
- Audio: AAC, 48000 Hz, 2 ch, 192 kbps; mix integrated loudness -14.1 LUFS (target -14.0 ±0.5), true peak -1.5 dBFS (limit -1.5), LRA 2.3 LU.
- Freeze: no identical run >= 2 frames (longest 1 frame = 0.03 s). min frame diff 0.707 (downscaled 135x240 luma).
- Scene cuts (thr 0.10): 2.0, 3.8, 3.833, 5.6, 7.4, 9.4, 11.0, 13.0, 15.0, 15.233, 15.267, 15.333 s — shot cuts frame-accurate at 2.0/3.8/5.6/7.4/9.4/11.0/13.0/15.0; impact sub-cuts at 15.233/15.267/15.333.
- Overlay checks: safe areas 90/120/320 OK; chip-vs-caption no overlap; compact chips <= 150 px (138 px); max 3 text blocks only shot 1 (title + chip + caption, non-overlapping bands); spelling gate OK; SRT cues match shot numbers.
- Capture fps per set (from _raw_capture.json): s1 3.47, s2 3.27, s3 3.32, s4 2.36 fps end-to-end; 510 frames in 175.6 s.

## Fix stills (Part A)
- `proof/g3/fix_s4_set_plate.png` — rising tower set, shot 8 (tower ~62 % frame height).
- `proof/g3/fix_s4_shot9_after.png` — shot 9 impact (15.47 s): crown block seated, shock ring, dust wave, chunks, beacon.
- `proof/g3/fix_s4_shot9_strip.png` — 15.20 / 15.25 / 16.20 s (3 frames).
- `proof/g3/fix_s4_before_after_strip.png` — old G2 ziggurat vs new rising tower.
- `proof/g2/still_5_overhead.png` refreshed with new tower + compact chip + caption "a rebuild system".

## 3 known weaknesses
1. Shot 9 crown-block impact flash (frames 457–458) is a full-frame lerp wash; at 25 % thumbnail size it reads as a global brightening rather than a tight impact flash, and the chunk trajectories are deterministic (fan 150–390 deg) so debris looks slightly mechanical.
2. Shot 1 title lockup occupies the top band for the full 2.0 s of shot 1 while the caption "at sixteen," sits at the bottom; three text blocks in one frame is the maximum allowed and crowds the upper third slightly at 25 % size.
3. Shot 7 chip "Welcome back, Royal King / ACTIVATED" overlaps the top of the shaft/scaffold area of the tower in shot 7's wide framing; the chip is at y=140 (safe area) but visually sits close to the rune circle's upper glow.

## Gate
G3 complete and self-QA passed. Awaiting user "G3 approved" before starting G4 (shots 10–17); A3 S5/still-2 fixes are in place (storm vortex rebuild, shot 16 burst, shot 17 embers/smoke, colossus unchanged-but-acceptable).
