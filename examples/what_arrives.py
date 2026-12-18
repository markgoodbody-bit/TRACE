"""Finite check for the r010 examples. Run with python3 examples/what_arrives.py.

One permitted use, one common decision time, no extra observations or signalling.
A row gives the sender's observation and the latest inclusive decision tick
for each permitted plan that meets the specific promise. All inputs are
authorised for every observation. Condition the table on the cost of checking.
A missing message must appear as a possible reading if loss is possible.
"""
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Rule:
    send: dict
    act: dict


def guarantee(rows, channel, tick):
    """Return a working rule, or None for this table. Small finite models only.

    rows[history] = (observation, {plan: last_tick})
    channel[input] = nonempty set of possible readings (strings)
    A shared reading requires a common permitted plan across ALL its origins.
    """
    if not rows or not channel:
        raise ValueError("Need histories and a channel")
    if any(not isinstance(out, (set, frozenset)) or not out for out in channel.values()):
        raise ValueError("List every input's possible readings, including any timeout")
    clocks = [tick] + [q for _, plans in rows.values() for q in plans.values()]
    if any(type(q) is not int or q < 0 for q in clocks):
        raise ValueError("Use nonnegative integer ticks on a single clock")

    cells = {}
    for seen, plans in rows.values():
        live = {p for p, last in plans.items() if tick <= last}
        cells.setdefault(seen, live.copy()).intersection_update(live)
    if not all(cells.values()):
        return None

    # Preserve the previous witness when labels have an ordering.
    # Unordered labels use first appearance. Neither is a preference ranking.
    order = dict.fromkeys(p for _, plans in rows.values() for p in plans)

    def witness(options):
        try:
            return min(options)
        except TypeError:
            return next(p for p in order if p in options)

    for words in product(channel, repeat=len(cells)):
        send = dict(zip(cells, words))
        common = {}
        for seen, live in cells.items():
            for reading in channel[send[seen]]:
                common.setdefault(reading, live.copy()).intersection_update(live)
        if all(common.values()):
            return Rule(send, {r: witness(options)
                               for r, options in common.items()})
    return None


# The recipient gets just one of the letters printed on the chosen card.
CARDS = {pair: set(pair) for pair in ("BC", "AC", "AB")}


def rehearsal(*, players_choose=False):
    """Integer minutes. Two minutes to finish strictly before six."""
    rows = {}
    for closed in "ABC":
        opened = "ABC".replace(closed, "")
        plans = {opened: 3} if players_choose else {**dict.fromkeys(opened, 3), "D": 1}
        rows[closed] = (closed, plans)
    return rows


def shadow(*, longest=True, jo_fetches=False):
    """Ro has the welcome. Observe whether Uma has already agreed to stay.

    Plans name when Jo starts taking maps. At that instant Jo leaves the
    scene. Kit takes badges one minute later. The organiser can act at the
    tick of receipt, before moves. Compare to the longest scene feasible
    without the cost of asking, or to the two minutes already protected.
    A personal check by Jo takes the minute from 11:06 to 11:07.
    """
    rows = {}
    for leave in (9, 10):
        ends = [e for e in (7, 8) if e + 2 <= leave]
        target = max(ends) if longest else 7
        first_break = 6 if jo_fetches else 8
        plans = {f"Jo at 11:{e:02d}": e for e in ends if min(e, first_break) >= target}
        rows[leave] = (leave, plans)
    return rows


def bookings(*, carry, drift=False):
    """Differences conditional on no first offer, then a verified pass.

    A usable offer with a yes always books. Background conditions match
    across policies. Optionally let an independent change turn yes to pass.
    Tuple order is (first chance, first booking, second chance, second booking).
    """
    def history(first, second, wants, effect, change):
        later = wants and not change and not (effect and not first)
        return first, first * wants, second, second * later

    restore, earlier = set(), set()
    for h in product((0, 1), range(1 + carry), range(1 + drift)):
        observed = history(0, 1, *h)
        if observed != (0, 0, 1, 0):
            continue
        barred, open_both = history(0, 0, *h), history(1, 1, *h)
        restore.add(tuple(a - b for a, b in zip(observed, barred)))
        earlier.add(tuple(a - b for a, b in zip(open_both, observed)))
    return restore, earlier


if __name__ == "__main__":
    print("Choose any open room:", guarantee(rehearsal(), CARDS, 3))
    print("Show both:", guarantee(rehearsal(players_choose=True), CARDS, 3))
    print("Carry-over allowed, paired differences:", bookings(carry=True))
    for minute in (7, 8):
        print(f"Best scene, 11:{minute:02d}:", guarantee(shadow(), {"0": {"0"}, "1": {"1"}}, minute))
