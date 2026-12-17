"""Regression checks for r011, including its link-free question."""
import re
import unittest

from review_spine_067 import CASES, review_cases
from review_spine_deadlines import check_draft
from verify_r011 import FULL, CORE, PRIOR, EDITION, QUESTION, check


class ReaderCopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text, cls.core, cls.old = (p.read_bytes().decode("utf-8") for p in (FULL, CORE, PRIOR))

    def test_preserve_previous_spine(self):
        self.assertEqual(check(self.text, self.core, self.old), (195, 293))
        check_draft(FULL)
        source = (EDITION / "TRACE-0.6.8.md").read_text(encoding="utf-8")
        self.assertEqual(review_cases(self.text, source, CASES)[0], [])

    def test_standalone(self):
        plain = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", self.core)
        self.assertIn(QUESTION, plain)
        with self.assertRaisesRegex(ValueError, "Standalone"):
            check(self.text, self.core.replace(QUESTION, ""), self.old)
        with self.assertRaises(ValueError):
            check(self.text.replace(QUESTION, ""), self.core.replace(QUESTION, ""), self.old)

    def test_damaged_copy(self):
        for clause in ("file access alone gives no permission to reuse", "the agreed text",
                       "14:59:31", "unanswered attempt counts", "Try three desks",
                       "kit<=17:30", "You can decline both.", "Solo use of the lamp"):
            with self.subTest(clause=clause), self.assertRaises(ValueError):
                check(self.text.replace(clause, ""), self.core, self.old)


if __name__ == "__main__":
    unittest.main()
