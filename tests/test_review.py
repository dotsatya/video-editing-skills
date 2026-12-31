"""Run with python3 -m unittest discover -s tests."""
import csv
import json
import shutil
import subprocess as sp
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "video-editing" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from score import blank, score


class GradeTests(unittest.TestCase):
    def setUp(self):
        self.r = blank(12)
        self.r.update(seen_ranges_inclusive=[[0, 5], [3, 11]], normal_playback_verified=True,
                      audio_or_silence_verified=True, required_checks_complete=True)
        for mark in self.r["categories"].values():
            mark.update(score=9.5, reason="Unit test only")

    def test_no_inferred_approval(self):
        result = score(blank(12))
        self.assertEqual(result["verdict"], "REVIEW")
        self.assertIsNone(result["score_out_of_10"])

    def test_merge_ranges(self):
        self.assertEqual(score(self.r)["visual_frames"], "12/12")
        self.assertEqual(score(self.r)["verdict"], "PASS")
        self.r["seen_ranges_inclusive"] = [[0,5],[5,10]]
        self.assertEqual(score(self.r)["verdict"], "REVIEW")

    def test_critical_overrides_mean(self):
        self.r["critical_issues"] = ["wrong value at frame 2"]
        self.assertEqual(score(self.r)["verdict"], "FIX")

    def test_missing_audio(self):
        self.r["audio_or_silence_verified"] = False
        self.assertEqual(score(self.r)["verdict"], "REVIEW")

    def test_low_category(self):
        self.r["categories"]["camera"]["score"] = 6.9
        self.assertEqual(score(self.r)["verdict"], "FIX")

    def test_inapplicable_and_unverified(self):
        self.r["categories"]["anatomy"]["score"] = "N/A"
        self.assertEqual(score(self.r)["scored_categories"], 9)
        self.assertEqual(score(self.r)["verdict"], "PASS")
        self.r["categories"]["camera"]["score"] = "UNVERIFIED"
        self.assertEqual(score(self.r)["verdict"], "REVIEW")

    def test_strict_cutoff(self):
        for grade, expected in [(8.99, "FIX"), (9, "FIX"), (9.01, "PASS")]:
            with self.subTest(grade=grade):
                for mark in self.r["categories"].values():
                    mark["score"] = grade
                result = score(self.r)
                self.assertEqual(result["score_out_of_10"], grade)
                self.assertEqual(result["verdict"], expected)

    def test_mean_before_rounding(self):
        for mark in self.r["categories"].values():
            mark["score"] = 9
        self.r["categories"]["brief"]["score"] = 9.1
        self.assertEqual(score(self.r)["score_out_of_10"], 9.01)
        self.assertEqual(score(self.r)["verdict"], "PASS")
        self.r["categories"]["movement"]["score"] = 8.9
        self.assertEqual(score(self.r)["verdict"], "FIX")

    def test_pending_critical_issue(self):
        self.r["possible_critical_issues"] = ["check final caption"]
        self.assertEqual(score(self.r)["verdict"], "REVIEW")

    def test_incomplete_playback(self):
        for key in ["normal_playback_verified", "required_checks_complete"]:
            self.r[key] = False
            self.assertEqual(score(self.r)["verdict"], "REVIEW")
            self.r[key] = True

    def test_invalid_marks(self):
        for value in [True, "9.9", 11, -1]:
            self.r["categories"]["camera"]["score"] = value
            with self.assertRaises(ValueError):
                score(self.r)

    def test_no_applicable_scores(self):
        for mark in self.r["categories"].values():
            mark["score"] = "N/A"
        self.assertEqual(score(self.r)["verdict"], "REVIEW")

    def test_invalid_ranges(self):
        self.r["seen_ranges_inclusive"] = [[0,12]]
        with self.assertRaises(ValueError):
            score(self.r)

    def test_score_requires_evidence(self):
        self.r["categories"]["camera"]["reason"] = ""
        with self.assertRaises(ValueError):
            score(self.r)


@unittest.skipUnless(shutil.which("ffprobe") and shutil.which("ffmpeg"), "Requires FFmpeg")
class ScanTests(unittest.TestCase):
    def test_known_cut_and_region(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            src = path / "test clip.mkv"
            sp.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                    "color=c=black:s=160x90:r=10:d=1,drawbox=x=0:y=0:w=160:h=90:color=white:t=fill:enable='gte(n,5)'",
                    "-c:v", "ffv1", str(src)], check=True)
            dest = path / "review"
            for tool, args in [("inspect_video.py", [dest, "--stride", "1"]),
                               ("track_region.py", [path / "region.csv", "--box", "0", "0", "1", "1"])]:
                sp.run([sys.executable, SCRIPTS / tool, src, *args], check=True)
            meta = json.loads((dest / "summary.json").read_text())
            self.assertEqual(meta["candidate_starts"], [0,5])
            self.assertEqual(meta["contact_sheet_frames"], list(range(10)))
            with (path / "region.csv").open() as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 10)
            self.assertEqual(int(rows[4]["pixels"]), 0)
            self.assertEqual(int(rows[5]["pixels"]), 160*90)
            report = dest / "review.json"
            review = json.loads(report.read_text())
            self.assertEqual(score(review)["verdict"], "REVIEW")

            def verify_exit(expected, expected_code):
                report.write_text(json.dumps(review))
                proc = sp.run([sys.executable, SCRIPTS / "score.py", report, "--require-pass", src],
                              capture_output=True, text=True)
                self.assertEqual(proc.returncode, expected_code, proc.stderr)
                result = json.loads(proc.stdout)
                self.assertEqual(result["verdict"], expected)
                self.assertIs(result["can_show_video"], expected == "PASS")

            verify_exit("REVIEW", 1)
            review.update(seen_ranges_inclusive=[[0, 9]], normal_playback_verified=True,
                          audio_or_silence_verified=True, required_checks_complete=True)
            for mark in review["categories"].values():
                mark.update(score=9, reason="Test fixture")
            verify_exit("FIX", 1)
            review["categories"]["brief"]["score"] = 9.1
            verify_exit("PASS", 0)
            review["total_frames"] = 11
            verify_exit("REVIEW", 1)
            review["total_frames"] = 10
            src.write_bytes(b"changed export")
            verify_exit("REVIEW", 1)
            review.pop("export")
            verify_exit("REVIEW", 1)


if __name__ == "__main__":
    unittest.main()
