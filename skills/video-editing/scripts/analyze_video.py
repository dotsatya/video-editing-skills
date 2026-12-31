"""Frame-by-frame video analyzer, audio checker, contact-sheet builder,
and automatic defect/correction reporter.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import video_review_core as core  # noqa: E402


def _decode_luma_frames(video_path: Path, w: int = 64, h: int = 64) -> np.ndarray:
    raw = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-vf",
            f"scale={w}:{h}",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "gray",
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    frames = np.frombuffer(raw, np.uint8)
    count = len(frames) // (w * h)
    if count == 0:
        return np.zeros((0, h, w), dtype=np.float32)
    return frames[: count * w * h].reshape(count, h, w).astype(np.float32)


def _grab_frame(video_path: Path, t: float, w: int | None = None, h: int | None = None) -> Image.Image:
    vf_args = ["-vf", f"scale={w}:{h}"] if (w and h) else []
    meta = core.ffprobe_metadata(video_path)
    out_w = w or meta["width"]
    out_h = h or meta["height"]
    raw = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-ss",
            f"{max(0.0, t):.3f}",
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            *vf_args,
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    expected = out_w * out_h * 3
    if len(raw) < expected:
        return Image.new("RGB", (out_w, out_h), (0, 0, 0))
    return Image.fromarray(np.frombuffer(raw[:expected], np.uint8).reshape(out_h, out_w, 3))


def _detect_scene_cuts(video_path: Path, threshold: float = 0.25) -> list[float]:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "info",
            "-i",
            str(video_path),
            "-vf",
            f"select='gt(scene,{threshold})',showinfo",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    cuts: list[float] = []
    for line in proc.stderr.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            cuts.append(round(float(m.group(1)), 3))
    return cuts


def _analyze_audio(video_path: Path, has_audio: bool, duration: float) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    defects: list[dict[str, Any]] = []
    if not has_audio:
        defects.append(
            {
                "code": "NO_AUDIO_STREAM",
                "severity": "critical",
                "timestamp_s": 0.0,
                "message": "Video contains no audio stream.",
                "fix": "Mux mastered voice/music/SFX stream targeting -11 to -18 LUFS.",
            }
        )
        return {"has_audio": False}, defects

    proc = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "info",
            "-i",
            str(video_path),
            "-af",
            "volumedetect,silencedetect=n=-45dB:d=1.2",
            "-vn",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    stderr = proc.stderr
    mean_m = re.search(r"mean_volume:\s*(-?[0-9.]+)\s*dB", stderr)
    max_m = re.search(r"max_volume:\s*(-?[0-9.]+)\s*dB", stderr)
    mean_db = float(mean_m.group(1)) if mean_m else -91.0
    max_db = float(max_m.group(1)) if max_m else -91.0

    silences = [
        float(m.group(1))
        for m in re.finditer(r"silence_duration:\s*([0-9.]+)", stderr)
    ]
    total_silence = round(sum(silences), 3)

    if mean_db < -42.0:
        defects.append(
            {
                "code": "AUDIO_TOO_QUIET",
                "severity": "critical",
                "timestamp_s": 0.0,
                "message": f"Audio mean volume is {mean_db:.1f} dB (silent or near-silent).",
                "fix": "Check audio mix/stem routing and loudnorm to -14 LUFS (-11 to -18 LUFS).",
            }
        )
    if max_db >= -0.1:
        defects.append(
            {
                "code": "AUDIO_CLIPPING",
                "severity": "critical",
                "timestamp_s": 0.0,
                "message": f"Audio peak reached {max_db:.2f} dBFS (digital clipping risk).",
                "fix": "Apply soft limiter (alimiter=limit=-1.0dB) and two-pass loudnorm (TP=-1.0).",
            }
        )
    if duration > 4.0 and total_silence > duration * 0.65:
        defects.append(
            {
                "code": "EXCESSIVE_SILENCE",
                "severity": "major",
                "timestamp_s": 0.0,
                "message": f"Audio is silent for {total_silence:.2f}s of {duration:.2f}s.",
                "fix": "Tighten pauses and add low-level ambient music bed (-14 to -18 dB under voice).",
            }
        )

    return {
        "has_audio": True,
        "mean_volume_db": mean_db,
        "max_volume_db": max_db,
        "silence_total_s": total_silence,
    }, defects


def _build_contact_sheet(
    video_path: Path,
    times: list[float],
    out_path: Path,
    *,
    cols: int = 6,
    thumb_w: int = 320,
) -> None:
    meta = core.ffprobe_metadata(video_path)
    w, h = meta["width"], meta["height"]
    th = max(2, int(round(thumb_w * h / w / 2) * 2)) if w else 180
    rows = max(1, (len(times) + cols - 1) // cols)
    sheet = Image.new("RGB", (cols * (thumb_w + 8) + 8, rows * (th + 28) + 8), (12, 12, 14))
    draw = ImageDraw.Draw(sheet)
    for idx, t in enumerate(times):
        x = 8 + (idx % cols) * (thumb_w + 8)
        y = 8 + (idx // cols) * (th + 28)
        frame_img = _grab_frame(video_path, t, thumb_w, th)
        sheet.paste(frame_img, (x, y))
        draw.text((x + 2, y + th + 6), f"{t:6.2f}s", fill=(235, 228, 210))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, quality=90)


def _check_border_edge_activity(
    video_path: Path, times: list[float], platform: str
) -> list[dict[str, Any]]:
    """Measure pixel edge density inside unsafe platform edge margins."""
    defects: list[dict[str, Any]] = []
    meta = core.ffprobe_metadata(video_path)
    w, h = meta["width"], meta["height"]
    safe = core.safe_zone_rect(w, h, platform)

    sample_times = times[:: max(1, len(times) // 6)]
    for t in sample_times:
        arr = np.asarray(_grab_frame(video_path, t).convert("L"), dtype=np.float32)
        gx = np.abs(np.diff(arr, axis=1, prepend=arr[:, :1]))
        gy = np.abs(np.diff(arr, axis=0, prepend=arr[:1, :]))
        edges = (gx + gy) > 65.0

        # Mask out the safe inner region to measure high-contrast UI/text clutter in unsafe zone
        unsafe_mask = np.ones((h, w), dtype=bool)
        unsafe_mask[safe["top"] : safe["bottom"], safe["left"] : safe["right"]] = False
        unsafe_edge_ratio = float(edges[unsafe_mask].mean()) if unsafe_mask.any() else 0.0
        if unsafe_edge_ratio > 0.14:
            defects.append(
                {
                    "code": "UNSAFE_MARGIN_EDGE_DENSITY",
                    "severity": "major",
                    "timestamp_s": round(t, 2),
                    "message": (
                        f"High contrast graphic/text edge density ({unsafe_edge_ratio:.2%}) "
                        f"detected inside {platform} unsafe UI margin at t={t:.2f}s."
                    ),
                    "fix": (
                        f"Move captions/graphics at t={t:.2f}s inside safe rect "
                        f"x:{safe['left']}..{safe['right']}, y:{safe['top']}..{safe['bottom']}."
                    ),
                }
            )
            break
    return defects


def analyze_video_file(
    video_path: Path,
    out_dir: Path,
    *,
    platform: str | None = None,
    layout_spec_path: Path | None = None,
    sample_count: int = 24,
    extract_cuts: bool = False,
) -> dict[str, Any]:
    """Run full frame-by-frame analysis, audio QA, contact sheet, and defect detection."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fingerprint = core.compute_file_fingerprint(video_path)
    fps = fingerprint["fps"] or 30.0
    duration = fingerprint["duration"]
    resolved_platform = platform or (
        "shorts" if fingerprint["height"] > fingerprint["width"] else "youtube"
    )

    defects: list[dict[str, Any]] = []
    luma_frames = _decode_luma_frames(video_path)
    n_frames = len(luma_frames)

    if n_frames == 0:
        defects.append(
            {
                "code": "NO_DECODABLE_FRAMES",
                "severity": "critical",
                "timestamp_s": 0.0,
                "message": "Video decoded zero frames.",
                "fix": "Re-render video with valid yuv420p stream.",
            }
        )
    else:
        means = luma_frames.mean(axis=(1, 2))
        stds = luma_frames.std(axis=(1, 2))
        p95 = np.percentile(luma_frames.reshape(n_frames, -1), 95, axis=1)

        # Frame 0 thumbnail check
        if means[0] < 10.0 or stds[0] < 4.0:
            defects.append(
                {
                    "code": "FRAME_0_BLACK",
                    "severity": "critical",
                    "timestamp_s": 0.0,
                    "message": f"Frame 0 thumbnail is near-black/empty (luma={means[0]:.1f}, std={stds[0]:.1f}).",
                    "fix": "Ensure Frame 0 opens on a composed cover frame (never black/empty fade-in).",
                }
            )

        # White flash / brightness spike check across EVERY frame
        win = 9
        padded = np.pad(means, win // 2, mode="edge")
        med = np.array([np.median(padded[i : i + win]) for i in range(n_frames)])
        flash_flags = (
            (means > 205.0)
            | ((means - med) > 42.0)
            | ((p95 > 250.0) & ((means - med) > 26.0))
        )
        if flash_flags.any():
            idx = int(np.nonzero(flash_flags)[0][0])
            t_flash = round(idx / fps, 3)
            defects.append(
                {
                    "code": "WHITE_FLASH",
                    "severity": "critical",
                    "timestamp_s": t_flash,
                    "message": f"Unintended white flash / brightness spike at t={t_flash:.3f}s (frame {idx}, luma={means[idx]:.1f}).",
                    "fix": f"Inspect t={t_flash:.3f}s ±0.1s and replace cut gap or strobe with clean transition.",
                }
            )

        # Frozen / static dead stretch (> 3.0 s with zero visual motion)
        if n_frames > 2:
            diffs = np.mean(np.abs(np.diff(luma_frames, axis=0)), axis=(1, 2))
            static_run = 0
            max_static_run = 0
            static_start_idx = 0
            for idx, d in enumerate(diffs):
                if d < 0.35:
                    static_run += 1
                    if static_run > max_static_run:
                        max_static_run = static_run
                        static_start_idx = idx - static_run + 1
                else:
                    static_run = 0
            static_sec = max_static_run / fps
            if static_sec > 3.0:
                t_st = round(static_start_idx / fps, 2)
                defects.append(
                    {
                        "code": "DEAD_STATIC_STRETCH",
                        "severity": "major",
                        "timestamp_s": t_st,
                        "message": f"Static/frozen stretch of {static_sec:.2f}s starting at t={t_st:.2f}s.",
                        "fix": f"Add camera drift, ambient micro-motion, or beat cutaway across t={t_st:.2f}s..{t_st+static_sec:.2f}s.",
                    }
                )

    # Save Frame 0 + contact sheet
    _grab_frame(video_path, 0.0).save(out_dir / "frame_0000.png")
    eff_samples = min(max(6, sample_count), max(1, n_frames))
    sample_times = [
        round(float(t), 3)
        for t in np.linspace(0.0, max(0.0, duration - 0.05), eff_samples)
    ]
    _build_contact_sheet(video_path, sample_times, out_dir / "contact_sheet.jpg")

    cuts = _detect_scene_cuts(video_path)
    if extract_cuts and cuts:
        cuts_dir = out_dir / "cuts"
        cuts_dir.mkdir(parents=True, exist_ok=True)
        for idx, tc in enumerate(cuts):
            _grab_frame(video_path, max(0.0, tc - 0.06)).save(
                cuts_dir / f"cut_{idx:02d}_pre.jpg"
            )
            _grab_frame(video_path, min(duration, tc + 0.06)).save(
                cuts_dir / f"cut_{idx:02d}_post.jpg"
            )

    defects.extend(_check_border_edge_activity(video_path, sample_times, resolved_platform))

    audio_stats, audio_defects = _analyze_audio(
        video_path, fingerprint["has_audio"], duration
    )
    defects.extend(audio_defects)

    if layout_spec_path and layout_spec_path.exists():
        layout = json.loads(layout_spec_path.read_text(encoding="utf-8"))
        defects.extend(core.measure_layout_spec(layout))

    report = {
        "fingerprint": fingerprint,
        "platform": resolved_platform,
        "safe_zone_rect": core.safe_zone_rect(
            fingerprint["width"], fingerprint["height"], resolved_platform
        ),
        "frames_decoded": n_frames,
        "sampled_timestamps_s": sample_times,
        "scene_cuts_s": cuts,
        "audio": audio_stats,
        "artifacts": {
            "frame_0": str((out_dir / "frame_0000.png").resolve()),
            "contact_sheet": str((out_dir / "contact_sheet.jpg").resolve()),
        },
        "defects": defects,
    }
    (out_dir / "analysis.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Path to rendered MP4/MOV/WebM")
    ap.add_argument("--out", type=Path, default=Path("qa_review"), help="Output review folder")
    ap.add_argument("--platform", default=None, help="shorts | reels | tiktok | youtube | feed_4_5 | square")
    ap.add_argument("--layout", type=Path, default=None, help="Optional JSON layout spec with exact boxes")
    ap.add_argument("--samples", type=int, default=24, help="Frames on contact sheet")
    ap.add_argument("--extract-cuts", action="store_true", help="Grab +-0.06s frames at every cut")
    args = ap.parse_args(argv)

    report = analyze_video_file(
        args.video,
        args.out,
        platform=args.platform,
        layout_spec_path=args.layout,
        sample_count=args.samples,
        extract_cuts=args.extract_cuts,
    )
    print(f"Analyzed {args.video} ({report['frames_decoded']} frames) -> {args.out / 'analysis.json'}")
    print(f"Defects detected: {len(report['defects'])}")
    for d in report["defects"]:
        print(f"  [{d['severity'].upper()}] {d['code']} @ t={d.get('timestamp_s', '-')}: {d['message']}")
        print(f"     Fix: {d['fix']}")
    return 1 if any(d.get("severity") == "critical" for d in report["defects"]) else 0


if __name__ == "__main__":
    sys.exit(main())
