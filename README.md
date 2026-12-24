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

- G0 audit: done
- G1 true-3D tech test: done, waiting for approval — see `proof/G1_TECH_TEST.md`
- G2 story + shot list + previs: next
- G3 15-second proof: pending G2 approval
- G4 full render + QA: pending G3 approval
