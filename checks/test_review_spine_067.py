"""Regression cases from the Z.ai review of TRACE 0.6.7 and the Campfire replay."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import review_spine_067 as checker


PUBLISHED = checker.EDITION / "TRACE-0.6.7-AI-SPINE-r001.md"
CHANGES = {
    "B03": ("O_reader(entry) ⇏ room dry", "O_reader(entry) ⇒ room dry"),
    "B08": ("timely⊆long40 ⇒ P(checked)=1/2", "timely⊆long40 ⇒ P(checked)=1/4"),
    "B15": ("e<h strict, e≤h inclusive", "e≤h strict, e<h inclusive"),
    "B23": ("assert replay(True) == (False, True, True)", "assert replay(True) == (True, True, True)"),
    "B24": ("answer pending ⇒ ?/U", "answer pending ⇒ T/R"),
    "B42": ("paired effect on same evidence 50−30=+20 pp", "paired effect on same evidence 50−30=−20 pp"),
}


class SpineCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spine = PUBLISHED.read_text(encoding="utf-8")
        cls.source = checker.SOURCE.read_text(encoding="utf-8")

    def change(self, original, before, after):
        self.assertEqual(original.count(before), 1, before)
        return original.replace(before, after)

    def findings(self, text):
        findings, _ = checker.review(text, self.source)
        return [line.split()[0] for line in findings]

    def test_original_and_individual_changes(self):
        self.assertEqual(self.findings(self.spine), [])
        for section, pair in CHANGES.items():
            with self.subTest(section=section):
                self.assertEqual(self.findings(self.change(self.spine, *pair)), [section])

    def test_worked_deadlines_match_the_stated_rules(self):
        samples = [
            ("student enters before lesson start (<)", "student enters before lesson start (≤)"),
            ("tutor receives replacement request by cutoff (≤)", "tutor receives replacement request by cutoff (<)"),
        ]
        for before, after in samples:
            with self.subTest(before=before):
                self.assertEqual(self.findings(self.change(self.spine, before, after)), ["B15"])

    def test_combined_changes_fail_at_command_line(self):
        candidate = self.spine
        for pair in CHANGES.values():
            candidate = self.change(candidate, *pair)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "draft.md"
            path.write_text(candidate, encoding="utf-8")
            result = subprocess.run([sys.executable, checker.__file__, str(path)], text=True,
                                    capture_output=True, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(len(result.stderr.splitlines()), len(CHANGES))
        for section in CHANGES:
            self.assertIn(f"{section} (manuscript L", result.stderr)

    def test_equivalent_spellings_and_comment_preserve_the_cases(self):
        candidate = self.change(self.spine, CHANGES["B08"][0], "timely⊆long40 ⇒ P(checked)=0.5")
        candidate = self.change(candidate, CHANGES["B15"][0], "e<h strict, e<=h inclusive")
        candidate = self.change(candidate, "replacement request by cutoff (≤)", "replacement request by cutoff (<=)")
        candidate = self.change(candidate, CHANGES["B23"][0], "### B08 · Python comment\n" + CHANGES["B23"][0])
        self.assertEqual(self.findings(candidate), [])

    def test_conflicting_duplicated_or_out_of_scope_support(self):
        old = CHANGES["B03"][0]
        cases = [
            ("B03", old, old + "; " + CHANGES["B03"][1]),
            ("B08", "@L152 timely⊆long40 ⇒ P(checked)=1/2", ""),
            ("B08", "all timely on long ⇒ x=1/2", "all timely on long ⇒ x=1/4"),
            ("B08", "@L153 timely⊆short20 ⇒ P(checked)=0", "@L153 timely⊆short20 ⇒ P(checked)=1/2"),
            ("B23", CHANGES["B23"][0], "# " + CHANGES["B23"][0]),
            ("B42", "forecast trajectory 50−60=−10 pp", "forecast trajectory 60−50=+10 pp"),
            ("B42", "L713–722 / book-what-would", "L714–722 / book-what-would"),
            ("B24", "### B24 · share version", "### B24 · share version\n### B24 · duplicate"),
        ]
        for section, before, after in cases:
            with self.subTest(before=before):
                self.assertEqual(self.findings(self.change(self.spine, before, after)), [section])

    def test_current_edition_command_reports_the_changed_worked_rule(self):
        current = checker.EDITION.parent / "0.6.8" / "TRACE-0.6.8-AI-SPINE-r003.md"
        command = Path(checker.__file__).with_name("review_spine_deadlines.py")
        before = "tutor receives replacement request by cutoff (≤)"
        altered = self.change(current.read_text(encoding="utf-8"), before, before.replace("≤", "<"))
        with tempfile.TemporaryDirectory() as folder:
            draft = Path(folder) / "candidate.md"
            draft.write_text(altered, encoding="utf-8")
            result = subprocess.run([sys.executable, command, current, draft], text=True,
                                    capture_output=True, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn(current.name, result.stdout)
        self.assertIn(draft.name + ": review required: B15", result.stderr)
        self.assertIn("tutor receipt at replacement cutoff", result.stderr)

    def test_edit_outside_the_six_cases_is_named_at_command_line(self):
        before = "@L464 desk 16:14→shop [16:17,16:19]→ALL"
        candidate = self.change(self.spine, before, before.replace("ALL", "NONE"))
        with tempfile.TemporaryDirectory() as folder:
            draft = Path(folder) / "draft.md"
            draft.write_text(candidate, encoding="utf-8")
            result = subprocess.run([sys.executable, checker.__file__, str(draft)], text=True,
                                    capture_output=True, check=False)
        self.assertIn("relative to r001): B27", result.stdout)

    def test_wrong_source_and_unrecognised_document_require_review(self):
        with self.assertRaisesRegex(ValueError, "canonical source pin"):
            checker.review(self.change(self.spine, checker.SOURCE_SHA256, "0" * 64), self.source)
        with self.assertRaisesRegex(ValueError, "numbered TRACE 0.6.7"):
            checker.review("", self.source)
        with self.assertRaisesRegex(ValueError, "unclosed Markdown fence"):
            checker.review(self.spine + "\n~~~python\n", self.source)


if __name__ == "__main__":
    unittest.main()
