"""Prepare one separate evidence folder per locally available reference."""
from pathlib import Path
import argparse
import csv
import subprocess as sp
import sys

KIT_ROOT = Path(__file__).resolve().parents[1]
CANDIDATE_VIDEO_EDITING = [
    KIT_ROOT.parent / "video-editing",
    Path.home() / ".gemini" / "config" / "skills" / "video-editing",
    Path.home() / ".agents" / "skills" / "video-editing",
]
SKILL = next(
    (d for d in CANDIDATE_VIDEO_EDITING if (d / "scripts" / "inspect_video.py").exists()),
    CANDIDATE_VIDEO_EDITING[0],
)
SOURCES_CSV = next(
    (p for p in [KIT_ROOT / "references" / "sources.csv", SKILL / "references" / "sources.csv"] if p.exists()),
    KIT_ROOT / "references" / "sources.csv",
)


def run(source: Path, destination: Path, extra: list[str]) -> None:
    files = [
        p
        for p in source.iterdir()
        if p.is_file() and p.suffix.lower() in {".mp4", ".mov", ".m4v", ".mkv", ".webm"}
    ]
    destination.mkdir(parents=True, exist_ok=False)
    with SOURCES_CSV.open(encoding="utf-8") as rows, (destination / "coverage.csv").open(
        "x", newline="", encoding="utf-8"
    ) as out:
        writer = csv.writer(out)
        writer.writerow(["ID", "group", "scan", "visual_review"])
        for row in csv.DictReader(rows):
            key, youtube = row["ref"], row["youtube_id"]
            options = [
                p
                for p in files
                if p.stem == key or p.stem == youtube or p.stem.endswith("[" + youtube + "]")
            ]
            status = "missing"
            if len(options) > 1:
                status = "ambiguous"
            if len(options) == 1:
                result = sp.run(
                    [
                        sys.executable,
                        str(SKILL / "scripts" / "inspect_video.py"),
                        str(options[0].resolve()),
                        str(destination / key),
                        *extra,
                    ]
                )
                status = "scanned" if result.returncode == 0 else "failed"
            print(key, status, flush=True)
            writer.writerow([key, row["group"], status, "pending"])
            out.flush()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("destination", type=Path, help="An unused directory for this run")
    p.add_argument("--ocr", action="store_true")
    p.add_argument("--stride", type=int)
    p.add_argument("--language", default="eng")
    a = p.parse_args()
    extra = ["--ocr", "--language", a.language] if a.ocr else []
    if a.stride is not None:
        if a.stride < 1:
            p.error("stride must be positive")
        extra.extend(["--stride", str(a.stride)])
    run(a.source, a.destination, extra)
