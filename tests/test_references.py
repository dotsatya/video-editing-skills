"""Keep the three measured looks available in each installed workflow."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
LIBRARY = SKILLS / "motion-frames-explainer" / "references"
LOOKS = ("15-ember-iris.md", "14-ink-and-ivory.md", "10-obsidian-blueprint-code-reel.md")


class ReferenceTests(unittest.TestCase):
    def test_workflow_links_resolve(self):
        workflows = list(SKILLS.glob("*/SKILL.md"))
        self.assertTrue(workflows)
        for doc in workflows + [LIBRARY / "video-library.md",
                                SKILLS / "video-editing/references/style.md"]:
            paths = re.findall(r"\]\(([^)]+)\)", doc.read_text())
            for look in LOOKS:
                with self.subTest(document=doc, reference=look):
                    target = LIBRARY / "videos" / look
                    self.assertTrue(target.is_file())
                    self.assertIn(target, [(doc.parent / p).resolve() for p in paths
                                           if p.endswith(look)])

    def test_always_on_selects_primary_without_lowering_gate(self):
        rule = (ROOT / "rules/video-creation-skills.md").read_text()
        for value in ("trigger: always_on", "Use 15 · Ember iris first for motion graphics", "primary reference is **14",
                      "strictly above 9/10", "Exactly 9.00 fails", *LOOKS):
            self.assertIn(value, rule)

    def test_motion_priority_and_review(self):
        workflow = (LIBRARY.parent / "SKILL.md").read_text()
        self.assertLess(workflow.index(LOOKS[0]), workflow.index(LOOKS[1]))
        for term in ("Adam", "Range Selector", "Trim Paths", "Speed Graph"):
            self.assertIn(term, workflow)
        self.assertIn(LOOKS[0], (LIBRARY / "reusable-patterns.md").read_text())
        prompt = (SKILLS / "video-editing/references/quality.txt").read_text()
        for term in ("15 · Ember iris", "pointer contact", "Exactly 9.00 fails"):
            self.assertIn(term, prompt)

    def test_anonymous_guides_and_return_links(self):
        for look in LOOKS:
            doc = LIBRARY / "videos" / look
            content = doc.read_text()
            self.assertNotRegex(content, r"(?i)https?://|sediment:|/workspace/|\.mp4\b")
            for link in re.findall(r"\]\(([^)]+)\)", content):
                self.assertTrue((doc.parent / link).is_file(), link)
