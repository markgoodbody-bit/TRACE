"""Counterexamples, earlier menu engine and independent probability checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import unittest

from replay import clerk, comparison, from_history, histories, hits

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'research/trace-0.6-foundations/build-reconstruction'))
from choice_history import possible_choices


def optimal(q, d, n):
    """Enumerate observation strings and both current answers with exact mass."""
    states = {(): [F(1, 2), F(1, 2)]}
    for _ in range(n):
        nxt = defaultdict(lambda: [0, 0])
        for history, masses in states.items():
            for answer, mass in enumerate(masses):
                for seen, p in [(None, 1-q), (answer, q)]:
                    row = nxt[history + (seen,)]
                    row[answer] += mass * p * (1-d)
                    row[1-answer] += mass * p * d
        states = nxt
    return sum(max(masses) for masses in states.values())


class Observation(unittest.TestCase):
    def test_all_partial_records(self):
        allowed = {(0,0,0): (1,0,0), (1,0,0): (0,1,0),
                   (1,1,0): (0,0,1), (1,1,1): (0,0,0)}
        for obs in product((None, 0, 1), repeat=3):
            args = dict(zip(("enabled", "usable", "booked"), obs))
            expect = {r for r in allowed if all(x is None or x == y for x,y in zip(obs,r))}
            self.assertEqual(set(histories(**args)), expect)
            if expect:
                self.assertEqual(hits(**args), {allowed[r] for r in expect})
            else:
                with self.assertRaises(ValueError):
                    hits(**args)

    def test_booking_by_another_route_breaks_the_single_route_premise(self):
        with self.assertRaises(ValueError):
            hits(enabled=0, booked=1)
        self.assertEqual(hits(enabled=1, usable=1, booked=1), {(0,0,0)})
        with self.assertRaises(ValueError):
            hits(booked="unknown")

    def test_coverage_and_score_can_move_in_opposite_directions_or_tie(self):
        self.assertEqual(list(comparison()), [((0,0,0), 2, 2), ((1,0,0), 2, 2),
                                              ((1,1,0), 3, 2), ((1,1,1), 3, 1)])

    def test_only_previous_bookers(self):
        for wants in product((0, 1), repeat=8):
            previous = 0
            for wants_it in wants:
                enabled = previous
                previous = enabled * wants_it
                self.assertEqual(previous, 0)
        # Allowing the next offer can break the loop, without forcing uptake.
        self.assertEqual({b for _, _, b in histories(enabled=1, usable=1)}, {0, 1})

    def test_earlier_menu_engine(self):
        menu = ["paper", "bench"]
        paper_only = {"usable": ["paper"], "chosen": "paper"}
        both = {"usable": menu, "chosen": "paper"}
        def possible(rows):
            return set(possible_choices(rows, menu)["possible_next_choices"])
        self.assertEqual(possible([paper_only]*100), set(menu))
        self.assertEqual(possible([paper_only]*100 + [both]), {"paper"})
        # The inference above assumes a single fixed ranking. It conveys no consent.


class NextDecision(unittest.TestCase):
    def test_return_cutoff_is_strict(self):
        self.assertEqual(clerk("send terms", receipt=53, can_book=True), "send private offer")
        self.assertEqual(clerk("send terms", receipt=54), "seek extension or later offer")
        self.assertEqual(clerk("send terms"), "check delivery window")

    def test_different_current_instructions(self):
        for minute in [None, 53, 54]:
            self.assertEqual(clerk("stop invitations", receipt=minute, can_book=True), "stop invitations")
            self.assertEqual(clerk("book if free", receipt=minute, can_book=True), "book and verify")
            self.assertEqual(clerk(None, receipt=minute, can_book=True), "no new authority from a correction")
        self.assertEqual(clerk("book if free"), "check terms and remaining time")


class Memory(unittest.TestCase):
    def test_enumerate_without_the_recurrence(self):
        for q,d,n in product([F(0), F(1,50), F(1,2), F(1)],
                             [F(0), F(1,20), F(1,3), F(1,2)], range(6)):
            with self.subTest(q=q, d=d, n=n):
                self.assertAlmostEqual(from_history(float(q), float(d), n), float(optimal(q,d,n)))

    def test_long_histories_and_endpoints(self):
        self.assertAlmostEqual(from_history(.02, .05, 10**6), 34/59)
        self.assertEqual(from_history(0, 0, 10**6), .5)
        self.assertEqual(from_history(1, .05, 10**6), .95)
        self.assertAlmostEqual(from_history(.02, 0, 10**6), 1)
        self.assertEqual(from_history(.02, .5, 10**6), .5)
        self.assertEqual(from_history(1, 0, 0), .5)
        for args in ((1, -1, 3), (1, .9, 4), (1.1, .1, 2), (1, .1, 1.5)):
            with self.assertRaises(ValueError):
                from_history(*args)


class ReviewChecks(unittest.TestCase):
    def test_boolean_required_only_for_booking(self):
        for flag in ('False', 'unknown', 1, [], None):
            with self.assertRaises(ValueError):
                clerk("book if free", can_book=flag)
            self.assertEqual(clerk("stop invitations", can_book=flag), "stop invitations")

    def test_receipts_around_and_after_the_deadline(self):
        for minute in range(121):
            expected = "send private offer" if minute <= 53 else "seek extension or later offer"
            self.assertEqual(clerk("send terms", receipt=minute), expected)

    def test_extreme_horizons(self):
        self.assertAlmostEqual(from_history(1e-309,0,10**309), .8160602794142788, places=14)
        self.assertEqual(from_history(1-F(1,10**20),0,1),1.)
        self.assertAlmostEqual(from_history(F(1,10**500),0,10**500), .8160602794142788)
        self.assertEqual(from_history(.5,0,10**500), 1.)
        self.assertEqual(from_history(.5,F(1,2)-F(1,10**80),10**300), .5)

    def test_distinct_prediction_targets(self):
        import os, subprocess
        out = subprocess.check_output([sys.executable, "-B", str(Path(__file__).with_name("replay.py"))],
                                      encoding="utf8", env={**os.environ, "PYTHONIOENCODING":"utf8"})
        self.assertEqual(out.splitlines()[-2:], [
            "Always predict no booking: 99.00%", "Predict the present answer: 57.63%"])


if __name__ == "__main__":
    unittest.main()
