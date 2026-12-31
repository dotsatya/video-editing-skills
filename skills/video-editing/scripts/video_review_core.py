"""Core library for frame-by-frame video QA, exact safe-zone measurement,
strict >9.0/10 scoring enforcement, and SHA-256 delivery approval locks.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MANDATORY_CATEGORIES: tuple[str, ...] = (
    "story_accuracy",
    "character_consistency",
    "anatomy_expressions",
    "animation_motion",
    "physics_realism",
    "background_transitions",
    "cinematography",
    "visual_quality",
    "typography_graphics",
    "audio_quality",
)

CATEGORY_LABELS: dict[str, str] = {
    "story_accuracy": "Story and accuracy (script, hook, facts, pacing, requirements, ending)",
    "character_consistency": "Character consistency (face, identity, clothing, hair, product)",
    "anatomy_expressions": "Anatomy and expressions (hands, fingers, eyes, gestures, emotions, posture)",
    "animation_motion": "Animation and motion (keyframes, easing, movement, smoothness, timing)",
    "physics_realism": "Physics and realism (gravity, contact, collisions, weight, reflections)",
    "background_transitions": "Background and transitions (environment, continuity, flickering, cuts)",
    "cinematography": "Cinematography (camera angles, framing, focus, depth, composition)",
    "visual_quality": "Visual quality (lighting, colors, shadows, sharpness, AI artifacts)",
    "typography_graphics": "Typography and graphics (fonts, positioning, colors, captions, animation)",
    "audio_quality": "Audio quality (voice, music, sound effects, lip sync, synchronization)",
}

# Categories that apply to virtually every edited or generated video.
ALWAYS_REQUIRED_CATEGORIES: frozenset[str] = frozenset(
    {
        "story_accuracy",
        "animation_motion",
        "background_transitions",
        "cinematography",
        "visual_quality",
        "typography_graphics",
        "audio_quality",
    }
)

STRICT_APPROVAL_THRESHOLD = 9.0
CRITICAL_CATEGORY_FLOOR = 7.0

# Fractional unsafe edge margins per platform (top, bottom, left, right).
PLATFORM_SAFE_ZONES: dict[str, dict[str, float]] = {
    "shorts": {"top": 0.13, "bottom": 0.24, "left": 0.05, "right": 0.15},
    "reels": {"top": 0.13, "bottom": 0.24, "left": 0.05, "right": 0.14},
    "tiktok": {"top": 0.12, "bottom": 0.25, "left": 0.05, "right": 0.15},
    "youtube": {"top": 0.05, "bottom": 0.30, "left": 0.05, "right": 0.05},
    "landscape": {"top": 0.05, "bottom": 0.30, "left": 0.05, "right": 0.05},
    "feed_4_5": {"top": 0.08, "bottom": 0.14, "left": 0.06, "right": 0.06},
    "square": {"top": 0.08, "bottom": 0.14, "left": 0.06, "right": 0.06},
}


def compute_sha256(file_path: Path) -> str:
    """Compute SHA-256 hex digest of a file using 1 MiB streaming chunks."""
    digest = hashlib.sha256()
    with file_path.open("rb") as fh:
        while chunk := fh.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def ffprobe_metadata(video_path: Path) -> dict[str, Any]:
    """Extract normalized video and audio metadata using ffprobe."""
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,pix_fmt",
        "-of",
        "json",
        str(video_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    payload = json.loads(proc.stdout)
    streams = payload.get("streams", [])
    fmt = payload.get("format", {})

    video_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if video_stream is None:
        raise ValueError(f"No video stream found in {video_path}")

    rate_str = video_stream.get("r_frame_rate", "0/1")
    num, den = rate_str.split("/") if "/" in rate_str else (rate_str, "1")
    fps = float(num) / float(den) if float(den) else 0.0

    width = int(video_stream.get("width", 0))
    height = int(video_stream.get("height", 0))
    duration = float(fmt.get("duration") or 0.0)
    raw_frames = video_stream.get("nb_frames")
    frame_count = int(raw_frames) if raw_frames and str(raw_frames).isdigit() else int(round(duration * fps))

    return {
        "width": width,
        "height": height,
        "fps": round(fps, 3),
        "duration": round(duration, 4),
        "frame_count": frame_count,
        "aspect_ratio": round(width / height, 4) if height else 0.0,
        "video_codec": video_stream.get("codec_name"),
        "pix_fmt": video_stream.get("pix_fmt"),
        "has_audio": audio_stream is not None,
        "audio_codec": audio_stream.get("codec_name") if audio_stream else None,
    }


def compute_file_fingerprint(video_path: Path) -> dict[str, Any]:
    """Return full cryptographic and container fingerprint of a rendered video."""
    stat = video_path.stat()
    meta = ffprobe_metadata(video_path)
    return {
        "path": str(video_path.resolve()),
        "filename": video_path.name,
        "sha256": compute_sha256(video_path),
        "size_bytes": stat.st_size,
        "mtime_ns": stat.st_mtime_ns,
        **meta,
    }


def safe_zone_rect(width: int, height: int, platform: str = "shorts") -> dict[str, int]:
    """Return safe-zone inner rectangle in pixel coordinates for a platform."""
    margins = PLATFORM_SAFE_ZONES.get(
        platform.lower(), PLATFORM_SAFE_ZONES["shorts"]
    )
    return {
        "left": int(round(width * margins["left"])),
        "top": int(round(height * margins["top"])),
        "right": int(round(width * (1.0 - margins["right"]))),
        "bottom": int(round(height * (1.0 - margins["bottom"]))),
    }


def _boxes_overlap(a: dict[str, Any], b: dict[str, Any]) -> bool:
    return not (
        a["x"] + a["w"] <= b["x"]
        or b["x"] + b["w"] <= a["x"]
        or a["y"] + a["h"] <= b["y"]
        or b["y"] + b["h"] <= a["y"]
    )


def measure_layout_spec(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Measure exact pixel bounds, platform safe zones, overlaps, and mobile font sizes."""
    width = int(spec.get("width", 1080))
    height = int(spec.get("height", 1920))
    platform = str(spec.get("platform", "shorts" if height > width else "youtube"))
    safe = safe_zone_rect(width, height, platform)
    min_font_px = max(14.0, round(min(width, height) * 0.026, 1))
    elements = spec.get("elements", [])
    findings: list[dict[str, Any]] = []

    for idx, elem in enumerate(elements):
        eid = str(elem.get("id", f"element_{idx}"))
        x = float(elem.get("x", 0))
        y = float(elem.get("y", 0))
        w = float(elem.get("w", 0))
        h = float(elem.get("h", 0))
        kind = str(elem.get("kind", "text"))

        if x < 0 or y < 0 or (x + w) > width or (y + h) > height:
            findings.append(
                {
                    "code": "OUT_OF_BOUNDS",
                    "severity": "critical",
                    "element_id": eid,
                    "message": f"{eid} ({x},{y},{w}x{h}) extends outside {width}x{height} frame.",
                    "fix": f"Clamp {eid} within [0..{width}] x [0..{height}] or shrink width/padding.",
                }
            )

        if (
            x < safe["left"]
            or y < safe["top"]
            or (x + w) > safe["right"]
            or (y + h) > safe["bottom"]
        ):
            findings.append(
                {
                    "code": "SAFE_ZONE_VIOLATION",
                    "severity": "major",
                    "element_id": eid,
                    "message": (
                        f"{eid} intrudes into {platform} UI safe margin "
                        f"(allowed box x:{safe['left']}..{safe['right']}, y:{safe['top']}..{safe['bottom']})."
                    ),
                    "fix": (
                        f"Move/resize {eid} inside x:[{safe['left']}, {safe['right']}], "
                        f"y:[{safe['top']}, {safe['bottom']}]."
                    ),
                }
            )

        if kind in ("text", "caption", "label", "pill") and "font_size_px" in elem:
            font_px = float(elem["font_size_px"])
            if font_px < min_font_px:
                findings.append(
                    {
                        "code": "MOBILE_FONT_TOO_SMALL",
                        "severity": "major",
                        "element_id": eid,
                        "message": f"{eid} font size {font_px}px is below mobile floor {min_font_px}px.",
                        "fix": f"Increase {eid} font_size_px to >= {min_font_px}px for 360px mobile readability.",
                    }
                )

    for i in range(len(elements)):
        for j in range(i + 1, len(elements)):
            a, b = elements[i], elements[j]
            if a.get("scene") and b.get("scene") and a.get("scene") != b.get("scene"):
                continue
            if _boxes_overlap(a, b):
                aid = str(a.get("id", f"element_{i}"))
                bid = str(b.get("id", f"element_{j}"))
                findings.append(
                    {
                        "code": "ELEMENT_OVERLAP",
                        "severity": "critical",
                        "element_id": f"{aid}+{bid}",
                        "message": f"Bounding boxes for '{aid}' and '{bid}' collide.",
                        "fix": f"Separate vertical/horizontal placement of '{aid}' and '{bid}' with >= 16px clear margin.",
                    }
                )

    return findings


