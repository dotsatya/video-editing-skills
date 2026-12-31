"""Automated test suite for video frame analysis, >9.0/10 scoring gate,
SHA-256 delivery lock, exact safe-zone measurement, and Shorts review kit.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
SHORTS_SCRIPTS_DIR = (
    SCRIPTS_DIR.parent.parent / "shorts-review-kit" / "scripts"
)
sys.path.insert(0, str(SCRIPTS_DIR))
sys.path.insert(0, str(SHORTS_SCRIPTS_DIR))

import analyze_video  # noqa: E402
import score as codex_score  # noqa: E402
import score_review  # noqa: E402
import shorts_audit  # noqa: E402
import video_review_core as core  # noqa: E402


def _make_full_categories(score: float, *, character_applicable: bool = True) -> dict:
    cats = {}
    for cat in core.MANDATORY_CATEGORIES:
        if not character_applicable and cat in (
            "character_consistency",
            "anatomy_expressions",
        ):
            cats[cat] = {
                "applicable": False,
                "score": None,
                "reason": "Pure UI motion graphics video without human or character subjects.",
                "notes": "Verified no characters present.",
            }
        else:
            cats[cat] = {
                "applicable": True,
                "score": score,
                "notes": f"Checked frame by frame at {score:.2f}/10.",
            }
    return cats


def _make_inspection(
    *,
    inspected_all_frames: bool = True,
    frames_reviewed: int = 30,
    total_sampled_frames: int = 30,
    audio_checked: bool = True,
    safe_zones_checked: bool = True,
    typography_measured: bool = True,
    critical_errors: list[str] | None = None,
) -> dict:
    return {
        "inspected_all_frames": inspected_all_frames,
        "frames_reviewed": frames_reviewed,
        "total_sampled_frames": total_sampled_frames,
        "audio_checked": audio_checked,
        "safe_zones_checked": safe_zones_checked,
        "typography_measured": typography_measured,
        "critical_errors": critical_errors or [],
    }


def _generate_synthetic_video(
    out_path: Path,
    *,
    width: int = 640,
    height: int = 360,
    fps: int = 10,
    duration: float = 2.0,
    flash_at_frame: int | None = None,
    black_first_frame: bool = False,
    silent_audio: bool = False,
    clipping_audio: bool = False,
) -> Path:
    """Create a real synthetic MP4 via FFmpeg + PIL for integration tests."""
    from PIL import Image, ImageDraw

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        total_frames = int(round(duration * fps))
        for i in range(total_frames):
            img = Image.new("RGB", (width, height), (28, 34, 46))
            draw = ImageDraw.Draw(img)
            if black_first_frame and i == 0:
                img = Image.new("RGB", (width, height), (0, 0, 0))
            elif flash_at_frame is not None and i == flash_at_frame:
                img = Image.new("RGB", (width, height), (255, 255, 255))
            else:
                # Moving accent card inside safe zone so frames are not frozen
                x = 90 + i * 8
                draw.rounded_rectangle(
                    [x, 70, x + 180, 190], radius=12, fill=(46, 134, 222)
                )
                draw.text((x + 20, 115), f"Beat {i}", fill=(245, 245, 245))
            img.save(tmp_dir / f"f_{i:04d}.png")

        if silent_audio:
            audio_filter = "anullsrc=r=48000:cl=stereo"
        elif clipping_audio:
            audio_filter = "sine=frequency=440:sample_rate=48000,volume=18dB"
        else:
            audio_filter = "sine=frequency=440:sample_rate=48000,volume=-14dB"

        cmd = [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-framerate",
            str(fps),
            "-i",
            str(tmp_dir / "f_%04d.png"),
            "-f",
            "lavfi",
            "-i",
            audio_filter,
            "-t",
            f"{duration:.2f}",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-shortest",
            str(out_path),
        ]
        subprocess.run(cmd, check=True)
    return out_path


class TestScoringAndGateDecisions(unittest.TestCase):
    def test_01_score_10_approves(self):
        review = {
            "categories": _make_full_categories(10.0),
            "inspection": _make_inspection(),
        }
        res = core.evaluate_review(review)
        self.assertEqual(res["decision"], "APPROVE")
        self.assertTrue(res["approved"])
        self.assertAlmostEqual(res["overall_score"], 10.0, places=2)

    def test_02_score_9_5_approves_when_all_checks_pass(self):
        review = {
            "categories": _make_full_categories(9.5),
            "inspection": _make_inspection(),
        }
        res = core.evaluate_review(review)
        self.assertEqual(res["decision"], "APPROVE")
        self.assertTrue(res["approved"])
        self.assertAlmostEqual(res["overall_score"], 9.5, places=2)

    def test_03_score_9_01_strictly_above_9_approves(self):
        cats = _make_full_categories(9.0)
        # 9 * 9.0 + 1 * 9.1 = 90.1 / 10 = 9.01
        cats["story_accuracy"]["score"] = 9.1
        review = {"categories": cats, "inspection": _make_inspection()}
        res = core.evaluate_review(review)
        self.assertAlmostEqual(res["overall_score"], 9.01, places=2)
        self.assertEqual(res["decision"], "APPROVE")
        self.assertTrue(res["approved"])

    def test_04_score_9_00_exact_fails_and_requires_fix_and_recheck(self):
        review = {
            "categories": _make_full_categories(9.0),
            "inspection": _make_inspection(),
        }
        res = core.evaluate_review(review)
        self.assertAlmostEqual(res["overall_score"], 9.0, places=2)
        self.assertEqual(res["decision"], "FIX_AND_RECHECK")
        self.assertFalse(res["approved"])

    def test_05_score_below_9_requires_fix_and_recheck(self):
        review = {
            "categories": _make_full_categories(8.4),
            "inspection": _make_inspection(),
        }
        res = core.evaluate_review(review)
        self.assertEqual(res["decision"], "FIX_AND_RECHECK")
        self.assertFalse(res["approved"])

    def test_06_incomplete_inspection_withholds_even_with_score_10(self):
        review = {
            "categories": _make_full_categories(10.0),
            "inspection": _make_inspection(
                inspected_all_frames=False, frames_reviewed=5, total_sampled_frames=30
            ),
        }
        res = core.evaluate_review(review)
        self.assertEqual(res["decision"], "WITHHOLD_INCOMPLETE")
        self.assertFalse(res["approved"])
        self.assertTrue(any("frame" in r.lower() for r in res["blockers"]))

    def test_07_critical_error_withholds_even_with_score_above_9(self):
        review = {
            "categories": _make_full_categories(9.6),
            "inspection": _make_inspection(
                critical_errors=["Frame 42: text overlaps caption zone"]
            ),
        }
        res = core.evaluate_review(review)
        self.assertEqual(res["decision"], "WITHHOLD_CRITICAL")
        self.assertFalse(res["approved"])

    def test_08_na_character_categories_allowed_with_reason_for_motion_graphics(self):
        review = {
            "categories": _make_full_categories(9.5, character_applicable=False),
            "inspection": _make_inspection(),
        }
        res = core.evaluate_review(review)
        self.assertEqual(res["decision"], "APPROVE")
        self.assertTrue(res["approved"])
        self.assertEqual(res["applicable_count"], 8)

    def test_09_improperly_skipped_core_category_fails_incomplete(self):
        cats = _make_full_categories(9.8)
        cats["audio_quality"] = {
            "applicable": False,
            "score": None,
            "reason": "",
        }
        review = {"categories": cats, "inspection": _make_inspection()}
        res = core.evaluate_review(review)
        self.assertEqual(res["decision"], "WITHHOLD_INCOMPLETE")
        self.assertFalse(res["approved"])


class TestApprovalLockAndTampering(unittest.TestCase):
    def test_10_sha256_lock_approves_exact_file_and_invalidates_on_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            video = _generate_synthetic_video(tmp_dir / "render_v1.mp4", duration=1.2)
            lock_file = tmp_dir / "approval_lock.json"
            review_file = tmp_dir / "review.json"
            review_file.write_text(
                json.dumps(
                    {
                        "categories": _make_full_categories(9.5),
                        "inspection": _make_inspection(),
                    }
                ),
                encoding="utf-8",
            )
            exit_code = score_review.main(
                [
                    "lock",
                    "--video",
                    str(video),
                    "--review",
                    str(review_file),
                    "--out",
                    str(lock_file),
                ]
            )
            self.assertEqual(exit_code, 0)
            self.assertTrue(lock_file.exists())

            # Exact file passes delivery verification
            ok_code = score_review.main(
                ["verify", "--video", str(video), "--lock", str(lock_file)]
            )
            self.assertEqual(ok_code, 0)

            # Mutating even 1 byte invalidates prior approval
            with video.open("ab") as fh:
                fh.write(b"\x00")
            fail_code = score_review.main(
                ["verify", "--video", str(video), "--lock", str(lock_file)]
            )
            self.assertNotEqual(fail_code, 0)


class TestFrameAudioAndMeasurementAnalysis(unittest.TestCase):
    def test_11_clean_video_analysis_and_contact_sheet(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            video = _generate_synthetic_video(tmp_dir / "clean.mp4", duration=2.0)
            out_dir = tmp_dir / "qa"
            report = analyze_video.analyze_video_file(video, out_dir)
            self.assertTrue((out_dir / "contact_sheet.jpg").exists())
            self.assertTrue((out_dir / "frame_0000.png").exists())
            self.assertEqual(report["defects"], [])
            self.assertTrue(report["audio"]["has_audio"])

    def test_12_white_flash_detection_emits_correction_instruction(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            video = _generate_synthetic_video(
                tmp_dir / "flash.mp4", duration=2.0, flash_at_frame=10
            )
            report = analyze_video.analyze_video_file(video, tmp_dir / "qa")
            codes = [d["code"] for d in report["defects"]]
            self.assertIn("WHITE_FLASH", codes)
            self.assertTrue(
                any(d.get("fix") and d.get("timestamp_s") is not None for d in report["defects"])
            )

    def test_13_black_frame_zero_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            video = _generate_synthetic_video(
                tmp_dir / "black0.mp4", duration=1.5, black_first_frame=True
            )
            report = analyze_video.analyze_video_file(video, tmp_dir / "qa")
            codes = [d["code"] for d in report["defects"]]
            self.assertIn("FRAME_0_BLACK", codes)

    def test_14_exact_text_and_safe_zone_measurement(self):
        layout = {
            "width": 1080,
            "height": 1920,
            "platform": "shorts",
            "elements": [
                {
                    "id": "headline",
                    "kind": "text",
                    "x": 90,
                    "y": 320,
                    "w": 900,
                    "h": 140,
                    "font_size_px": 68,
                    "font_weight": 650,
                    "has_italic_emphasis": True,
                    "accent_color": "#FFD43B",
                },
                {
                    "id": "tiny_bad_caption",
                    "kind": "caption",
                    "x": 880,
                    "y": 1700,
                    "w": 300,
                    "h": 90,
                    "font_size_px": 20,
                    "font_weight": 400,
                },
            ],
        }
        findings = core.measure_layout_spec(layout)
        codes = [f["code"] for f in findings]
        self.assertIn("SAFE_ZONE_VIOLATION", codes)
        self.assertIn("OUT_OF_BOUNDS", codes)
        self.assertIn("MOBILE_FONT_TOO_SMALL", codes)

    def test_15_silent_or_clipping_audio_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            silent_mp4 = _generate_synthetic_video(
                tmp_dir / "silent.mp4", duration=1.5, silent_audio=True
            )
            rep_silent = analyze_video.analyze_video_file(
                silent_mp4, tmp_dir / "qa_silent"
            )
            self.assertIn("AUDIO_TOO_QUIET", [d["code"] for d in rep_silent["defects"]])

            clip_mp4 = _generate_synthetic_video(
                tmp_dir / "clip.mp4", duration=1.5, clipping_audio=True
            )
            rep_clip = analyze_video.analyze_video_file(
                clip_mp4, tmp_dir / "qa_clip"
            )
            self.assertIn("AUDIO_CLIPPING", [d["code"] for d in rep_clip["defects"]])

    def test_16_shorts_audit_toolkit_checks_9_16_safe_zones_and_renders_overlay(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            short_mp4 = _generate_synthetic_video(
                tmp_dir / "short.mp4",
                width=540,
                height=960,
                fps=10,
                duration=2.0,
            )
            out_dir = tmp_dir / "shorts_qa"
            audit = shorts_audit.audit_short(short_mp4, out_dir)
            self.assertTrue((out_dir / "shorts_safezone_sheet.jpg").exists())
            self.assertEqual(audit["aspect_check"]["status"], "OK")
            self.assertIn("safe_zone_margins", audit)


class TestCodexInspectScoreAndTrackRegion(unittest.TestCase):
    def test_17_inspect_video_and_codex_score_strict_decimal_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            video = _generate_synthetic_video(tmp_dir / "codex_sample.mp4", duration=1.5)
            rev_dir = tmp_dir / "review_out"
            rc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "inspect_video.py"), str(video), str(rev_dir)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(rc.returncode, 0, rc.stderr)
            for fname in ("frames.csv", "shots.csv", "events.csv", "summary.json", "review.json", "sheet-001.jpg"):
                self.assertTrue((rev_dir / fname).exists(), f"Missing {fname}")

            rev_path = rev_dir / "review.json"
            review = json.loads(rev_path.read_text(encoding="utf-8"))
            total = review["total_frames"]
            review["seen_ranges_inclusive"] = [[0, total - 1]]
            review["normal_playback_verified"] = True
            review["audio_or_silence_verified"] = True
            review["required_checks_complete"] = True
            for cat in codex_score.CHECKS:
                review["categories"][cat] = {"score": 9.0, "reason": "Exact boundary check"}

            # 9.00 must FAIL strictly
            res_900 = codex_score.delivery_check(review, video)
            self.assertEqual(res_900["verdict"], "FIX")
            self.assertFalse(res_900["can_show_video"])

            # 9.01 must PASS
            review["categories"]["brief"] = {"score": 9.1, "reason": "Strict > 9.00 boundary"}
            rev_path.write_text(json.dumps(review, indent=2), encoding="utf-8")
            pass_run = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "score.py"), str(rev_path), "--require-pass", str(video)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(pass_run.returncode, 0, pass_run.stdout + pass_run.stderr)
            payload = json.loads(pass_run.stdout)
            self.assertTrue(payload["can_show_video"])
            self.assertEqual(payload["verdict"], "PASS")

            # Mutating video must invalidate approval
            with video.open("ab") as fh:
                fh.write(b"\x01")
            fail_run = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "score.py"), str(rev_path), "--require-pass", str(video)],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(fail_run.returncode, 0)
            self.assertFalse(json.loads(fail_run.stdout)["can_show_video"])

    def test_18_track_region_measures_normalized_boxes(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            video = _generate_synthetic_video(tmp_dir / "track_sample.mp4", duration=1.0)
            csv_out = tmp_dir / "region.csv"
            rc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "track_region.py"),
                    str(video),
                    str(csv_out),
                    "--box",
                    "0.1",
                    "0.15",
                    "0.8",
                    "0.5",
                    "--threshold",
                    "100",
                    "--polarity",
                    "light",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(rc.returncode, 0, rc.stderr)
            lines = csv_out.read_text(encoding="utf-8").splitlines()
            self.assertGreater(len(lines), 5)
            self.assertTrue(lines[0].startswith("frame,seconds,pixels,x,y,w,h,median_hex"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
