#!/usr/bin/env bash
# Re-check the G1 tech test: probe, freeze, cuts, evidence.
set -euo pipefail
cd "$(dirname "$0")/.."
PY=./pyenv/Scripts/python.exe
QA="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/qa_video.py"
echo "== ffprobe =="
ffprobe -v error -show_entries stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,nb_frames,bit_rate -show_entries format=duration,size -of default=nw=1 proof/tech-test-3d.mp4
echo "== freeze / cuts =="
"$PY" "$QA" proof/tech-test-3d.mp4 --scene-thr 0.15 --json proof/tech-test-3d/qa_video.json
