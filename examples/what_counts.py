"""Finite examples for TRACE r012. Run python3 -B examples/what_counts.py.

Each history supplies a pair of timely views and a relation of allowed joint
commands. A pair belongs only if every relevant continuation fulfils the terms.
For a small fixed set of commands, find one choice per actor and local view.
No assumptions of independent messages or additive costs are needed.
"""
from itertools import product


def label(x):
    """Use stable hashable labels with equality matching the intended views."""
    if isinstance(x, (tuple, frozenset)):
        for item in x:
            label(item)
    if x != x:
        raise ValueError("Supply an explicit stable label for missing data.")
    hash(x)


def choose(rows):
    """Return a pair of local tables, or None. Empty input is not evidence."""
    if not rows:
        raise ValueError("Name at least one situation.")
    # Equal paired observations must work in every indistinguishable row.
    cells = {}
    for a, b, allowed in rows:
        pair = (a, b)
        label(pair)
        options = tuple(dict.fromkeys(allowed))
        for x, y in options:
            label((x, y))
        cells[pair] = tuple(x for x in cells.get(pair, options) if x in options)
    if not cells:
        raise ValueError("Name at least one situation.")
    order = sorted(cells.items(), key=lambda t: len(t[1]))

    def extend(i, left, right):
        if i == len(order):
            return left, right
        (a, b), options = order[i]
        for x, y in options:
            if left.get(a, x) == x and right.get(b, y) == y:
                result = extend(i + 1, {**left, a: x}, {**right, b: y})
                if result is not None:
                    return result
        return None

    return extend(0, {}, {})


def phones(statuses=("A", "AB", "B"), *, blind=False, inert=False,
           verified=None, setup=30, retry=False, loss=False):
    """Start at 15:00. A may cede the turn only when its phone is down.

    verified counts seconds from 14:59:00 through completion of all checks.
    The ordinary mode forbids a command on a dead phone. Inert mode permits
    such a command with no effect whatsoever. B's retry is unconditional on
    no answer. The caller cannot rely on the recipient answering.
    """
    if type(setup) is not int or not 0 <= setup <= 60:
        raise ValueError("Use whole seconds of setup within the minute.")
    if verified is not None and (type(verified) is not int or verified < 0):
        raise ValueError("Use elapsed whole seconds or None.")
    if blind and verified is not None:
        raise ValueError("A cannot issue a status transfer in the blind case.")
    timely = verified is not None and verified + setup <= 60
    rows = []
    for state in statuses:
        if state not in ("A", "AB", "B"):
            raise ValueError("At least one phone must work.")
        a, b = "A" in state, "B" in state
        transfer = not a and timely
        actions = []
        for x, y in product((0, 1), repeat=2):
            if not inert and ((x and not a) or (y and not b)):
                continue
            counts = {a*x + b*y*(1 + int(retry and unanswered))
                      for unanswered in (False, True)}
            if counts == {1}:
                actions.append((x, y))
        for received in ([True, False] if transfer and loss else [transfer]):
            rows.append((a and not blind, (b and not blind, received), actions))
    return rows


def prints(signal, *, sealed=False):
    """Final settings or X to withdraw. '-' stands down. No retries.

    In sealed mode the press already holds and binds both correct settings
    for this job when it releases. It still requires an explicit command.
    """
    if signal not in ("exact", "ready", "none"):
        raise ValueError(signal)
    rows = []
    for l, r in product("01X", repeat=2):
        received = {"none": "?", "ready": r != "X", "exact": r}[signal]
        cmd = "release" if sealed else l + r
        acts = [("-", "-")] if "X" in l + r else [(cmd, "-"), ("-", cmd)]
        rows.append(((l, received), r, acts))
    return rows


def needed_switches(old, new):
    """Which workers' individual instructions differ? Both consoles work."""
    return {p for p in ("L", "R") if (old == p) != (new == p)}


if __name__ == "__main__":
    for title, rows in [
        ("No link", phones()), ("Verified at :30", phones(verified=30)),
        ("Verified at :31", phones(verified=31)),
        ("B retries on silence", phones(verified=30, retry=True)),
        ("Exactly one live, failed try prohibited", phones(("A", "B"), blind=True)),
        ("Exactly one live, failed try inert", phones(("A", "B"), blind=True, inert=True)),
        ("Ready only", prints("ready")), ("Exact", prints("exact")),
        ("Sealed press, ready only", prints("ready", sealed=True)),
    ]:
        print(title, "=>", choose(rows))
    print("Switch L to R, rebrief", sorted(needed_switches("L", "R")))
