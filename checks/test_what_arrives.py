"""Check the finite model against direct enumeration of complete rules."""
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from what_arrives import CARDS, bookings, guarantee, rehearsal, shadow


def requirements(seen, channel):
    """Brute force every encoder/decoder, *before* seeing the eligible plans.

    Each set records the (history, plan) pairs that a particular rule uses.
    No grouping by received value or intersection of admissible plans here.
    """
    groups = sorted(set(seen))
    readings = sorted(set.union(*channel.values()))
    required = set()
    for words in product(channel, repeat=len(groups)):
        send = dict(zip(groups, words))
        for actions in product("ABC", repeat=len(readings)):
            act = dict(zip(readings, actions))
            required.add(frozenset((h, act[r]) for h, s in enumerate(seen)
                                   for r in channel[send[s]]))
    return required


class ReceivedChoice(unittest.TestCase):
    def test_every_three_by_three_table(self):
        # Five sender partitions, all nine two-input binary relations with
        # no empty row, and the three cards, over 512 eligibility tables.
        possible = ({"0"}, {"1"}, {"0", "1"})
        channels = [dict(zip("ab", outs)) for outs in product(possible, repeat=2)]
        count = 0
        for seen, channel in product(("000", "001", "010", "011", "012"), channels + [CARDS]):
            policies = requirements(seen, channel)
            for mask in range(512):
                allowed = {pair for bit, pair in enumerate(product(range(3), "ABC"))
                           if mask & (1 << bit)}
                rows = {h: (s, {p: int((h, p) in allowed) for p in "ABC"})
                        for h, s in enumerate(seen)}
                result = guarantee(rows, channel, 1)
                self.assertEqual(result is not None, any(p <= allowed for p in policies),
                                 (seen, channel, mask))
                if result:
                    for h, s in enumerate(seen):
                        for y in channel[result.send[s]]:
                            self.assertIn((h, result.act[y]), allowed)
                count += 1
        self.assertEqual(count, 25600)

    def test_no_reliable_binary_signal_but_a_room(self):
        self.assertTrue(all(a & b for a, b in product(CARDS.values(), repeat=2)))
        result = guarantee(rehearsal(), CARDS, 3)
        for closed, card in result.send.items():
            self.assertNotIn(closed, card)
            for y in CARDS[card]:
                self.assertEqual(y, result.act[y])
        self.assertIsNone(guarantee(rehearsal(players_choose=True), CARDS, 3))

    def test_erasure_may_need_all_three_histories(self):
        channel = {k: v | {"blank"} for k, v in CARDS.items()}
        pairs = [set("ABC") - {closed} for closed in "ABC"]
        self.assertTrue(all(a & b for a, b in product(pairs, repeat=2)))
        self.assertIsNone(guarantee(rehearsal(), channel, 3))
        self.assertEqual(guarantee(rehearsal(), channel, 1).act["blank"], "D")

    def test_closed_room_substitution_and_deadline(self):
        # A forged third letter on every card destroys the guarantee.
        self.assertIsNone(guarantee(rehearsal(), {k: set("ABC") for k in CARDS}, 3))
        self.assertIsNone(guarantee(rehearsal(), CARDS, 4))
        rows = {h: ("?", plans) for h, (_, plans) in rehearsal().items()}
        self.assertIsNone(guarantee(rows, CARDS, 3))

    def test_extension_at_the_first_transfer(self):
        signal = {"0": {"0"}, "1": {"1"}}
        code = guarantee(shadow(), signal, 7)
        self.assertEqual([code.act[code.send[t]] for t in (9, 10)],
                         ["Jo at 11:07", "Jo at 11:08"])
        self.assertIsNone(guarantee(shadow(), signal, 8))
        lost = {k: v | {"?"} for k, v in signal.items()}
        self.assertIsNone(guarantee(shadow(), lost, 7))
        keep_two = guarantee(shadow(longest=False), {"fixed": {"-"}}, 5)
        self.assertEqual(keep_two.act["-"], "Jo at 11:07")

    def test_an_on_time_check_can_itself_break_the_scene(self):
        channel = {"0": {"0"}, "1": {"1"}}
        self.assertIsNotNone(guarantee(shadow(longest=False), channel, 7))
        self.assertIsNone(guarantee(shadow(longest=False, jo_fetches=True), channel, 7))
        self.assertIsNone(guarantee(shadow(jo_fetches=True), channel, 7))

    def test_no_empty_or_silent_success(self):
        for rows, channel in (({}, CARDS), (rehearsal(), {}), (rehearsal(), {"x": set()})):
            with self.assertRaises(ValueError):
                guarantee(rows, channel, 3)
        for bad_tick in (True, -1, 0.5):
            with self.assertRaises(ValueError):
                guarantee(rehearsal(), CARDS, bad_tick)
        self.assertIsNone(guarantee({"none": ("a", {})}, CARDS, 1))

    def test_restore_and_original_withholding_are_different_comparisons(self):
        for carry, drift in product((False, True), repeat=2):
            restore, earlier = bookings(carry=carry, drift=drift)
            self.assertEqual(restore, {(0, 0, 1, 0)})
            expected = {(1, 0, 0, 0)}
            if carry:
                expected.add((1, 1, 0, 1))
            if drift:
                expected.add((1, 1, 0, 0))
            self.assertEqual(earlier, expected)
            self.assertEqual({a + b for _, a, _, b in earlier},
                             {0} | ({2} if carry else set()) | ({1} if drift else set()))


if __name__ == "__main__":
    unittest.main()
