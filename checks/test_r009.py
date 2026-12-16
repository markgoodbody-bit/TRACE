"""Read the isolated core and check the exact boundary of changes since r008."""
import unittest

from review_spine_067 import CASES, review_cases
from review_spine_deadlines import check_draft
from verify_r009 import FULL, CORE, EDITION, PREVIOUS, check


class ReaderCopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full, cls.core, cls.previous = (p.read_bytes().decode() for p in (FULL, CORE, PREVIOUS))

    def test_body_and_prior_cases(self):
        self.assertEqual(check(self.full, self.core, self.previous), (190, 284))
        check_draft(FULL)
        findings, _ = review_cases(self.full, (EDITION / "TRACE-0.6.8.md").read_text(encoding="utf8"), CASES)
        self.assertEqual(findings, [])

    def test_old_sentence_survives_once(self):
        for phrase in ("If that time instead belongs to another duty,",
                       "What is a second worth?", "What can the observer establish about its own part?",
                       "Include the cost as well as the remaining budget.",
                       "match the source before carrying a number forward"):
            self.assertEqual(self.previous.count(phrase), 2)
            self.assertEqual(self.full.count(phrase), 1)
            with self.assertRaisesRegex(ValueError, "Unaccounted change"):
                check(self.full.replace(phrase, ""), self.core, self.previous)

    def test_do_not_change_the_existing_offer(self):
        with self.assertRaisesRegex(ValueError, "Unaccounted change"):
            check(self.full.replace("You can decline both.", ""), self.core, self.previous)

    def test_isolated_edition_must_match(self):
        with self.assertRaisesRegex(ValueError, "Standalone core"):
            check(self.full, self.core.replace("18:00:01", "18:00:00"), self.previous)

    def test_shared_deletion_still_caught(self):
        for term in ("What still stands?", "another person’s position", "both must be offered"):
            with self.assertRaisesRegex(ValueError, "link-free"):
                check(self.full.replace(term, ""), self.core.replace(term, ""), self.previous)

    def test_first_message_cannot_hide_lost_choice(self):
        with self.assertRaisesRegex(ValueError, "room example"):
            check(self.full.replace("three different offers", "one offer"), self.core, self.previous)

    def test_mirror_receipt_alone_is_insufficient(self):
        with self.assertRaisesRegex(ValueError, "room example"):
            check(self.full.replace("displayed credit separately", "message sent"), self.core, self.previous)
