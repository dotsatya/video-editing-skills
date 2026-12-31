"""Make a local visual inspection kit for a single video. No online calls."""
import argparse
import csv
import io
import json
import math
import shutil
import subprocess as sp
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from score import blank, fingerprint


def probe(src, *flags):
    cmd = ["ffprobe", "-v", "error", *flags, "-of", "json", str(src)]
    return json.loads(sp.check_output(cmd))


def csvfile(path, keys, rows):
    with path.open("w", newline="", encoding="utf8") as f:
        w = csv.writer(f)
        w.writerow(keys.split())
        w.writerows(rows)


def frames(src, width, height):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(src),
           "-map", "0:v:0", "-vf", f"scale={width}:{height}:flags=area",
           "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    with sp.Popen(cmd, stdout=sp.PIPE) as proc:
        while True:
            data = proc.stdout.read(3 * width * height)
            if not data:
                break
            yield np.frombuffer(data, np.uint8).reshape(height, width, 3)
        if proc.wait():
            raise RuntimeError("Decode error. No full coverage claim is justified.")


def detect_text(im, number, pts, lang):
    blob = io.BytesIO()
    im.save(blob, format="PNG")
    args = ["tesseract", "stdin", "stdout", "-l", lang, "--psm", "11", "tsv"]
    output = sp.check_output(args, input=blob.getvalue()).decode("utf-8")
    for w in csv.DictReader(io.StringIO(output), delimiter="\t", quoting=csv.QUOTE_NONE):
        if not (w.get("text") or "").strip() or int(w["level"]) != 5:
            continue
        box = [round(int(w[k]) / s, 5) for k, s in zip(
            ["left", "top", "width", "height"], [im.width, im.height] * 2)]
        yield [number, pts, w["text"], w["conf"], *box]


