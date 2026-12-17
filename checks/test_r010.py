"""Mutations to the travelling text and positive controls for r010."""
import json
import re
import unicodedata as u
import unittest

from review_spine_067 import CASES, review_cases
from review_spine_deadlines import check_draft
from verify_r010 import FULL, CORE, EDITION, PREVIOUS, check


def strip_marks(text):
    return "".join(c for c in u.normalize("NFD", text) if u.category(c) != "Mn")


class Copies(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text, cls.core, cls.old = (p.read_bytes().decode("utf-8")
                                       for p in (FULL, CORE, PREVIOUS))

    def test_original_and_earlier_cases(self):
        self.assertEqual(check(self.text, self.core, self.old), (194, 291))
        check_draft(FULL)
        source = (EDITION / "TRACE-0.6.8.md").read_text(encoding="utf-8")
        self.assertEqual(review_cases(self.text, source, CASES)[0], [])

    def test_mutations_to_inherited_and_added_text(self):
        for before, after in (("kit +10", "kit +11"), ("kit<=17:30", "kit=17:30"),
                              ("You can decline both.", ""),
                              ("displayed credit separately", "receipt"),
                              ("11:07 before the handover starts", "11:08"),
                              (r"\{0,2\}", r"\{0,1,2\}"),
                              ("Solo use of the lamp is still unconfirmed", "Take the lamp")):
            self.assertTrue(before in self.text, before)
            with self.subTest(before=before), self.assertRaises(ValueError):
                check(self.text.replace(before, after), self.core, self.old)

    def test_standalone_and_shared_damage(self):
        with self.assertRaisesRegex(ValueError, "Standalone"):
            check(self.text, self.core.replace("18:00:01", "18:00:00"), self.old)
        for cue in ("voluntary", "another person’s position", "both must be offered",
                    "what arrives", "even a later reply", "Keep unlike harms separate"):
            self.assertIn(cue, self.core)
            with self.assertRaises(ValueError):
                check(self.text.replace(cue, ""), self.core.replace(cue, ""), self.old)

    def test_mark_loss_is_different_from_normalisation(self):
        self.assertEqual(u.normalize("NFC", u.normalize("NFD", self.old)), self.old)
        self.assertIn("access to files ⇏ reuse", self.old)
        damaged = strip_marks(self.old)
        self.assertIn("access to files ⇒ reuse", damaged)
        self.assertIn("sent = received = understood = used", damaged)
        for sign in ("⇏", "≠", "⊄", "∉"):
            self.assertIn(sign, self.old)
            self.assertNotIn(sign, damaged)
        changed = strip_marks(self.text)
        self.assertIn("file access alone gives no permission to reuse", changed)
        self.assertIn("check separately what was sent, received, understood and used", changed)
        self.assertIn("⇒ ⇒", changed)  # The whole converted file still fails.
        with self.assertRaises(ValueError):
            check(changed, self.core, self.old)

    def test_early_kit_and_exact_boundary_are_different_probes(self):
        # Simulate just the observed Windows substitution. Python codecs differ.
        self.assertIn("kit=17:30", self.old.replace("≤", "="))
        self.assertIn("kit<=17:30", self.text.replace("≤", "="))
        self.assertNotIn("≤17:30", self.text)
        matched = re.search(r"coordinator→desk \+(\d+)min→booking \+(\d+)→kit \+(\d+)", self.text)
        a, b, c = map(int, matched.groups())
        self.assertEqual(13 + a + b, 19)
        self.assertEqual(13 + a + b + c, 29)
        self.assertEqual(14 + a + b, 20)  # booking must be strictly earlier
        self.assertEqual(14 + a + b + c, 30)
        self.assertEqual([(m <= 30, m == 30) for m in (29, 30, 31)],
                         [(True, False), (True, True), (False, False)])

    def test_lossless_ascii_transport(self):
        for source in (self.core, self.text):
            wire = json.dumps(source, ensure_ascii=True)
            self.assertTrue(wire.isascii())
            self.assertEqual(json.loads(strip_marks(wire)).encode(), source.encode())


if __name__ == "__main__":
    unittest.main()
