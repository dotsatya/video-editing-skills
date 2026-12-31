"""Shorts / Reels / TikTok 9:16 vertical QA toolkit and safe-zone visualizer."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
CANDIDATE_SCRIPT_DIRS = [
    HERE.parent.parent / "video-editing" / "scripts",
    Path.home() / ".gemini" / "config" / "skills" / "video-editing" / "scripts",
    Path.home() / ".agents" / "skills" / "video-editing" / "scripts",
]
for d in CANDIDATE_SCRIPT_DIRS:
    if (d / "analyze_video.py").exists():
        if str(d) not in sys.path:
            sys.path.append(str(d))
        break

import analyze_video  # noqa: E402
import video_review_core as core  # noqa: E402


def _draw_safezone_overlay(img: Image.Image, platform: str = "shorts") -> Image.Image:
    w, h = img.size
    safe = core.safe_zone_rect(w, h, platform)
    base = img.convert("RGBA")
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    danger = (220, 38, 38, 72)
    # Top, bottom, left, right platform chrome zones
    draw.rectangle([0, 0, w, safe["top"]], fill=danger)
    draw.rectangle([0, safe["bottom"], w, h], fill=danger)
    draw.rectangle([0, safe["top"], safe["left"], safe["bottom"]], fill=danger)
    draw.rectangle([safe["right"], safe["top"], w, safe["bottom"]], fill=danger)

    # Safe inner border (green)
    draw.rectangle(
        [safe["left"], safe["top"], safe["right"], safe["bottom"]],
        outline=(34, 197, 94, 230),
        width=max(2, w // 220),
    )
    return Image.alpha_composite(base, overlay).convert("RGB")


def audit_short(
    video_path: Path,
    out_dir: Path,
    *,
    platform: str = "shorts",
    layout_spec_path: Path | None = None,
) -> dict[str, Any]:
    """Run full frame/audio QA plus 9:16 safe-zone overlay contact sheet."""
    out_dir.mkdir(parents=True, exist_ok=True)
    base_report = analyze_video.analyze_video_file(
        video_path,
        out_dir,
        platform=platform,
        layout_spec_path=layout_spec_path,
        sample_count=18,
        extract_cuts=True,
    )
    fp = base_report["fingerprint"]
    w, h = fp["width"], fp["height"]
    ratio = w / h if h else 0.0
    is_vertical = h > w

    aspect_check = {
        "width": w,
        "height": h,
        "aspect_ratio": round(ratio, 4),
        "status": "OK" if is_vertical else "NON_VERTICAL_WARNING",
    }

    # Build safe-zone annotated sheet so mobile HUD overlaps are immediately visible
    times = base_report["sampled_timestamps_s"][:12]
    thumb_w = 270
    thumb_h = max(2, int(round(thumb_w * h / w / 2) * 2)) if w else 480
    cols = 6
    rows = max(1, (len(times) + cols - 1) // cols)
    sheet = Image.new("RGB", (cols * (thumb_w + 8) + 8, rows * (thumb_h + 28) + 8), (12, 12, 14))
    draw = ImageDraw.Draw(sheet)
    for idx, t in enumerate(times):
        frame = analyze_video._grab_frame(video_path, t)
        annotated = _draw_safezone_overlay(frame, platform).resize((thumb_w, thumb_h))
        x = 8 + (idx % cols) * (thumb_w + 8)
        y = 8 + (idx // cols) * (thumb_h + 28)
        sheet.paste(annotated, (x, y))
        draw.text((x + 2, y + thumb_h + 6), f"{t:6.2f}s", fill=(235, 228, 210))
    overlay_sheet_path = out_dir / "shorts_safezone_sheet.jpg"
    sheet.save(overlay_sheet_path, quality=90)

    cuts = base_report["scene_cuts_s"]
    cut_intervals = [
        round(cuts[i] - cuts[i - 1], 2) for i in range(1, len(cuts))
    ]

    result = {
        "aspect_check": aspect_check,
        "safe_zone_margins": core.PLATFORM_SAFE_ZONES.get(
            platform, core.PLATFORM_SAFE_ZONES["shorts"]
        ),
        "safe_zone_rect": base_report["safe_zone_rect"],
        "cut_intervals_s": cut_intervals,
        "shorts_safezone_sheet": str(overlay_sheet_path.resolve()),
        "analysis": base_report,
    }
    (out_dir / "shorts_audit.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    return result


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Path to rendered vertical Short")
    ap.add_argument("--out", type=Path, default=Path("shorts_qa"))
    ap.add_argument("--platform", default="shorts", help="shorts | reels | tiktok | feed_4_5")
    ap.add_argument("--layout", type=Path, default=None)
    args = ap.parse_args(argv)

    res = audit_short(
        args.video,
        args.out,
        platform=args.platform,
        layout_spec_path=args.layout,
    )
    print(f"Shorts audit -> {args.out / 'shorts_audit.json'}")
    print(f"Safe-zone contact sheet -> {res['shorts_safezone_sheet']}")
    return 1 if any(d.get("severity") == "critical" for d in res["analysis"]["defects"]) else 0


if __name__ == "__main__":
    sys.exit(main())