def evaluate_review(review_data: dict[str, Any]) -> dict[str, Any]:
    """Validate inspection completeness, critical errors, and strict >9.00/10 gate."""
    categories = review_data.get("categories") or {}
    inspection = review_data.get("inspection") or {}

    incomplete_reasons: list[str] = []
    critical_errors: list[str] = [
        str(err) for err in (inspection.get("critical_errors") or []) if str(err).strip()
    ]

    if not inspection.get("inspected_all_frames", False):
        incomplete_reasons.append("Full frame-by-frame inspection was not completed.")

    reviewed_n = int(inspection.get("frames_reviewed") or 0)
    sampled_n = int(inspection.get("total_sampled_frames") or 0)
    if sampled_n <= 0 or reviewed_n < sampled_n:
        incomplete_reasons.append(
            f"Only {reviewed_n}/{sampled_n} sampled frames were reviewed."
        )

    for flag, label in (
        ("audio_checked", "Audio quality/loudness inspection was skipped."),
        ("safe_zones_checked", "Mobile/platform safe-zone check was skipped."),
        ("typography_measured", "Text and graphics position measurement was skipped."),
    ):
        if not inspection.get(flag, False):
            incomplete_reasons.append(label)

    applicable_scores: dict[str, float] = {}
    for cat in MANDATORY_CATEGORIES:
        entry = categories.get(cat)
        if not isinstance(entry, dict):
            incomplete_reasons.append(f"Missing evaluation entry for '{cat}'.")
            continue

        applicable = bool(entry.get("applicable", True))
        if not applicable:
            reason = str(entry.get("reason") or "").strip()
            if cat in ALWAYS_REQUIRED_CATEGORIES:
                incomplete_reasons.append(
                    f"Core mandatory category '{cat}' cannot be skipped as N/A."
                )
            elif not reason:
                incomplete_reasons.append(
                    f"Category '{cat}' marked N/A without a justification reason."
                )
            continue

        raw_score = entry.get("score")
        if raw_score is None or isinstance(raw_score, bool):
            incomplete_reasons.append(f"Applicable category '{cat}' is missing a numeric score.")
            continue

        score = float(raw_score)
        if score < 0.0 or score > 10.0:
            incomplete_reasons.append(f"Score for '{cat}' ({score}) is outside 0..10.")
            continue

        applicable_scores[cat] = score
        if score < CRITICAL_CATEGORY_FLOOR:
            critical_errors.append(
                f"Category '{cat}' scored {score:.2f}/10 (below critical floor {CRITICAL_CATEGORY_FLOOR:.1f})."
            )

    if not applicable_scores:
        incomplete_reasons.append("No applicable categories scored.")
        overall_score = 0.0
    else:
        overall_score = round(
            sum(applicable_scores.values()) / len(applicable_scores), 4
        )

    if incomplete_reasons:
        decision = "WITHHOLD_INCOMPLETE"
        approved = False
    elif critical_errors:
        decision = "WITHHOLD_CRITICAL"
        approved = False
    elif overall_score <= STRICT_APPROVAL_THRESHOLD:
        decision = "FIX_AND_RECHECK"
        approved = False
    else:
        decision = "APPROVE"
        approved = True

    blockers = [*incomplete_reasons, *critical_errors]
    if decision == "FIX_AND_RECHECK":
        blockers.append(
            f"Overall score {overall_score:.2f}/10 is not strictly above 9.00/10 (fix defects, re-render, and repeat full inspection)."
        )

    return {
        "decision": decision,
        "approved": approved,
        "overall_score": overall_score,
        "applicable_count": len(applicable_scores),
        "applicable_scores": applicable_scores,
        "blockers": blockers,
        "incomplete_reasons": incomplete_reasons,
        "critical_errors": critical_errors,
    }


