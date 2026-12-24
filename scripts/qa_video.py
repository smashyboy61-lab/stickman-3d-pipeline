#!/usr/bin/env python3
"""Measured video QA: probe metadata, freeze runs, scene-cut timestamps, loudness.

Usage:
  python scripts/qa_video.py <video.mp4> [--scene-thr 0.15] [--json out.json]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def ffprobe(path: Path) -> dict:
    r = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)])
    return json.loads(r.stdout)


def frame_diffs(path: Path, w: int = 135, h: int = 240) -> np.ndarray:
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
        capture_output=True,
    )
    raw = np.frombuffer(r.stdout, dtype=np.uint8)
    n = raw.size // (w * h)
    frames = raw[: n * w * h].reshape(n, h, w).astype(np.int16)
    diffs = np.zeros(n, dtype=np.float32)
    if n > 1:
        diffs[1:] = np.abs(frames[1:] - frames[:-1]).mean(axis=(1, 2))
    return diffs


def freeze_runs(diffs: np.ndarray, fps: float, thr: float = 0.02) -> list[dict]:
    runs, start = [], None
    for i, d in enumerate(diffs):
        still = d < thr
        if still and start is None:
            start = i
        if not still and start is not None:
            runs.append({"start": start, "end": i - 1, "frames": i - start, "seconds": round((i - start) / fps, 2)})
            start = None
    if start is not None:
        n = len(diffs)
        runs.append({"start": start, "end": n - 1, "frames": n - start, "seconds": round((n - start) / fps, 2)})
    return runs


def scene_cuts(path: Path, thr: float) -> list[float]:
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    times = []
    for m in re.finditer(r"pts_time:([0-9.]+)", r.stderr):
        times.append(round(float(m.group(1)), 3))
    return times


def loudness(path: Path) -> dict | None:
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"])
    text = r.stderr
    if "Summary:" not in text:
        return None
    tail = text.split("Summary:")[-1]
    mi = re.search(r"I:\s+(-?[0-9.]+) LUFS", tail)
    tp = re.search(r"Peak:\s+(-?[0-9.]+) dBFS", tail)
    lra = re.search(r"LRA:\s+(-?[0-9.]+) LU", tail)
    return {
        "integratedLUFS": float(mi.group(1)) if mi else None,
        "truePeakDBFS": float(tp.group(1)) if tp else None,
        "lraLU": float(lra.group(1)) if lra else None,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("video", type=Path)
    ap.add_argument("--scene-thr", type=float, default=0.15)
    ap.add_argument("--freeze-thr", type=float, default=0.02)
    ap.add_argument("--json", type=Path, default=None)
    args = ap.parse_args()

    info = ffprobe(args.video)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if v is None:
        print("no video stream")
        return 1
    num, den = (int(x) for x in v["r_frame_rate"].split("/"))
    fps = num / den
    diffs = frame_diffs(args.video)
    frames = int(len(diffs))
    runs = freeze_runs(diffs, fps, args.freeze_thr)
    longest = max(runs, key=lambda r: r["frames"]) if runs else None
    cuts = scene_cuts(args.video, args.scene_thr)
    report = {
        "file": str(args.video),
        "video": {
            "codec": v.get("codec_name"), "profile": v.get("profile"), "width": v.get("width"), "height": v.get("height"),
            "pix_fmt": v.get("pix_fmt"), "color_range": v.get("color_range"), "fps": round(fps, 3),
            "frames": frames, "bitrate_kbps": round(int(v.get("bit_rate", 0)) / 1000, 1),
            "duration": round(float(info["format"]["duration"]), 3),
        },
        "audio": None if a is None else {
            "codec": a.get("codec_name"), "sample_rate": a.get("sample_rate"), "channels": a.get("channels"),
            "bitrate_kbps": round(int(a.get("bit_rate", 0)) / 1000, 1),
        },
        "size_MB": round(int(info["format"]["size"]) / 1e6, 2),
        "freeze": {
            "threshold_mean_abs_diff": args.freeze_thr,
            "identical_runs_ge_2_frames": [r for r in runs if r["frames"] >= 2],
            "longest_frames": longest["frames"] if longest else 0,
            "longest_seconds": longest["seconds"] if longest else 0.0,
        },
        "motion": {
            "min_diff": round(float(diffs[1:].min()), 3) if frames > 1 else 0.0,
            "median_diff": round(float(np.median(diffs[1:])), 3) if frames > 1 else 0.0,
            "max_diff": round(float(diffs[1:].max()), 3) if frames > 1 else 0.0,
        },
        "cuts": {
            "scene_threshold": args.scene_thr,
            "count": len(cuts),
            "timestamps_sec": cuts,
            "per_30s": round(len(cuts) * 30.0 / max(0.001, float(info["format"]["duration"])), 1),
        },
        "loudness": loudness(args.video),
    }
    out = json.dumps(report, indent=2)
    print(out)
    if args.json:
        args.json.write_text(out + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
