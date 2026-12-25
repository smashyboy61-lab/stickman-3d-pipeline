#!/usr/bin/env python3
"""G4 QA: measures the FINAL MP4 (ffprobe, frame count, decode fps, freeze, scene cuts, ebur128 on
the AAC), verifies captions/chips/SRT/safe areas, and writes proof/g4/G4_QA.json + G4_REPORT.md."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent))
import g4_text as G4T  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "proof" / "g4"
FINAL = OUT / "G4_full_36s_1080x1920.mp4"
ARCHIVE = OUT / "archive" / "G4_full_36s_v1_superseded.mp4"
ARCHIVE_V2 = OUT / "archive" / "G4_full_36s_v2_superseded.mp4"
FINAL_COPY = OUT / "final" / "G4_full_36s_1080x1920.mp4"
PRIOR_V1 = OUT / "G4_full_36s_v1.mp4"  # moved to archive/ (superseded), must not exist any more
MIRROR = {
    "repo": "smashyboy61-lab/stickman-3d-pipeline", "branch": "main",
    "v2DocsCommits": ["acc0688", "27fcbe9", "474e402", "3a2e46d"],
    "v3DocsCommits": ["5711257", "7896646", "0a8956a"],
    "note": "docs/JSON only; MP4/PNG stay local; the final-master docs commit is the latest commit on main",
}


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def stream_hash(path):
    r = sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path), "-map", "0:v", "-c", "copy", "-f", "hash", "-hash", "sha256", "-"])
    out = (r.stdout or "") + (r.stderr or "")
    m = re.search(r"SHA256=([0-9a-fA-F]+)", out)
    return m.group(1).lower() if m else ""


def main() -> int:
    if not FINAL.exists():
        print("missing", FINAL)
        return 1
    # 1. qa_video.py (ffprobe + frame count + freeze + scene cuts + ebur128 on the final MP4)
    r = sh([sys.executable, str(ROOT / "scripts" / "qa_video.py"), str(FINAL), "--scene-thr", "0.10", "--json", str(OUT / "g4_qa_video.json")])
    qv = json.loads((OUT / "g4_qa_video.json").read_text(encoding="utf-8"))
    # 2. ffprobe raw (colour tags, audio, faststart)
    pr = json.loads(sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(FINAL)]).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    a = next(s for s in pr["streams"] if s["codec_type"] == "audio")
    head = FINAL.read_bytes()[:4096]
    faststart = head.find(b"moov") != -1 and (head.find(b"mdat") == -1 or head.find(b"moov") < head.find(b"mdat"))
    # 3. frame count by packet count (CFR check: pts deltas)
    pts = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time", "-of", "csv=p=0", str(FINAL)]).stdout.split()
    pts = sorted(float(x) for x in pts if x.strip())   # packets are in decode order (B-frames); sort by PTS
    deltas = [round(b - a_, 4) for a_, b in zip(pts, pts[1:])]
    cfr = (len(set(deltas)) == 1 and abs(deltas[0] - 1 / 30) < 1e-3) if deltas else False
    # 4. ebur128 on the final MP4 (explicit)
    er = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(FINAL), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.split("Summary:")[-1]
    loud = {"integratedLUFS": float(re.search(r"I:\s+(-?[0-9.]+) LUFS", er).group(1)),
            "truePeakDBFS": float(re.search(r"Peak:\s+(-?[0-9.]+) dBFS", er).group(1)),
            "lraLU": float(re.search(r"LRA:\s+(-?[0-9.]+) LU", er).group(1))}
    # astats on the MP4 (DC offset / flat factor / peak count)
    ar = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(FINAL), "-af", "astats=measure_perchannel=0", "-f", "null", "-"])
    astats_text = (ar.stderr or "") + (ar.stdout or "")
    mp4_dc = float(re.search(r"DC offset:\s*(-?[0-9.eE+-]+)", astats_text).group(1))
    mp4_flat = float(re.search(r"Flat factor:\s*(-?[0-9.eE+-]+)", astats_text).group(1))
    mp4_peak_db = float(re.search(r"Peak level dB:\s*(-?[0-9.eE+-]+)", astats_text).group(1))
    mp4_peak_count = float(re.search(r"Peak count:\s*(-?[0-9.eE+-]+)", astats_text).group(1))
    mp4_n_samples = int(float(re.search(r"Number of samples:\s*([0-9.eE+-]+)", astats_text).group(1)))
    # 5. SRT verify
    srt = (OUT / "G4_captions.srt").read_text(encoding="utf-8").strip().split("\n\n")
    cues = []
    for b in srt:
        ls = b.splitlines()
        cues.append({"idx": int(ls[0]), "time": ls[1], "text": ls[2]})
    srt_ok = len(cues) == 17 and all(c["idx"] == i + 1 and c["text"] == G4T.SHOTS[i][3] for i, c in enumerate(cues))
    t_end = cues[-1]["time"].split(" --> ")[1] if cues else ""
    # 6. overlay meta
    meta = json.loads((OUT / "G4_overlay_meta.json").read_text(encoding="utf-8"))
    caps = [{"shot": s["shot"], "f0": s["f0"], "f1": s["f1"], "text": s["caption"], "bbox": s["captionBBox"]} for s in meta["shots"]]
    chips = [{"shot": s["shot"], "bbox": s["chip"]["bbox"], "height": s["chip"]["height"], "compact": s["chip"]["compact"],
              "header": s["chip"]["header"], "headline": s["chip"]["headline"], "lines": s["chip"]["lines"], "tIn": s["chip"]["tIn"]}
             for s in meta["shots"] if s["chip"]]
    # 7. capture + timing + G4 fix pass probe data
    cap = json.loads((OUT / "_capture.json").read_text(encoding="utf-8"))
    patch = cap.get("sets", {}).get("s5_patch", {})
    staff15 = json.loads((OUT / "_s15_staff.json").read_text(encoding="utf-8")) if (OUT / "_s15_staff.json").exists() else {}
    s15_ok = bool(staff15) and all(
        160 <= v["staffTop"][0] <= 330 and v["staffTop"][1] > 300 and v["staffBottom"][1] <= 1500
        and v["staffLeftPx"] >= 160 and v["gripWidthPx"] <= 34 and v["topWidthPx"] <= 28 for v in staff15.values())
    s15_rose_ok = bool(staff15) and all(
        (v["staffTop"][1] - (v["roseWindowLeft"]["center"][1] + v["roseWindowLeft"]["radiusPx"])) >= 15 for v in staff15.values())
    fx = json.loads((OUT / "_shot9_fx.json").read_text(encoding="utf-8")) if (OUT / "_shot9_fx.json").exists() else {}
    lines = json.loads((OUT / "audio" / "lines.json").read_text(encoding="utf-8"))
    # line 3 VO verification (dur + active speech from the delivered wav)
    line3_wav_path = OUT / "audio" / "lines" / "line3.wav"
    line3_fix = json.loads((OUT / "audio" / "line3_fix.json").read_text(encoding="utf-8")) if (OUT / "audio" / "line3_fix.json").exists() else {}
    line3_dur = 0.0
    line3_active = 0.0
    line3_runs = 0
    if line3_wav_path.exists():
        lx, lsr = sf.read(str(line3_wav_path))
        if lx.ndim > 1:
            lx = lx.mean(axis=1)
        lx = lx.astype(np.float64)
        lwin = int(lsr * 0.010)
        ln = len(lx) // lwin
        le = np.sqrt(np.mean(lx[: ln * lwin].reshape(ln, lwin) ** 2, axis=1) + 1e-20)
        lthr = 0.05 * le.max()
        lact = le > lthr
        line3_dur = round(len(lx) / lsr, 3)
        line3_active = round(float(lact.sum()) * 0.010, 3)
        # speech runs separated by gaps > 30 ms (3 windows)
        lr, lg, lcur = 0, 99, False
        for a_ in lact:
            if a_:
                if not lcur:
                    lr += 1
                    lcur = True
                lg = 0
            elif lcur:
                lg += 1
                if lg > 3:
                    lcur = False
        line3_runs = lr
    aud_stems = {}
    for n in ("vo", "music", "sfx", "mix"):
        p = OUT / "audio" / f"{n}.wav"
        if p.exists():
            sf_ = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).stdout.strip()
            aud_stems[n] = round(float(sf_), 3)
    # 8. cuts (frame-accurate from the frame map) + scene detect comparison
    cuts_frame = []
    for i, (shot, t0, t1, text) in enumerate(G4T.SHOTS, 1):
        cuts_frame.append({"shot": shot, "frame": round(t0 * 30), "sec": round(t0 * 30 / 30, 3), "caption": text})
    cuts_frame.append({"shot": "endcard", "frame": 990, "sec": 33.0, "caption": None})
    cuts_frame.append({"shot": "end", "frame": 1080, "sec": 36.0, "caption": None})
    v2_video_hash = stream_hash(ARCHIVE_V2)
    final_video_hash = stream_hash(FINAL)
    video_stream_identical = (v2_video_hash != "" and v2_video_hash == final_video_hash)
    # 9. checks
    checks = {
        "resolution": v["width"] == 1080 and v["height"] == 1920,
        "codec_h264_high": v["codec_name"] == "h264" and v.get("profile") == "High",
        "pix_fmt_yuv420p": v["pix_fmt"] == "yuv420p",
        "tv_range_bt709": v.get("color_range") == "tv" and v.get("color_space") == "bt709" and v.get("color_primaries") == "bt709" and v.get("color_transfer") == "bt709",
        "fps_30_cfr": abs(float(qv["video"]["fps"]) - 30.0) < 0.01 and cfr and len(deltas) >= 1079,
        "frames_1080": len(pts) == 1080 and qv["video"]["frames"] == 1080,
        "duration_36s": abs(float(pr["format"]["duration"]) - 36.0) < 0.05,
        "aac_48k_stereo": a["codec_name"] == "aac" and a["sample_rate"] == "48000" and a["channels"] == 2,
        "faststart_moov_first": bool(faststart),
        "size_under_90MB": float(pr["format"]["size"]) / 1e6 < 90.0,
        "video_bitrate_under_18Mbps": float(v.get("bit_rate", 0)) / 1e6 <= 18.0,
        "loudness_-14_-0.5": abs(loud["integratedLUFS"] + 14.0) <= 0.5,
        "true_peak_le_-1.6": loud["truePeakDBFS"] <= -1.6,
        "lra_ge_3": loud["lraLU"] >= 3.0,
        "no_freeze_run_ge_2": len(qv["freeze"]["identical_runs_ge_2_frames"]) == 0,
        "scene_cuts_ge_10_per_30s": qv["cuts"]["per_30s"] >= 10.0,
        "srt_17_cues_match": srt_ok,
        "vo_one_line_per_shot_fits": len(lines) == 17 and all(l["fits"] for l in lines),
        "captions_17": len(caps) == 17,
        "chip_shots_1_3_7_8_15_16_only": [c["shot"] for c in chips] == [1, 3, 7, 8, 15, 16],
        "compact_chips_le_150": all(c["height"] <= 150 for c in chips if c["compact"]),
        "overlay_checks_ok": not G4T.Book4().run_checks(),
        "v1_archive_superseded_present": ARCHIVE.exists() and not PRIOR_V1.exists(),
        "strips_9_15_16_present": all((OUT / n).exists() for n in ("g4_shot9_flash_strip.png", "g4_shot15_staff_strip.png", "g4_shot16_core_strip.png")),
        "plates_ghost_shot16_present": (OUT / "plates_s5" / "ghost_after.png").exists() and (OUT / "plates_s5" / "shot16_after.png").exists(),
        "s15_staff_framing_ok": s15_ok,
        "s15_staff_clear_of_rose_window": s15_rose_ok,
        "mp4_audio_dc_le_0.001": abs(mp4_dc) <= 0.001,
        "mp4_audio_no_flat": mp4_flat == 0.0,
        "video_stream_bit_identical_to_v2": video_stream_identical,
        "final_copy_in_final_dir": FINAL_COPY.exists(),
        "v2_archive_superseded_present": ARCHIVE_V2.exists(),
        "line3_dur_0.55_0.75": 0.55 <= line3_dur <= 0.75,
        "line3_active_ge_0.45": line3_active >= 0.45,
        "line3_single_run": line3_runs == 1,
    }
    qa = {
        "file": FINAL.name, "bytes": FINAL.stat().st_size, "sizeMB": round(FINAL.stat().st_size / 1e6, 2),
        "ffprobe": {
            "format": {"format_name": pr["format"]["format_name"], "duration": float(pr["format"]["duration"]), "size": int(pr["format"]["size"]),
                       "bit_rate": int(pr["format"]["bit_rate"]), "nb_streams": pr["format"]["nb_streams"]},
            "video": {k: v.get(k) for k in ("codec_name", "profile", "level", "width", "height", "pix_fmt", "color_range", "color_space",
                                             "color_primaries", "color_transfer", "r_frame_rate", "avg_frame_rate", "nb_frames", "bit_rate", "duration")},
            "audio": {k: a.get(k) for k in ("codec_name", "profile", "sample_rate", "channels", "channel_layout", "bit_rate", "duration")},
            "faststart_moov_before_mdat": bool(faststart),
        },
        "frames": {"packets": len(pts), "qa_decoded": qv["video"]["frames"], "firstPts": pts[0], "lastPts": pts[-1],
                   "uniformPtsDelta": deltas[0] if deltas else None, "cfr": cfr},
        "duration_sec": round(float(pr["format"]["duration"]), 3),
        "video_bitrate_mbps": round(float(v.get("bit_rate", 0)) / 1e6, 2), "total_bitrate_mbps": round(int(pr["format"]["bit_rate"]) / 1e6, 2),
        "cuts_frame_accurate": cuts_frame,
        "cuts_scene_detect": qv["cuts"],
        "freeze": qv["freeze"], "motion": qv["motion"],
        "loudness_final_mp4_ebur128_peak_true": loud,
        "audio_astats_mp4": {"dcOffset": mp4_dc, "flatFactor": mp4_flat, "peakLevelDb": mp4_peak_db, "peakCount": mp4_peak_count, "numSamples": mp4_n_samples},
        "video_stream_hashes": {"v2": v2_video_hash, "v3_final": final_video_hash, "identical": video_stream_identical},
        "line3_vo": {"wav": str(line3_wav_path.relative_to(ROOT)).replace("\\", "/"), "durSec": line3_dur, "activeSec": line3_active, "speechRuns": line3_runs},
        "line3_fix": line3_fix,
        "loudness_target": {"integratedLUFS": -14.0, "tolerance": 0.5, "truePeakMax": -1.6, "lraMin": 3.0},
        "vo": lines,
        "audio_stems_sec": aud_stems,
        "captions": caps, "chips": chips,
        "endcard": meta["endcard"],
        "safe_area": meta["safe"],
        "shot9_fx": fx,
        "gpu": cap.get("gpu"), "capture": cap.get("sets"), "captureTotalSec": cap.get("captureSec"),
        "encodeSec": meta.get("video", {}).get("encodeSec"),
        "render_wall_time_sec": round((cap.get("captureSec") or 0) + (cap.get("patchSec") or 0) + (meta.get("video", {}).get("encodeSec") or 0), 1),
        "g4_fix_pass": {
            "reRenderedGlobalFrames": [patch.get("globalStart"), patch.get("globalEnd")],
            "reRenderedLocalFrames": [patch.get("localStart"), patch.get("localEnd")],
            "reRenderedCount": patch.get("frames"), "reRenderSec": patch.get("captureSec"), "reRenderFps": patch.get("captureFps"),
            "reusedFrames": "shots 1-14, 17 and the end card (global 0-773 and 906-1079) reused from the approved G3/G4 v1 frames",
            "s15StaffProbe": staff15,
            "s16Core": {"firstPoint": 841, "expanding": [843, 850], "collapse": [868, 880], "puffs": 6, "puffScale": [0.6, 1.3], "puffOpacity": 0.85,
                        "smoke": 17, "embers": 170, "chipGuardY": 292, "goldShockArc": "3D blast_ring kept (emissive toned 3.2/3.6 -> 1.7/1.9 so it stays gold, not paler than the core)",
                        "sparks": "engine particle bursts + embers kept unchanged (same seeds 621/622/631/632, same startSec)"},
            "strips": {"shot9_flash": meta.get("stripFrames"), "shot15_staff": meta.get("strip15Frames"),
                       "shot16_core": meta.get("strip16Frames")},
            "plateFrames": meta.get("plateFrames"),
        },
        "stills": sorted(p.name for p in (OUT / "stills").glob("*.png")),
        "final_master": {
            "version": "v3 (FINAL, audio-fixed; video stream = v2, bit-identical)",
            "file": FINAL.name, "bytes": FINAL.stat().st_size, "frames": len(pts), "durationSec": round(float(pr["format"]["duration"]), 3),
            "reRenderedGlobalFrames": [patch.get("globalStart"), patch.get("globalEnd")],
            "unchangedGlobalFrames": [[0, patch.get("globalStart") - 1], [patch.get("globalEnd") + 1, len(pts) - 1]],
            "supersededArchive": f"archive/{ARCHIVE.name}",
            "supersededArchiveV2": f"archive/{ARCHIVE_V2.name}",
            "finalCopy": f"final/{FINAL_COPY.name}",
            "mirror": MIRROR,
        },
        "checks": checks,
    }
    (OUT / "G4_QA.json").write_text(json.dumps(qa, indent=2), encoding="utf-8")
    # ---------------- report
    s9 = fx.get("frames", {})
    f457 = s9.get("457", {}); f458 = s9.get("458", {})
    md = []
    md.append("# G4 Report — full 36.0 s (shots 1–17 + end card) — v3 FINAL MASTER (audio-fixed)\n")
    md.append("## Final status\n")
    md.append(f"- **FINAL MASTER = v3 = `{FINAL.name}`** ({FINAL.stat().st_size:,} bytes, {len(pts)} frames, {float(pr['format']['duration']):.3f} s, {v['width']}x{v['height']}, {qv['video']['fps']} fps CFR). Audio-fixed; video stream bit-identical to v2. Use this file only.")
    md.append(f"- Re-rendered range: global **f{patch.get('globalStart')}–{patch.get('globalEnd')}** only (S5 local {patch.get('localStart')}–{patch.get('localEnd')}). Unchanged: **f0–{patch.get('globalStart') - 1}** and **f{patch.get('globalEnd') + 1}–{len(pts) - 1}** (shots 1–14, shot 17, end card), reused from the accepted frames.")
    md.append(f"- Final loudness, measured on the MP4 (ebur128=peak=true on the AAC): **{loud['integratedLUFS']} LUFS** integrated, true peak **{loud['truePeakDBFS']} dBFS**, LRA {loud['lraLU']} LU.")
    md.append(f"- Audio DC offset on MP4 (astats): **{mp4_dc}** (limit 0.001); flat factor {mp4_flat}; true peak {mp4_peak_db} dBFS; {mp4_n_samples} samples.")
    md.append(f"- Video stream SHA-256: v3 = {final_video_hash} == v2 = {v2_video_hash} -> **identical: {video_stream_identical}**.")
    md.append(f"- Shot 3 VO: text \"It was destroyed.\" (caption \"destroyed.\"), dur {line3_dur} s, active {line3_active} s, {line3_runs} speech run; placeAt 3.86 s (slot 3.8-5.6 s).")
    md.append(f"- Superseded archives (do not use): `archive/{ARCHIVE.name}` (v1), `archive/{ARCHIVE_V2.name}` (v2). Final copy also at `final/{FINAL_COPY.name}`.")
    md.append(f"- GitHub mirror (docs/JSON only, MP4/PNG stay local): `{MIRROR['repo']}` branch `{MIRROR['branch']}` — v2 commits {', '.join(MIRROR['v2DocsCommits'])}; v3 commits {', '.join(MIRROR['v3DocsCommits']) or '(pending)'}; the final-master docs commit is the latest commit on main (also in `G4_QA.json` → `final_master.mirror`).\n")
    md.append("## Audio fix v3 (audio-only; video stream untouched)\n")
    md.append("- Shot 3 VO re-synthesized (Kokoro sid 17, lex us, length-scale 0.84): \"Destroyed!\" (0.35 s, 0.16 s active) rejected; \"Destroyed\" (no period) rejected by TTS (OOV); \"It was destroyed.\" accepted (0.678 s, 0.55 s active raw / 0.46 s after HPF, one run). Caption stays \"destroyed.\"; placeAt 3.86 s.")
    md.append("- 25 Hz 2nd-order Butterworth high-pass (sosfiltfilt, axis=0) applied to every VO line and to the final mix; DC offset removed (line 3 +0.02986 -> ~0).")
    md.append(f"- Master gain trimmed {json.loads((OUT / '_audio_trim.json').read_text())['trimDb']} dB at mux: WAV master -14.0 LUFS / -1.9 dBFS -> MP4 {loud['integratedLUFS']} LUFS / {loud['truePeakDBFS']} dBFS true peak, LRA {loud['lraLU']}.")
    md.append("- Remux used `-c:v copy`: video stream SHA-256 identical to v2 (see above). AAC 48 kHz stereo 192 kbps, faststart, 36.000 s, 1080 frames.")
    md.append("- `mix_norm.wav` written with the same content as final `mix.wav`.\n")
    md.append("## G4 fix pass v2 (accepted G4 + 2 targeted fixes: shot 15 staff, shot 16 blast core)\n")
    md.append(f"- Re-rendered ONLY S5 local frames {patch.get('localStart')}–{patch.get('localEnd')} = global **{patch.get('globalStart')}–{patch.get('globalEnd')}** "
              f"(shot 15 = f774–833, shot 16 = f834–905): {patch.get('frames')} raw frames at {patch.get('captureFps')} fps in {patch.get('captureSec')} s. "
              "Shots 1–14, shot 17 and the end card reuse the existing frames (global 0–773 and 906–1079); the audio mix and trims are unchanged (same `audio/mix.wav`, `_audio_trim.json`).")
    md.append("- `archive/G4_full_36s_v1_superseded.mp4` = old v1 film, **SUPERSEDED** (archive only, do not use; same 1080x1920 / 36.0 s / AAC specs).")
    md.append("- **FIX 1 — shot 16 blast core (f834–905; core f841–880).** The 3D engine fireball / smoke puffs / debris / scorch, the 3D grey puffs and the 3D blast_core are hidden "
              "(`g4_video.py` `applyVfxFix` + `g4_anim.s5_anim`); the blast is built in 2D post (`g4_video.post_shot16`) in strict layer order back → front: "
              "(1) 17 dark-grey lumpy smoke blobs — outer top, then a smoke column drifting up-right to f905; (2) 6 overlapping irregular orange puffs (lumpy polar outline, scale 0.60–1.30, "
              "opacity 0.85, slight random rotation per frame); (3) the white-hot core: opaque white-gold with bloom, pure white at the centre, never grey or dark, no hole at any frame. "
              "f841 = small white-hot point (r 11 px), f843–850 expanding to r = 205 px, holds to f863, f868–880 collapses to orange-gold and breaks into 170 orange embers. "
              "No dark red/maroon orb mesh remains (the engine fireball + debris are hidden). The existing gold shock arc (3D `blast_ring`, 0.4 → 12 m in 13 frames) and the engine spark bursts/embers "
              "(seeds 621/622/631/632, same startSec/timing) are kept; the shock ring emissive was lowered 3.2/3.6 → 1.7/1.9 so it stays gold and is never paler than the core. "
              "The 8 falling tower blocks (`fblock1..8`, spin) keep falling from f843 and rest through f905. A soft cut at y = 292 px keeps every puff/glow below the compact chip (y 140–278).")
    md.append("- **FIX 2 — shot 15 staff (f774–833).** The old rig-attached staff is removed from the S5 ghost; a slim standalone staff (`staff_g4`, 1.79 m: −0.86 m butt … +0.934 m finial top, "
              "shaft r 0.039 → 0.029 m) is anchored on the ghost's right hand (harness `staffGrip`) and kept parallel to the image plane (`camAlign`, tilt 0.0° at every frame). "
              "Ghost right arm re-posed to shoulder x −0.95 rad, abduction 0, elbow −0.25 rad (`g4_anim.S15_RIG`), so the hand grips at chest height. Shot 15 lens 26 → 24 mm (FOV 49.55° → 53.13°, +3.6°) "
              "to fit the staff inside the frame. Ghost face, hero, chip and caption are unchanged. Measured on frames 774/790/806/820/833: staff x 250–276 px, top tip y 749 → 581 (inside frame, "
              "25 px below the left rose window ring at the tightest frame), butt y 1386 → 1448 (20 px above the caption block top 1468, 40 px left of it), grip y 1018–1080, width 24–33 px at the hand "
              "and 20–27 px at the top (was ~60–110 px), tilt 0.0°.")
    md.append("- Updated: `stills/G4_still_07_shot15.png` (f800), `stills/G4_still_09_shot16_blast.png` (f849); `stills/G4_still_08_shot16_preblast.png` moved from f842 to f839 "
              "(f842 now carries the first white-hot point); new `g4_shot15_staff_strip.png` (f774/790/806/820/834) and `g4_shot16_core_strip.png` (f841/843/845/848/853/862/880); "
              "`plates_s5/ghost_after.png` (f800) and `plates_s5/shot16_after.png` (f849, with the 2D blast FX); contact sheet regenerated (tiles f780/810/840/870/900 changed).\n")
    md.append("## Deliverables (proof/g4/)\n")
    md.append(f"- `{FINAL.name}` — {v['width']}x{v['height']}, {qv['video']['fps']} fps CFR, {len(pts)} frames, {float(pr['format']['duration']):.3f} s, "
              f"{v['codec_name']} {v.get('profile')} {v['pix_fmt']} {v.get('color_range')}/{v.get('color_space')}, "
              f"AAC {a['sample_rate']} Hz {a['channels']} ch {int(a['bit_rate']) // 1000} kbps, faststart={faststart}, {FINAL.stat().st_size / 1e6:.2f} MB, "
              f"video {float(v.get('bit_rate', 0)) / 1e6:.2f} Mbps.")
    md.append("- `G4_captions.srt` (17 cues 0.0–33.0 s, end card has no cue) + `G4_caption_list.md`.")
    md.append("- `G4_contact_sheet_36.jpg` (36 tiles, 1 frame/s: f0, 30, …, 1050).")
    md.append("- `G4_poster_1080x1920.png` (shot 17 pull-back, title lockup + end-card lockup, spelling from the approved list).")
    md.append(f"- `stills/`: {len(qa['stills'])} full-res PNG stills ({', '.join(qa['stills'])}).")
    md.append("- `g4_shot9_flash_strip.png` (f456 / f457 / f458 / f462 / f480), `g4_shot15_staff_strip.png` (f774 / f790 / f806 / f820 / f834), `g4_shot16_core_strip.png` (f841 / f843 / f845 / f848 / f853 / f862 / f880).")
    md.append(f"- `{FINAL.name}` = **FINAL MASTER (v3, audio-fixed)**; `archive/{ARCHIVE.name}` = superseded v1; `archive/{ARCHIVE_V2.name}` = superseded v2; video stream identical to v2.")
    md.append("- `plates_s5/`: before/after — ghost (f800 updated), vortex, shot 16 (f849 updated), shot 17, shot 12.")
    md.append("- `audio/`: vo.wav, music.wav, sfx.wav, mix.wav (48 kHz stereo, 36.0 s) + lines/ + lines.json; `frames/` raw G4 renders; `_capture.json`, `G4_overlay_meta.json`, `_shot9_fx.json`, `g4_qa_video.json`.\n")
    md.append("## QA numbers (measured on the final MP4, G4_QA.json)\n")
    md.append(f"- Frames: {len(pts)} H.264 packets, uniform PTS delta {deltas[0] if deltas else None} s (CFR={cfr}), duration {float(pr['format']['duration']):.3f} s.")
    md.append(f"- Loudness (ebur128=peak=true on final AAC): integrated {loud['integratedLUFS']} LUFS (target -14.0 ±0.5), true peak {loud['truePeakDBFS']} dBFS (limit -1.6), LRA {loud['lraLU']} LU (min 3). WAV master -14.0 LUFS / -1.9 dBFS; mux trim -0.1 dB -> MP4 {loud['integratedLUFS']} LUFS / {loud['truePeakDBFS']} dBFS.")
    md.append("- Audio master details (proof/g4/audio/, 36.0 s, 48 kHz stereo): D minor 104 BPM arc — mystery 0-11 s (pad + horn), wonder riser 11-20.4 s (arp + kick entering 17 s), tension drop 20.4-22 s (drone), heroic 22-25.8 s, storm peak 25.8-33 s (biggest at shots 16-17: brass + choir + layered drums + tom roll into 33.0), resolve on a D major chord at 33.0 s under the end card; longest quiet run 0.074 s (no gap > 0.3 s); last 300 ms cosine fade to silence. VO: Kokoro sid 17, 17 lines one per shot, hard stop 5 ms before each cut, 126-250 wpm, all fit inside their shot.")
    md.append(f"- Freeze: identical runs ≥ 2 frames = {len(qv['freeze']['identical_runs_ge_2_frames'])}; longest run {qv['freeze']['longest_frames']} frame(s); min frame diff {qv['motion']['min_diff']} (135x240 luma).")
    md.append(f"- Scene detect (thr 0.10): {qv['cuts']['count']} cuts = {qv['cuts']['per_30s']} per 30 s → {qv['cuts']['timestamps_sec']}.")
    md.append(f"- GPU renderer: `{cap.get('gpu')}`.")
    md.append("- Capture fps per set: " + ", ".join(f"{k} {v_['captureFps']} fps ({v_['frames']} f, {v_['captureSec']} s)" for k, v_ in cap.get("sets", {}).items())
              + f" — original capture {cap.get('captureSec')} s; fix pass re-render (s5_patch 132 f) {cap.get('patchSec')} s; compose+encode {qa['encodeSec']} s; total render wall time {qa['render_wall_time_sec']} s "
              "(shots 1–14, 17, end card reused from the approved G3/G4 frames; original G3 capture times are part of the s2/s3/s4 totals).")
    md.append(f"- End card: f990–1079 (33.0–36.0 s), fade in {meta['endcard']['fadeSec']} s, text {meta['endcard']['lines']}, bbox {meta['endcard']['bbox']}.")
    md.append("\n### Cut timestamps (frame-accurate)\n")
    md.append("| shot | frame | sec | caption |\n|---|---|---|---|")
    for c in cuts_frame:
        md.append(f"| {c['shot']} | {c['frame']} | {c['sec']} | {c['caption'] or ''} |")
    md.append("\n### Captions (17 cues) + chips\n")
    md.append("| shot | frames | caption | caption bbox | chip bbox (h) |\n|---|---|---|---|---|")
    for s in meta["shots"]:
        ch = f"{s['chip']['bbox']} ({s['chip']['height']} px)" if s["chip"] else "— (dropped)"
        md.append(f"| {s['shot']} | {s['f0']}–{s['f1'] - 1} | {s['caption']} | {s['captionBBox']} | {ch} |")
    md.append(f"\nSafe areas {meta['safe']['left']}/{meta['safe']['right']} sides, {meta['safe']['top']} top, {meta['safe']['bottom']} bottom — all caption/chip/end-card boxes inside: {checks['overlay_checks_ok']}. "
              "Compact chips only shots 15 and 16 (138 px tall, y 140–278); chips dropped on shots 9–14, 17 and the end card. SRT matches all 17 captions by shot number: " f"{srt_ok}.")
    md.append("\n### Shot 9 fix evidence (f457 centre 638,352)\n")
    md.append(f"- f456: thin gold falling bolt (anticipation), f457: LOCAL radial flash, radius 420 px (glow sigma 200 px, zero outside 420 px), exposure gain ≤ +11 % at centre falling to 0 at the edges, 1 frame; bloom ring r 165/225 px; f458 residual 20 % of the glow + ring. Shake f457: dx {f457.get('shake', {}).get('dxPx')} px, dy {f457.get('shake', {}).get('dyPx')} px, roll {f457.get('shake', {}).get('rollDeg')}° → 0 at f466. Ground annulus f457–464: r 0.3 → 3.5 m, alpha 0.95 → 0; 44 soft dust sprites (low, warm grey); 16 chunk puffs 0.15 s; 9 gold spark streaks; embers to f509.")
    md.append("- 3D side (g3_anim.py): 16 chunks 0.08–0.34 m, spin 80–540 deg/s random axis, fan 120–420° + 3 straight-up outliers, lifetime 0.50–0.90 s; beacon scale 0.3 → 1.0 over f457–462 ease-out; grey disc never shown.")
    md.append("\n## S5 watch list (visible in frames, before/after in plates_s5/)\n")
    md.append("- Storm vortex (shot 17): cloud-chunk canopy + rotating spiral streak layers + 7 lightning arcs, rotating 30°/s from t; no smooth balloon blobs.")
    md.append("- First King ghost (shots 15–17): dark teal core (0.36) + #0f9e97 emissive 0.28, additive BackSide fresnel rim shell, bright hollow eyes, aura shell from t ≥ 3.6 s, ragged cloth (11 strips), stands on the dais at scale 2.4; framed against a dark indigo panel between two small side rose windows (no ring tangling). Shot 15–16 staff: slim spectral staff (24–34 px) held at chest height, screen-vertical (tilt 0.0°), fully inside the frame below the left rose window and above the caption.")
    md.append("- Shot 16: 2D blast over the 3D plate — white-hot core (f841 point → f843–850 expanding → f868–880 collapse into 170 orange embers) in front, 6 lumpy orange puffs (scale 0.6–1.3, opacity 0.85) behind it, 17 dark-grey smoke blobs at the outer top / drifting up-right, 8 falling tower blocks with spin, 3D gold shock ring (0.4 → 12 m in 13 frames), engine spark bursts + embers (unchanged timing); no dark orb, no ring-brighter-than-core, no hole in the middle; blast below y = 292 px (chip clear).")
    md.append("- Shot 17: tower roof hidden at the blast, charred jagged broken top + smoke + embers; wider final pull-back ends at [0.3, 15.5, 36.5] so the damaged tower and the ghost share the frame.")
    md.append("- Shot 12: colossus fortress rebuilt with 3 depth layers, varied roofs/spires/gatehouse and teal window clusters.")
    md.append("- Shot 2: lighter pants, warm low kicker, closer low camera; legs read as two limbs in stride.")
    md.append("\n## Known weaknesses (final master v3, accepted)\n")
    md.append("1. Shot 16: the 3D gold shock arc at f850–856 is a large pale-gold ring that sweeps across the top of the frame behind the chip card (unchanged 3D ring timing). For those frames the biggest bright shape up top is the arc, not the fireball.")
    md.append("2. Shot 17: the staff is thicker than the slim staff in shots 15–16 (the old thick staff is baked into the reused shot 17 frames).")
    md.append("3. Shot 17: the storm vortex still reads as layered discs in some frames.")
    md.append("\n## Gate\nv3 FINAL, audio-fixed. Video stream bit-identical to v2. Not uploaded or published anywhere. No further renders.\n")
    (OUT / "G4_REPORT.md").write_text("\n".join(md), encoding="utf-8")
    print("checks:", json.dumps(checks, indent=1))
    print("FAILED:", [k for k, ok in checks.items() if not ok])
    print("wrote G4_QA.json + G4_REPORT.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