def write_approval_lock(
    video_path: Path,
    review_data: dict[str, Any],
    out_path: Path,
    *,
    analysis_data: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], int]:
    """Evaluate review + lock SHA-256 fingerprint if strictly >9.00/10 and clean."""
    fingerprint = compute_file_fingerprint(video_path)

    if analysis_data is not None:
        analysis_sha = (analysis_data.get("fingerprint") or {}).get("sha256")
        if analysis_sha and analysis_sha != fingerprint["sha256"]:
            result = {
                "decision": "WITHHOLD_STALE_ANALYSIS",
                "approved": False,
                "overall_score": 0.0,
                "blockers": [
                    "Video file changed since analysis.json was generated; re-run full frame analysis."
                ],
                "fingerprint": fingerprint,
            }
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
            return result, 3

        # Any critical defect flagged by automated analysis blocks approval.
        auto_critical = [
            d for d in (analysis_data.get("defects") or []) if d.get("severity") == "critical"
        ]
        if auto_critical:
            insp = dict(review_data.get("inspection") or {})
            existing = list(insp.get("critical_errors") or [])
            for d in auto_critical:
                existing.append(f"[{d.get('code')}] {d.get('message')}")
            insp["critical_errors"] = existing
            review_data = {**review_data, "inspection": insp}

    eval_result = evaluate_review(review_data)
    payload = {
        **eval_result,
        "threshold_rule": "strictly > 9.00 / 10",
        "reviewed_at_utc": datetime.now(timezone.utc).isoformat(),
        "fingerprint": fingerprint,
        "categories": review_data.get("categories"),
        "inspection": review_data.get("inspection"),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    if eval_result["decision"] == "APPROVE":
        return payload, 0
    if eval_result["decision"] == "FIX_AND_RECHECK":
        return payload, 2
    return payload, 3


def verify_delivery(video_path: Path, lock_path: Path) -> tuple[bool, list[str]]:
    """Verify delivered video matches the exact approved SHA-256 fingerprint."""
    reasons: list[str] = []
    if not video_path.exists():
        return False, [f"Delivered video not found: {video_path}"]
    if not lock_path.exists():
        return False, [f"Approval lock not found: {lock_path}"]

    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    if not lock.get("approved") or lock.get("decision") != "APPROVE":
        reasons.append(f"Lock status is '{lock.get('decision')}', not APPROVE.")

    score = float(lock.get("overall_score") or 0.0)
    if score <= STRICT_APPROVAL_THRESHOLD:
        reasons.append(f"Locked score {score:.2f}/10 is not strictly above 9.00/10.")

    expected_fp = lock.get("fingerprint") or {}
    actual_sha = compute_sha256(video_path)
    actual_size = video_path.stat().st_size

    if expected_fp.get("sha256") != actual_sha:
        reasons.append(
            "SHA-256 mismatch: delivered video differs from the reviewed file. Previous approval is invalidated."
        )
    if expected_fp.get("size_bytes") != actual_size:
        reasons.append(
            f"File size mismatch ({actual_size} vs locked {expected_fp.get('size_bytes')} bytes)."
        )

    return len(reasons) == 0, reasons
