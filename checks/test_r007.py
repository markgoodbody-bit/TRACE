"""Exercise the carry-forward check with real losses, independently of the register."""
import re
import unittest

from review_spine_067 import CASES, review_cases
from review_spine_deadlines import check_draft
from verify_r007 import EDITION, recover


class Retention(unittest.TestCase):
    def test_prior_bytes_and_deletions(self):
        for kind in ("AI-SPINE", "working"):
            prefix = "TRACE-0.6.8-" + kind
            before = (EDITION / f"{prefix}-r006.md").read_bytes()
            after = (EDITION / f"{prefix}-r007.md").read_bytes().decode()
            self.assertEqual(recover(kind, after), before)
            # The links need not break when a paragraph silently changes.
            for original, mutation in [("14:52 either way", "14:52 if convenient"),
                                       ("until 18:00 today", "until 14:52 today"),
                                       ("D ⊆ V ⊆ W", "V ⊆ W")]:
                self.assertIn(original, after)
                with self.subTest(text=kind, original=original), self.assertRaises(ValueError):
                    recover(kind, after.replace(original, mutation, 1))
            for anchor in re.findall(r'<a id="[^"]+"></a>', before.decode()):
                with self.subTest(text=kind, anchor=anchor), self.assertRaises(ValueError):
                    recover(kind, after.replace(anchor, "", 1))

    def test_six_claims_against_the_dated_source(self):
        draft = EDITION / "TRACE-0.6.8-AI-SPINE-r007.md"
        check_draft(draft)
        source = (EDITION / "TRACE-0.6.8.md").read_text(encoding="utf-8")
        findings, _ = review_cases(draft.read_text(encoding="utf-8"), source, CASES)
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
