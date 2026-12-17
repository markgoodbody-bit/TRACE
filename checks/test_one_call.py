"""Check the two-desk criterion against every pair of local decision rules."""
from itertools import combinations, product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from one_call import Conflict, Plan, assign, callback


def direct(rows):
    """Independent oracle. Count actual attempts for every local rule pair."""
    a_views = list(dict.fromkeys(x for x, _, _ in rows.values()))
    b_views = list(dict.fromkeys(y for _, y, _ in rows.values()))
    for decisions in product((False, True), repeat=len(a_views) + len(b_views)):
        a = dict(zip(a_views, decisions))
        b = dict(zip(b_views, decisions[len(a_views):]))
        for x, y, who in rows.values():
            if a[x] == b[y] or ("A" if a[x] else "B") not in who:
                break
        else:
            return True
    return False


class OneCall(unittest.TestCase):
    def check_witness(self, rows):
        result = assign(rows)
        expected = direct(rows)
        self.assertEqual(isinstance(result, Plan), expected, rows)
        if expected:
            for a, b, who in rows.values():
                self.assertEqual(result.a[a] + result.b[b], 1)
                self.assertIn("A" if result.a[a] else "B", who)
        else:
            chain = result.chain
            self.assertTrue(chain)
            self.assertFalse(rows[chain[0]][2] & rows[chain[-1]][2])
            for u, v in zip(chain, chain[1:]):
                self.assertTrue(rows[u][0] == rows[v][0] or rows[u][1] == rows[v][1])
        return result

    def test_all_two_by_three_tables(self):
        # Each pair of views is absent or permits one of four caller sets.
        pairs = list(product(range(2), range(3)))
        count = 0
        for labels in product((None, set(), {"A"}, {"B"}, {"A", "B"}), repeat=6):
            rows = {i: (*pairs[i], label) for i, label in enumerate(labels)
                    if label is not None}
            if rows:
                self.check_witness(rows)
                count += 1
        self.assertEqual(count, 15624)

    def test_any_two_rows_can_be_served(self):
        rows = callback()
        for pair in combinations(rows, 2):
            self.assertIsInstance(self.check_witness({k: rows[k] for k in pair}), Plan)
        self.assertEqual(self.check_witness(rows).chain, ("A only", "both", "B only"))

    def test_transfer_must_reach_the_caller_in_time(self):
        for delay in (0, 29, 30):
            result = self.check_witness(callback(release_seconds=delay))
            self.assertEqual(result.a, {True: True, False: False})
            self.assertEqual(result.b, {(False, False): False, (True, False): False,
                                        (True, True): True})
        self.assertIsInstance(self.check_witness(callback(release_seconds=31)), Conflict)
        lost = self.check_witness(callback(release_seconds=30, loss_possible=True))
        self.assertEqual(lost.chain[-1], "B only, release lost")

    def test_missing_transfer_is_not_fresh_authority(self):
        # The conservative fallback protects the cap, yet can miss the promise.
        counts = {h: int(a) + int(b and release)
                  for h, (a, (b, release), _) in
                  callback(release_seconds=30, loss_possible=True).items()}
        self.assertEqual(counts, {"A only": 1, "both": 1, "B only": 1,
                                  "B only, release lost": 0})

    def test_merge_before_or_after_calling(self):
        # A single authorised operator, one job and at least one timely
        # request. The caller and the register may count different things.
        def run(requests, combine_first):
            recorded, calls = set(), []
            for desk, job in requests:
                if combine_first and job in recorded:
                    continue
                calls.append(desk)
                recorded.add(job)
            return calls, recorded

        for desks in ("A", "B", "AB", "BA"):
            requests = [(desk, "reading") for desk in desks]
            before, log_before = run(requests, True)
            after, log_after = run(requests, False)
            self.assertEqual(log_before, log_after)
            self.assertEqual(before, [desks[0]])
            self.assertEqual(after, list(desks))

    def test_duplicate_records_and_identical_views(self):
        self.assertIsInstance(self.check_witness({0: ("x", "x", {"A"}),
                                                  1: ("x", "x", {"B"})}), Conflict)
        self.assertIsInstance(self.check_witness({0: ("x", "y", {"A"}),
                                                  1: ("y", "x", {"B"})}), Plan)
        self.assertIsInstance(self.check_witness({0: ("x", "y", {"B"}),
                                                  1: ("x", "y", {"A", "B"})}), Plan)

    def test_longer_chain_and_no_eligible_caller(self):
        rows = {i: (i // 2, (i + 1) // 2, {"A", "B"}) for i in range(5)}
        rows[0][2].remove("B")
        rows[4][2].remove("A")
        self.assertEqual(self.check_witness(rows).chain, (0, 1, 2, 3, 4))
        self.assertEqual(self.check_witness({"neither": (0, 0, set())}).chain, ("neither",))

    def test_too_strong_for_three_desks(self):
        # Exactly one of three phones works. Each desk calls iff its own works.
        # Any two histories share the third desk's view, yet callers can differ.
        rows = [(True, False, False), (False, True, False), (False, False, True)]
        self.assertTrue(all(any(i == j for i, j in zip(x, y))
                            for x, y in combinations(rows, 2)))
        self.assertTrue(all(sum(row) == 1 for row in rows))
        self.assertFalse(any(all(column) for column in zip(*rows)))

    def test_missing_model_or_unrecognised_desk(self):
        for rows in ({}, {"here": (1, 2, {"C"})}):
            with self.assertRaises(ValueError):
                assign(rows)
        for delay in (-1, 0.1, True):
            with self.assertRaises(ValueError):
                callback(release_seconds=delay)


def wider_check():
    """Extra local sweep. Every present row permits at least one caller."""
    test = OneCall()
    pairs = list(product(range(3), repeat=2))
    feasible = conflicts = 0
    for labels in product((None, {"A"}, {"B"}, {"A", "B"}), repeat=9):
        rows = {i: (*pairs[i], label) for i, label in enumerate(labels) if label is not None}
        if not rows:
            continue
        if isinstance(test.check_witness(rows), Plan):
            feasible += 1
        else:
            conflicts += 1
    test.assertEqual((feasible, conflicts), (40113, 222030))
    print(f"{feasible} feasible, {conflicts} conflicts. All {feasible + conflicts} agree.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--wide"]:
        wider_check()
    else:
        unittest.main()
