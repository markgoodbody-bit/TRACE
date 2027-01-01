"""Exactly one attempt for Noor. Synthetic desks only. Run with Python 3.11+.

A and B each check their own phone. The lamp at B shows something about A.
The phone states stay fixed. A knows its own result. B knows its own result
and the lamp reading. No phase label is available unless explicitly added.
Both have permission to check and share the specified information. Setup
can still finish unless the shared line is held. No automatic retries.
"""
from itertools import product

BEFORE, DURING = "before", "during"
ORDERS = (BEFORE, DURING)
STATES = ((True, False), (True, True), (False, True))


def lamp(kind, phase, a):
    """Return a local observation, never the underlying history label."""
    if phase not in ORDERS:
        raise ValueError(phase)
    return {
        "absent": "unknown",
        "busy": ("tone" if a else "dead") if phase == BEFORE else "busy",
        "stable": "tone" if a else "dead",
        "in use": "on" if phase == DURING and a else "off",
        # Extra control. The same light means ready before, fault during.
        "reversed": "on" if a == (phase == BEFORE) else "off",
    }[kind]


def histories(kind, orders=ORDERS, *, b_knows_phase=False, holds_line=False):
    """The phase is part of the history. It need not be part of a view."""
    if type(b_knows_phase) is not bool or type(holds_line) is not bool:
        raise ValueError("Decode both controls as checked booleans")
    rows = {}
    for phase in orders:
        for a, b in STATES:
            reading = lamp(kind, phase, a)
            view_b = (b, reading, phase) if b_knows_phase else (b, reading)
            allowed = ({"A"} if a else set()) | ({"B"} if b and not holds_line else set())
            rows[phase, a, b] = (a, view_b, allowed)
    if not rows:
        raise ValueError("At least one order required")
    return rows


def rules(views):
    labels = tuple(dict.fromkeys(views))
    return [dict(zip(labels, flags)) for flags in product((False, True), repeat=len(labels))]


def check_domain(rows):
    if not rows:
        raise ValueError("At least one history required")
    for _, _, actors in rows.values():
        if not isinstance(actors, (set, frozenset)) or not actors <= {"A", "B"}:
            raise ValueError("Expected a set of eligible actors drawn from A and B")


def enumerate_rules(rows):
    """Directly try each pair of call/stand-down rules on every history."""
    check_domain(rows)
    a_rules = rules(x for x, _, _ in rows.values())
    b_rules = rules(y for _, y, _ in rows.values())
    winners = []
    for f, g in product(a_rules, b_rules):
        for x, y, eligible in rows.values():
            if f[x] == g[y] or ("A" if f[x] else "B") not in eligible:
                break
        else:
            winners.append((f, g))
    return len(a_rules) * len(b_rules), winners


def components_pass(rows):
    """Close each set of histories linked by either person's evidence."""
    check_domain(rows)
    remaining = set(rows)
    while remaining:
        component = {remaining.pop()}
        while True:
            a_views = {rows[i][0] for i in component}
            b_views = {rows[i][1] for i in component}
            neighbours = {i for i in remaining
                          if rows[i][0] in a_views or rows[i][1] in b_views}
            if not neighbours:
                break
            remaining -= neighbours
            component |= neighbours
        if not set.intersection(*(set(rows[i][2]) for i in component)):
            return False
    return True


def check():
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    for test in (enumerate_rules, components_pass):
        try:
            test({})
        except ValueError:
            continue
        raise AssertionError("empty histories accepted")
    for test in (enumerate_rules, components_pass):
        try:
            test({0: (0, 0, {"C"})})
        except ValueError:
            continue
        raise AssertionError("third actor accepted")
    for name in ("b_knows_phase", "holds_line"):
        for bad in ("False", 0, None):
            try:
                histories("reversed", **{name: bad})
            except ValueError:
                continue
            raise AssertionError("unchecked control accepted")
    expected = {
        "absent": (False, False, False),
        "busy": (True, False, False),
        "stable": (True, True, True),
        "in use": (False, True, False),
        "reversed": (True, True, False),
    }
    print("Winning pairs / all pairs. Columns: before, during, either order hidden")
    for kind, answers in expected.items():
        counts = []
        for orders, expected_result in zip(((BEFORE,), (DURING,), ORDERS), answers):
            rows = histories(kind, orders)
            n, wins = enumerate_rules(rows)
            assert bool(wins) == components_pass(rows) == expected_result
            if wins:
                assert len(wins) == 1
                f, g = wins[0]
                assert all(f[x] == x and g[y] == (y[0] and not x)
                           for x, y, _ in rows.values())
            counts.append(f"{len(wins)}/{n}")
        print(kind, *counts)
    # The rule that serves both single-phone states calls twice with both up.
    only = histories("busy", (DURING,))
    _, winners = enumerate_rules({h: r for h, r in only.items() if h[1] != h[2]})
    assert len(winners) == 1
    f, g = winners[0]
    x, y, _ = only[DURING, True, True]
    assert f[x] and g[y]
    # A reliable and permitted phase cue restores the meaning of the light.
    visible = histories("reversed", b_knows_phase=True)
    assert components_pass(visible) and len(enumerate_rules(visible)[1]) == 1
    # A later status report says "lifted" in both orders. It cannot tell
    # us whether A had lifted when B read the lamp. Keep the original rows.
    later = {h: (x, (*y, 'lifted now'), eligible)
             for h, (x, y, eligible) in histories('reversed').items()}
    assert not components_pass(later) and not enumerate_rules(later)[1]
    # Good knowledge does not reopen a line held through setup.
    blocked = histories("stable", holds_line=True)
    assert not components_pass(blocked) and not enumerate_rules(blocked)[1]
    print("PASS two attempts forced if both single-phone cases served under busy")
    print("PASS phase restores the reversed reading. A blocked line still defeats stable evidence.")


if __name__ == "__main__":
    check()
