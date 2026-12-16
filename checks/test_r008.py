"""A term copied to a staff note no longer belongs to the recipient's offer."""
import unittest

from review_spine_067 import CASES, review_cases
from review_spine_deadlines import check_draft
from verify_r008 import EDITION, FULL, CORE, PREVIOUS, check


class ReaderCopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full, cls.short, cls.old = (p.read_bytes().decode() for p in (FULL, CORE, PREVIOUS))

    def test_numbered_reading(self):
        self.assertEqual(check(self.full, self.short, self.old), (189, 280))
        check_draft(FULL)
        source = (EDITION / "TRACE-0.6.8.md").read_text(encoding="utf-8")
        findings, _ = review_cases(self.full, source, CASES)
        self.assertEqual(findings, [])

    def test_offers_split_while_all_terms_remain_in_file(self):
        for cut in ("09:30 tomorrow for free.", "Your reply arrives instantly.",
                    "15:10 today is still unconfirmed.", "tomorrow, 10:00 to 10:30."):
            with self.subTest(cut=cut):
                self.assertEqual(self.full.count(cut), 1)
                broken = self.full.replace(cut, cut + "\n\n")
                self.assertEqual(self.full.split(), broken.split())
                with self.assertRaisesRegex(ValueError, "Offer after"):
                    check(broken, self.short, self.old)

    def test_cutoff_and_decline(self):
        for original, changed in (("reply here before 18:00", "reply here by 18:00"),
                                  ("You can decline both.", "You must choose one."),
                                  ("reach me here before 16:00", "be sent before 16:00")):
            with self.subTest(term=original), self.assertRaisesRegex(ValueError, "Offer after"):
                check(self.full.replace(original, changed), self.short, self.old)

    def test_entry_and_navigation(self):
        with self.assertRaisesRegex(ValueError, "Detached core"):
            check(self.full, self.short.replace("improve it or decline", "who will agree"), self.old)
        with self.assertRaisesRegex(ValueError, "Unresolved"):
            check(self.full.replace("](#s19)", "](#absent)", 1), self.short, self.old)

    def test_without_links(self):
        import re
        local = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", self.short).replace("**", "")
        self.assertNotIn("](", local)
        self.assertNotIn("http", local)
        for term in ("voluntary", "decline", "Include yourself.", "another position or scale",
                     "earlier commitments", "u = 0", "y = u × r", "refusal",
                     "no permission to contact"):
            self.assertIn(term, local)

    def test_hope_route_and_earlier_cases(self):
        from verify_r008 import check_history
        with self.assertRaisesRegex(ValueError, "Lost a route"):
            check(self.full.replace("(#hope-at-the-workshop)", "(#s19)"), self.short, self.old)
        check_history(self.full, self.old)
        for phrase in ("musician chooses desk,portal or neither", "urgency ≠ hardening ≠ irreversibility"):
            with self.subTest(phrase=phrase), self.assertRaises(ValueError):
                check_history(self.full.replace(phrase, "omitted"), self.old)

    def test_silence_is_not_an_answer(self):
        from itertools import product
        # Two complete alternatives per same background. No frequencies are assumed.
        changes = {(1 - 0, 1*r - 0*r) for r in (0, 1)}
        self.assertEqual(changes, {(1, 0), (1, 1)})
        self.assertEqual({r for r in (0, 1) if 0*r == 0}, {0, 1})
        self.assertEqual({r for r in (0, 1) if 1*r == 0}, {0})
        self.assertEqual({r for r, d in product((0, 1), repeat=2) if 1*r*d == 0}, {0, 1})
        self.assertIn("D_u=\\{1\\}", self.full)
        self.assertIn("D_y=\\{0,1\\}", self.full)

    def test_pianist(self):
        # Seconds from 18:00 on a common clock. Only the intake time varies.
        self.assertEqual({s // 60 for s in (0, 1)}, {0})
        self.assertIn("q+60<120", self.full)
        self.assertIn("q+10<120", self.full)
        for lookup in range(121):
            possible = set()
            for intake in (0, 1):
                action, duration = ("book", 60) if intake <= 0 else ("release", 10)
                finish = 60 + lookup + duration
                if finish < 180 and finish + 30 <= 240:
                    possible.add(action)
            self.assertEqual("book" in possible, lookup <= 59)
            self.assertEqual("release" in possible, lookup <= 109)


if __name__ == "__main__":
    unittest.main()
