"""Two desks, one promised attempt. Run: python3 examples/one_call.py.

A row maps a history to (A's timely view, B's timely view, eligible callers).
Views are hashable. Each desk has a final binary choice, call or stand down.
Standing down is always possible. There are no other joint constraints.
"""
from collections import defaultdict, deque
from dataclasses import dataclass


@dataclass(frozen=True)
class Plan:
    a: dict
    b: dict


@dataclass(frozen=True)
class Conflict:
    chain: tuple


def assign(rows):
    """Return two local decision tables or a chain obstructing every pair.

    Connect histories sharing either desk's view. A desk cannot change its
    act inside one view. Exactly one call forces the other act as well.
    Each view bucket need only be traversed once.
    """
    if not rows:
        raise ValueError("Specify at least one history")
    buckets = defaultdict(list)
    allowed = {}
    for h, (a, b, who) in rows.items():
        if not isinstance(who, (set, frozenset)) or not who <= {"A", "B"}:
            raise ValueError("Eligible callers must be a subset of A and B")
        allowed[h] = who
        buckets["A", a].append(h)
        buckets["B", b].append(h)
    for h, who in allowed.items():
        if not who:
            return Conflict((h,))

    # Start each constrained component from a forced desk. Unconstrained
    # components admit either desk; A is just one witness.
    forced = [h for h in rows if len(allowed[h]) == 1]
    parent = {}
    plan = Plan({}, {})
    for root in forced + list(rows):
        if root in parent:
            continue
        desk = "A" if "A" in allowed[root] else "B"
        queue = deque([root])
        parent[root] = root
        while queue:
            h = queue.popleft()
            if desk not in allowed[h]:
                path = [h]
                while path[-1] != root:
                    path.append(parent[path[-1]])
                return Conflict(tuple(reversed(path)))
            a, b, _ = rows[h]
            plan.a[a] = desk == "A"
            plan.b[b] = desk == "B"
            for key in (("A", a), ("B", b)):
                for other in buckets.pop(key, ()):
                    if other not in parent:
                        parent[other] = h
                        queue.append(other)
    return plan


def callback(*, release_seconds=None, loss_possible=False):
    """Seconds from 14:59:00. Receipt at 30 precedes the setup decision.

    Only A can pass the turn to B, and does so exactly when A's phone is
    down. The message link is separate. No status can change before 15:00.
    """
    if release_seconds is not None and (type(release_seconds) is not int or release_seconds < 0):
        raise ValueError("Use a nonnegative whole number of seconds")
    timely = release_seconds is not None and release_seconds <= 30
    rows = {
        "A only": (True, (False, False), {"A"}),
        "both": (True, (True, False), {"A", "B"}),
        "B only": (False, (True, timely), {"B"}),
    }
    if timely and loss_possible:
        rows["B only, release lost"] = (False, (True, False), {"B"})
    return rows


if __name__ == "__main__":
    for label, worlds in (("No message", callback()),
                          ("On time", callback(release_seconds=30)),
                          ("Late", callback(release_seconds=31)),
                          ("Uncertain", callback(release_seconds=30, loss_possible=True))):
        print(label, assign(worlds))