def inspect(a):
    src, out = a.video.resolve(strict=True), a.output
    before = src.stat()
    info = probe(src, "-show_streams", "-show_format")
    stream = next(s for s in info["streams"] if s["codec_type"] == "video")
    timing = probe(src, "-select_streams", "v:0", "-show_frames",
                   "-show_entries", "frame=best_effort_timestamp_time,duration_time")["frames"]
    if not timing or any("best_effort_timestamp_time" not in t for t in timing):
        raise ValueError("Presentation timestamps unavailable. Inspect manually.")
    times = [float(t["best_effort_timestamp_time"]) for t in timing]
    pts = [round(t - times[0], 6) for t in times]
    if any(t < s for s, t in zip(pts, pts[1:])):
        raise ValueError("Presentation time is not monotonic. Check the source.")
    end = (pts[-1] + float(timing[-1]["duration_time"]) if "duration_time" in timing[-1]
           else float(stream["duration"]) if "duration" in stream else "")
    sw, sh = stream["width"], stream["height"]
    rotation = next((i["rotation"] for i in stream.get("side_data_list", []) if "rotation" in i), 0)
    if abs(rotation) % 180 == 90:
        sw, sh = sh, sw
    width = min(900 if a.ocr else 360, sw)
    height = max(1, round(width * sh / sw))
    stride = a.stride or max(1, round(len(pts) / (pts[-1] or 1) / 2))
    out.mkdir(parents=True, exist_ok=False)
    data, words, contacts = [], [], []
    prev = None
    thumb = (180, max(6, round(180 * height / width)))
    tile = (thumb[0], thumb[1]+24)
    page = None
    for i, arr in enumerate(frames(src, width, height)):
        if i >= len(pts):
            raise RuntimeError("Frame and timestamp counts differ")
        im = Image.fromarray(arr)
        small = im.resize(thumb, Image.Resampling.BOX)
        rgb = np.asarray(small).astype(np.int16)
        diff = np.mean(np.abs(rgb - prev), axis=2) if prev is not None else np.zeros(rgb.shape[:2])
        prev = rgb
        changed = np.mean(diff > 30)
        delta = float(diff.mean())
        candidate = delta >= a.cut and changed > .38
        bands = np.array_split(diff, 3)
        data.append([i, pts[i], round(delta, 3), round(float(changed), 4),
                     *(round(float(b.mean()), 3) for b in bands), int(candidate)])
        if i % stride == 0 or candidate or i == len(pts)-1:
            n = len(contacts)
            contacts.append(i)
            if n % 20 == 0:
                page = Image.new("RGB", (tile[0]*5, tile[1]*4), "#10211f")
            x, y = n % 5 * tile[0], (n % 20 // 5) * tile[1]
            page.paste(small, (x,y))
            ImageDraw.Draw(page).text((x+6,y+thumb[1]+4), f"{i}    {pts[i]:.3f}s", fill="white")
            if n % 20 == 19 or i == len(pts)-1:
                page.save(out / f"sheet-{n//20+1:03}.jpg", quality=94)
            if a.ocr:
                words.extend(detect_text(im, i, pts[i], a.language))
    if len(data) != len(pts):
        raise RuntimeError("Incomplete decode. Do not issue a full review.")
    # Collapse adjacent peaks to the largest change. Confirm cuts on both sides.
    starts = [0]
    for i, row in enumerate(data):
        if row[-1] and row[2] == max(v[2] for v in data[max(0,i-2):i+3]) and (
                starts[-1] == 0 or i - starts[-1] > 2):
            starts.append(i)
    spans = []
    for number, (lo, hi) in enumerate(zip(starts, starts[1:]+[len(pts)]), 1):
        spans.append([number, lo, hi-1, pts[lo], pts[hi] if hi<len(pts) else end])
    csvfile(out / "frames.csv", "frame seconds rgb_change fraction_changed upper middle lower possible_cut", data)
    csvfile(out / "shots.csv", "candidate_shot first last start_s end_s_exclusive purpose camera action_expression light_environment composition graphics captions transition evidence", [s+[""]*9 for s in spans])
    csvfile(out / "events.csv", "shot layer first_frame settled_frame last_stable_frame last_frame text line_breaks font_estimate weight italic hex x y w h alignment transform easing trigger occlusions evidence", [])
    if a.ocr:
        csvfile(out / "words.csv", "frame seconds guess confidence x y w h", words)
    meta = {"source": src.name, "display_size": [sw, sh], "avg_frame_rate": stream.get("avg_frame_rate"),
            "audio_streams": sum(s["codec_type"] == "audio" for s in info["streams"]),
            "first_video_pts_s": times[0], "decoded_frames": len(pts), "candidate_starts": starts,
            "contact_sheet_frames": contacts, "ocr_on_sheet_frames": a.ocr,
            "warning": "Machine scan only. Inspect images and playback before marking any frames reviewed."}
    (out / "summary.json").write_text(json.dumps(meta, indent=2))
    review = blank(len(pts))
    review["export"] = {"sha256": fingerprint(src), "decoded_frames": len(pts)}
    after = src.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError("Video changed during the scan. Review the finished export afresh.")
    (out / "review.json").write_text(json.dumps(review, indent=2), encoding="utf-8")
    print(f"{len(data)} frames measured, {len(spans)} candidate shots, {len(contacts)} thumbnails, {len(words)} OCR guesses.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("output", type=Path, help="New, unused directory")
    parser.add_argument("--cut", type=float, default=28, help="Mean proxy RGB change, 0 to 255")
    parser.add_argument("--stride", type=int, help="Contact sheet interval in frames, default around twice per second")
    parser.add_argument("--ocr", action="store_true", help="OCR on contact sheet sample frames")
    parser.add_argument("--language", default="eng", help="Tesseract language code")
    args = parser.parse_args()
    if args.stride is not None and args.stride < 1:
        parser.error("stride must be positive")
    if args.ocr and not shutil.which("tesseract"):
        parser.error("Tesseract missing. Omit --ocr for visual scanning.")
    inspect(args)
