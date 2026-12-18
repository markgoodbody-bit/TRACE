"""Minimum fixed-width message for a finite, time-limited choice.

Run with python3 examples/message_in_time.py. Units are integer clock ticks.
Each row is one possible history. Its observation is all the sender knows.
The duration map lists only plans permitted and sufficient in that history.
Each duration includes delivery and any other time needed for the effect.
An absent plan cannot deliver. Durations and observations stay fixed.
"""

from dataclasses import dataclass
from itertools import combinations


@dataclass(frozen=True)
class Code:
    bits: int
    arrival: int
    decode: dict
    send: dict


def cover(cells, width):
    """Find the fewest plan labels covering all nonempty sender cells."""
    plans = sorted(set().union(*cells.values()))
    for n in range(1, min(len(plans), len(cells), 2**width) + 1):
        for chosen in combinations(plans, n):
            if all(options.intersection(chosen) for options in cells.values()):
                return chosen
    return None


def minimum(rows, start, deadline, per_bit=1, *, inclusive=False):
    """Return a witnessed code or None for a fully specified finite model.

    rows maps history -> (observation, {plan: duration}). Names are strings.
    None makes no claim about routes omitted from the model. The search over
    covers is exponential and intended for small examples.
    """
    if not rows:
        raise ValueError("Specify at least one possible history")
    for tick in (start, deadline, per_bit, *(d for _, m in rows.values() for d in m.values())):
        if type(tick) is not int or tick < 0:
            raise ValueError("Use nonnegative integer ticks on one clock")
    count = len({seen for seen, _ in rows.values()})
    # One word per sender cell always suffices if any solution survives.
    for width in range((count - 1).bit_length() + 1):
        q = start + per_bit * width
        cells = {}
        for seen, options in rows.values():
            live = {p for p, d in options.items()
                    if q + d < deadline or (inclusive and q + d == deadline)}
            if seen in cells:
                cells[seen].intersection_update(live)
            else:
                cells[seen] = live
        if not all(cells.values()):
            return None  # More delay cannot bring a lost plan back.
        plans = cover(cells, width)
        if plans:
            decode = {format(i, f"0{width}b") if width else "": p
                      for i, p in enumerate(plans)}
            send = {seen: next(word for word, p in decode.items() if p in live)
                    for seen, live in cells.items()}
            return Code(width, q, decode, send)
    return None


def rooms():
    """Keys identify the closed room. The caretaker sees it exactly."""
    return {closed: (closed, {**{p: 2 for p in "ABC" if p != closed}, "D": 4})
            for closed in "ABC"}


if __name__ == "__main__":
    for minute in (1, 2, 3):
        code = minimum(rooms(), minute, 6)
        print(f"Start {minute} ->", code if code else "no guaranteed plan")
    print("Start 3, minute 6 included ->", minimum(rooms(), 3, 6, inclusive=True))
