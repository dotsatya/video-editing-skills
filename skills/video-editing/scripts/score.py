"""Score the agent's observations. Use --require-pass VIDEO to check a delivery."""
import argparse
import hashlib
import json
from decimal import Decimal
from pathlib import Path

CHECKS = ("brief", "subject", "anatomy", "movement", "physics",
          "continuity", "camera", "lighting_image", "typography_graphics", "audio_sync")


def fingerprint(path):
    digest = hashlib.sha256()
    with path.open("rb") as video:
        for chunk in iter(lambda: video.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def blank(total):
    return {
        "total_frames": total, "seen_ranges_inclusive": [],
        "normal_playback_verified": False, "audio_or_silence_verified": False,
        "required_checks_complete": False, "critical_issues": [],
        "possible_critical_issues": [], "other_issues": [],
        "categories": {k: {"score": "UNVERIFIED", "reason": ""} for k in CHECKS}
    }


def score(review):
    total = review["total_frames"]
    if type(total) is not int or total < 1:
        raise ValueError("Supply a positive total frame count")
    last = -1
    seen = 0
    for lo, hi in sorted(review["seen_ranges_inclusive"]):
        if type(lo) is not int or type(hi) is not int or not (0 <= lo <= hi < total):
            raise ValueError("Invalid frame range")
        seen += max(0, hi - max(last + 1, lo) + 1)
        last = max(last, hi)
    gaps = []
    if seen < total:
        gaps.append("visual coverage")
    for k in ["normal_playback_verified", "audio_or_silence_verified", "required_checks_complete"]:
        if review[k] is not True:
            gaps.append(k)
    for k in ["critical_issues", "possible_critical_issues", "other_issues"]:
        if type(review[k]) is not list:
            raise ValueError("Issue fields must be lists")
    if review["possible_critical_issues"]:
        gaps.append("suspected critical issue")
    marks = {}
    for name in CHECKS:
        entry = review["categories"][name]
        mark = entry["score"]
        if mark == "UNVERIFIED":
            gaps.append(name)
            continue
        if not isinstance(entry["reason"], str) or not entry["reason"].strip():
            raise ValueError("Explain the score or N/A for " + name)
        if mark == "N/A":
            continue
        if type(mark) not in (int, float) or not 0 <= mark <= 10:
            raise ValueError("Use 0 to 10, N/A or UNVERIFIED for " + name)
        marks[name] = Decimal(str(mark))
    if not marks:
        gaps.append("no numeric scores")
    points = sum(marks.values())
    failures = []
    if review["critical_issues"]:
        failures.append("confirmed critical issue")
    if marks and points <= 9 * len(marks):
        failures.append("overall score must be strictly above 9/10")
    failures.extend(name + " below 7/10" for name, mark in marks.items() if mark < 7)
    return {"verdict": "FIX" if failures else "REVIEW" if gaps else "PASS",
            "provisional": bool(gaps), "visual_frames": f"{seen}/{total}",
            "scored_categories": len(marks),
            "score_out_of_10": float(points / len(marks)) if marks else None,
            "fix_reasons": failures, "missing_or_unresolved": gaps,
            "critical_issues": review["critical_issues"]}


def delivery_check(review, video):
    """A score for a previous render never authorizes a different export."""
    export = review.get("export", {})
    if (export.get("decoded_frames") != review["total_frames"]
            or export.get("sha256") != fingerprint(video)):
        return {"verdict": "REVIEW", "provisional": True, "can_show_video": False,
                "score_out_of_10": None, "missing_or_unresolved": [
                    "Export or frame count does not match the scan. Scan and review this file."]}
    result = score(review)
    result["can_show_video"] = result["verdict"] == "PASS"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    parser.add_argument("--require-pass", type=Path, metavar="VIDEO",
                        help="Verify the scanned file and exit successfully only on PASS")
    args = parser.parse_args()
    try:
        review = json.loads(args.review.read_text(encoding="utf-8"))
        if args.require_pass is None:
            print(json.dumps(score(review), indent=2))
            return 0
        result = delivery_check(review, args.require_pass)
    except (OSError, ValueError, KeyError, AttributeError, TypeError) as exc:
        print(json.dumps({"verdict": "REVIEW", "can_show_video": False,
                          "error": str(exc)}, indent=2))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["can_show_video"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
