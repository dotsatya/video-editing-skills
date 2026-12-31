"""Strict >9.00/10 video review scoring gate and SHA-256 delivery verifier."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import video_review_core as core  # noqa: E402


def build_template(analysis_path: Path, out_path: Path) -> dict:
    analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
    critical = [
        f"[{d.get('code')}] {d.get('message')} -> {d.get('fix')}"
        for d in (analysis.get("defects") or [])
        if d.get("severity") == "critical"
    ]
    template = {
        "video": (analysis.get("fingerprint") or {}).get("filename"),
        "sha256": (analysis.get("fingerprint") or {}).get("sha256"),
        "inspection": {
            "inspected_all_frames": False,
            "frames_reviewed": 0,
            "total_sampled_frames": len(analysis.get("sampled_timestamps_s") or []),
            "audio_checked": bool((analysis.get("audio") or {}).get("has_audio")),
            "safe_zones_checked": False,
            "typography_measured": False,
            "critical_errors": critical,
        },
        "categories": {
            cat: {
                "applicable": True,
                "score": None,
                "reason": "" if cat not in core.ALWAYS_REQUIRED_CATEGORIES else "Required",
                "notes": core.CATEGORY_LABELS[cat],
            }
            for cat in core.MANDATORY_CATEGORIES
        },
        "defects_and_fixes": analysis.get("defects") or [],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(template, indent=2) + "\n", encoding="utf-8")
    return template


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_tpl = sub.add_parser("template", help="Create 10-category review template from analysis.json")
    p_tpl.add_argument("--analysis", type=Path, required=True)
    p_tpl.add_argument("--out", type=Path, required=True)

    p_lock = sub.add_parser("lock", help="Score review (>9.00 strict) and write SHA-256 approval lock")
    p_lock.add_argument("--video", type=Path, required=True)
    p_lock.add_argument("--review", type=Path, required=True)
    p_lock.add_argument("--analysis", type=Path, default=None)
    p_lock.add_argument("--out", type=Path, default=Path("approval_lock.json"))

    p_ver = sub.add_parser("verify", help="Verify delivered video matches reviewed SHA-256 lock")
    p_ver.add_argument("--video", type=Path, required=True)
    p_ver.add_argument("--lock", type=Path, required=True)

    args = ap.parse_args(argv)

    if args.cmd == "template":
        build_template(args.analysis, args.out)
        print(f"Wrote review template -> {args.out}")
        return 0

    if args.cmd == "lock":
        review_data = json.loads(args.review.read_text(encoding="utf-8"))
        analysis_data = (
            json.loads(args.analysis.read_text(encoding="utf-8"))
            if args.analysis
            else None
        )
        result, code = core.write_approval_lock(
            args.video, review_data, args.out, analysis_data=analysis_data
        )
        print(
            f"Decision: {result['decision']} | Score: {result['overall_score']:.2f}/10 | Approved: {result['approved']}"
        )
        for blocker in result.get("blockers", []):
            print(f"  Blocker: {blocker}")
        return code

    if args.cmd == "verify":
        ok, reasons = core.verify_delivery(args.video, args.lock)
        if ok:
            print(f"DELIVERY VERIFIED: {args.video} matches approved SHA-256 lock.")
            return 0
        print("DELIVERY BLOCKED:")
        for reason in reasons:
            print(f"  - {reason}")
        return 1

    return 1


if __name__ == "__main__":
    sys.exit(main())
