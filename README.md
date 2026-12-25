# stickman-3d — true-3D stickman pipeline

This folder holds the source for the true-3D stickman videos and the gate proofs.

- `TOOLS.md` — pinned engines, commits, licenses, re-render commands.
- `projects/` — scene JSON for each video (stick-it v4 format).
- `proof/` — rendered gate proofs, contact sheets, stills, QA reports.
- `scripts/` — measured QA (`qa_video.py`: ffprobe, freeze, cuts, loudness) and `verify.sh`.
- `pyenv/` — Python 3.12 environment (not in git; rebuild with `uv venv --python 3.12 pyenv` + `uv pip install numpy scipy pillow imageio-ffmpeg playwright`).
- Third-party checkouts (`stick-it/`, `3d-stickman-animation-engine/`) are not in git; clone them and check out the commits in `TOOLS.md`.

## Quick check (G1 tech test)

```bash
./pyenv/Scripts/python.exe scripts/qa_video.py proof/tech-test-3d.mp4 --scene-thr 0.15
```

## Re-render G1

```bash
cd stick-it
../pyenv/Scripts/python.exe scripts/render_3d.py ../projects/g1-tech-test.json --out ../proof/tech-test-3d --format mp4 --gpu hardware --workers 1 --encoder x264 --no-audio
```

## Gates

- G0 audit: done (past chat, summary in reply)
- G1 true-3D tech test: approved — see `proof/G1_TECH_TEST.md`
- G2 story + shot list + previs: approved (`8c92f6d`) — see `proof/g2/G2_REPORT.md`
- G3 0–17 s proof: approved (`93442f9`) — see `proof/g3/G3_REPORT.md`
- G4 full 36 s render + QA: v2 delivered (accepted v1 + two targeted fixes: shot 15 staff, shot 16 blast core), awaiting final approval — see `proof/g4/G4_REPORT.md` (MP4/stills/plates are local only: `proof/g4/`)


## Quick check (G4 full 36 s)

```bash
./pyenv/Scripts/python.exe scripts/g4_capture.py              # 684 new frames -> proof/g4/frames/ (ignored); shots 1-8 stay on proof/g3/frames
./pyenv/Scripts/python.exe scripts/g4_capture.py --s5-patch # v2 fix pass only: re-render S5 local 114-245 -> global 774-905 (132 frames; shots 1-14, 17, end card stay reused)
./pyenv/Scripts/python.exe scripts/g4_s15_probe.py            # shot 15 staff framing probe -> proof/g4/_s15_staff.json
./pyenv/Scripts/python.exe scripts/g4_s16_probe.py            # shot 16 camera projections -> proof/g4/_s16_cam.json (2D blast post)
./pyenv/Scripts/python.exe scripts/g4_text.py                 # overlay checks (17 captions, compact chips 15/16 only, safe areas, spelling, SRT)
./pyenv/Scripts/python.exe scripts/g4_audio.py                # 36 s VO + D minor 104 BPM music + SFX -> proof/g4/audio/mix.wav (-14.0 LUFS / -2.0 dBFS)
./pyenv/Scripts/python.exe scripts/g4_video.py                # shot 9 post FX + end card + overlays + encode/mux -> proof/g4/G4_full_36s_1080x1920.mp4
./pyenv/Scripts/python.exe scripts/g4_qa.py                   # measures the final MP4 -> G4_QA.json + G4_REPORT.md
```
