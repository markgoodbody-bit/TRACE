"""Replay the finite dispatch, duty-rota and private-register examples in TRACE 0.6.8 r004."""

from itertools import product
from typing import NamedTuple


class Dispatch(NamedTuple):
    fallback: str
    uncovered: int
    sent: bool


def dispatch_histories():
    # All times are offsets from 10:30. The primary is held in every history.
    # On the fallback, a new hold at zero is late and a release at zero is effective.
    histories = [Dispatch("absent", 0, False)]
    schedules = [
        ("free", None, None),
        ("held", -2, None),
        ("late", 0, None),
        ("released early", -2, -1),
        ("released at dispatch", -2, 0),
        ("released afterwards", -2, 1),
    ]
    for name, hold_at, release_at in schedules:
        covered = (
            hold_at is not None and hold_at < 0
            and (release_at is None or release_at > 0)
        )
        histories.append(Dispatch(name, int(not covered), False))
        if not covered:
            histories.append(Dispatch(name, 1, True))
    return histories


def bounds(counts):
    values = list(counts)
    if not values:
        return None  # Incompatible premises have no interval.
    return min(values), max(values)


def main():
    histories = dispatch_histories()
    covered_cases = {"absent", "held", "released afterwards"}
    missed_cases = {"late", "released early", "released at dispatch"}
    checks = [
        ("primary record", histories, (0, 1)),
        ("nothing sent", [h for h in histories if not h.sent], (0, 1)),
        ("fallback free", [h for h in histories if h.fallback == "free"], (1, 1)),
        ("complete coverage", [h for h in histories if h.fallback in covered_cases], (0, 0)),
        ("late or released by dispatch", [h for h in histories if h.fallback in missed_cases], (1, 1)),
        ("held fallback also dispatched", [h for h in histories if h.fallback == "held" and h.sent], None),
    ]
    for label, compatible, expected in checks:
        interval = bounds(h.uncovered for h in compatible)
        assert interval == expected, (label, interval)
        print(f"{label}: {interval}")

    stewards = ("A", "B")
    success = [[int(recipient == duty) for recipient in stewards] for duty in stewards]
    best_with_rota = min(max(row) for row in success)
    best_fixed_request = max(min(column) for column in zip(*success))
    assert (best_with_rota, best_fixed_request) == (1, 0)
    print(f"request with timely rota: {best_with_rota}")
    print(f"best guaranteed fixed request: {best_fixed_request}")

    # Each worker filed at most one report. Every subset gives the same empty public record.
    counts = {sum(filed) for filed in product((0, 1), repeat=5)}
    assert counts == set(range(6))
    print(f"possible private report counts: {sorted(counts)}")


if __name__ == "__main__":
    main()
