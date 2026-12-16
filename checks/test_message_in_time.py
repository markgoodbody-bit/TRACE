"""Compare the cover calculation with direct sender/receiver enumeration."""
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from message_in_time import minimum, rooms


def direct(rows, start, deadline):
    # A separate oracle for three histories. Enumerate every allocation of
    # words to observations and of plans to words, including unused words.
    observed = sorted({obs for obs, _ in rows.values()})
    for bits in (0, 1, 2):
        words = range(2**bits)
        for assignments in product(words, repeat=len(observed)):
            send = dict(zip(observed, assignments))
            used = sorted(set(assignments))
            for outputs in product("ABC", repeat=len(used)):
                decode = dict(zip(used, outputs))
                if all(start + bits + plans.get(decode[send[o]], deadline) < deadline
                       for o, plans in rows.values()):
                    return bits
    return None


class MessageInTime(unittest.TestCase):
    def test_early_standing_plan(self):
        result = minimum(rooms(), 1, 6)
        self.assertEqual((result.bits, result.decode), (0, {"": "D"}))

    def test_room_code_and_actual_delivery(self):
        result = minimum(rooms(), 2, 6)
        self.assertEqual(result.bits, 1)
        self.assertEqual(result.decode, {"0": "A", "1": "B"})
        self.assertEqual(result.send, {"A": "1", "B": "0", "C": "0"})
        for closed, (obs, options) in rooms().items():
            chosen = result.decode[result.send[obs]]
            self.assertNotEqual(closed, chosen)
            self.assertEqual(result.arrival + options[chosen], 5)

    def test_equality_and_repair(self):
        self.assertIsNone(minimum(rooms(), 3, 6))
        self.assertEqual(minimum(rooms(), 3, 6, inclusive=True).bits, 1)
        self.assertEqual(minimum(rooms(), 3, 6, per_bit=0).bits, 1)

    def test_same_observation_requires_one_plan(self):
        same = {h: ("unknown", plans) for h, (_, plans) in rooms().items()}
        self.assertIsNone(minimum(same, 2, 6))
        self.assertEqual(minimum(same, 1, 6).bits, 0)

    def test_sender_only_needs_to_check_a(self):
        coarse = {h: ("A closed" if h == "A" else "A open", plans)
                  for h, (_, plans) in rooms().items()}
        self.assertEqual(minimum(coarse, 2, 6).bits, 1)

    def test_changed_duty_preserve_each_menu(self):
        menus = {h: (h, {"".join(p for p in "ABC" if p != h): 2}) for h in "ABC"}
        self.assertEqual(minimum(menus, 1, 6).bits, 2)
        self.assertIsNone(minimum(menus, 2, 6))

    def test_one_case_without_permission_blocks_guarantee(self):
        data = rooms()
        data["A"] = ("A", {})
        self.assertIsNone(minimum(data, 1, 6))

    def test_missing_premise_is_an_error(self):
        with self.assertRaises(ValueError):
            minimum({}, 1, 6)
        with self.assertRaises(ValueError):
            minimum(rooms(), 1, 6, per_bit=-1)

    def test_compare_all_three_by_three_eligibility_tables(self):
        for flags in product((0, 1), repeat=9):
            for obs in ("abc", "aab", "aaa"):
                rows = {i: (obs[i], {p: 1 for j, p in enumerate("ABC") if flags[3*i+j]})
                        for i in range(3)}
                for limit in (3, 4):
                    result = minimum(rows, 0, limit)
                    self.assertEqual(result.bits if result else None, direct(rows, 0, limit),
                                     (flags, obs, limit))
                    if result:
                        for seen, choices in rows.values():
                            word = result.send[seen]
                            self.assertEqual(len(word), result.bits)
                            self.assertLess(result.arrival + choices[result.decode[word]], limit)
