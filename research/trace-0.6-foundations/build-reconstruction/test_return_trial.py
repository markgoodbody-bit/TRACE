import unittest
from fractions import Fraction
from itertools import product

from return_trial import prospects


class ReturnTrialTests(unittest.TestCase):
    def test_against_branch_enumeration(self):
        grid = [Fraction(n, 8) for n in range(9)]
        for texture, clear_texture, clear_rules in product(grid, repeat=3):
            branches = [
                ("texture", True, texture * clear_texture),
                ("texture", False, texture * (1 - clear_texture)),
                ("rules", True, (1 - texture) * clear_rules),
                ("rules", False, (1 - texture) * (1 - clear_rules)),
            ]
            def succeeds(edit):
                return sum(mass for cause, clear, mass in branches if edit(cause, clear) == cause)
            answer = prospects(texture, clear_texture, clear_rules)
            self.assertEqual(answer.change_now, succeeds(lambda cause, clear: "texture"))
            self.assertEqual(answer.check_with_fallback, succeeds(lambda cause, clear: cause if clear else "texture"))
            self.assertEqual(answer.check_without_fallback, succeeds(lambda cause, clear: cause if clear else None))

    def test_expired_slot_can_reverse_advice(self):
        answer = prospects(Fraction(1, 2), Fraction(1, 4), Fraction(1, 4))
        self.assertEqual((answer.change_now, answer.check_with_fallback, answer.check_without_fallback),
                         (Fraction(1, 2), Fraction(5, 8), Fraction(1, 4)))

    def test_no_drop_in_distinction_between_causes(self):
        answer = prospects(Fraction(1, 2), 1, 0)
        self.assertEqual(answer.check_with_fallback, Fraction(1, 2))

    def test_reject_out_of_range_and_inexact_inputs(self):
        for value in [-1, 2, 0.5, True]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                prospects(Fraction(1, 2), value, 0)
