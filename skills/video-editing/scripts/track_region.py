"""Measure a high-contrast region on every frame, using normalized full-picture coordinates."""
import argparse
import csv
from pathlib import Path

import numpy as np
from inspect_video import frames, probe


def run(a):
    x, y, w, h = a.box
    if not (min(x,y) >= 0 and min(w,h) > 0 and x+w <= 1 and y+h <= 1):
        raise ValueError("Keep the requested rectangle inside the picture")
    src = a.video.resolve(strict=True)
    stream = probe(src, "-select_streams", "v:0", "-show_streams")["streams"][0]
    width, height = stream["width"], stream["height"]
    if any(abs(s.get("rotation", 0)) % 180 == 90 for s in stream.get("side_data_list", [])):
        width, height = height, width
    x0,y0,x1,y1 = round(x*width),round(y*height),round((x+w)*width),round((y+h)*height)
    if x1 <= x0 or y1 <= y0:
        raise ValueError("Region is smaller than a pixel")
    timing = probe(src, "-select_streams", "v:0", "-show_frames", "-show_entries",
                   "frame=best_effort_timestamp_time")["frames"]
    times = [float(row["best_effort_timestamp_time"]) for row in timing]
    with a.output.open('x', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["frame", "seconds", "pixels", "x", "y", "w", "h", "median_hex"])
        n = 0
        for i, rgb in enumerate(frames(src, width, height)):
            roi = rgb[y0:y1,x0:x1]
            gray = np.sum(roi.astype(np.uint16)*np.array([54,183,19],dtype=np.uint16),axis=2) / 256
            ys,xs = np.where(gray > a.threshold if a.polarity=="light" else gray < a.threshold)
            fields = [""]*5
            if len(xs):
                box = [(xs.min()+x0)/width, (ys.min()+y0)/height,
                       (np.ptp(xs)+1)/width, (np.ptp(ys)+1)/height]
                color = "#%02x%02x%02x" % tuple(np.median(roi[ys,xs],axis=0).astype(int))
                fields = [round(float(v),6) for v in box] + [color]
            writer.writerow([i,round(times[i]-times[0],6),len(xs),*fields])
            n += 1
        if n != len(times):
            raise RuntimeError("Frame and timestamp counts differ. Discard the incomplete analysis.")
    print(f"Measured {n} frames. Verify masks against visible text.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--box", type=float, nargs=4, required=True)
    p.add_argument("--threshold", type=int, choices=range(0,256), metavar="0-255", default=120)
    p.add_argument("--polarity", choices=("light","dark"), default="light")
    run(p.parse_args())
