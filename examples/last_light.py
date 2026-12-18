"""Offline replay of The last light. No probabilities or authority inferred."""
from itertools import product
from functools import lru_cache

A, B, BOTH = 1, 2, 3
JOBS = ("FA", "FB", "E", "W", "-")
WORLDS = tuple(product("EW", (6, 7, None)))


def finish(job, start, truth, storm=10, relay=True):
    if start + 4 > storm:
        return 0
    if job.startswith("F"):
        return {"FA": A, "FB": B}[job]
    return BOTH if relay and job == truth else 0


def run(plan, start=6, storm=10, relay=True, delay=0):
    # The plan can read only the channel answer usable by the decision.
    def job(ch, arrival):
        return plan["EW".index(ch)] if arrival is not None and arrival + delay <= start else plan[2]
    return tuple(finish(job(c, a), start, c, storm, relay) for c, a in WORLDS)


def dominates(x, y):
    return x != y and all(a | b == a for a, b in zip(x, y))


def report():
    plans = list(product(JOBS, repeat=3))
    vectors = set(map(run, plans))
    frontier = {x for x in vectors if not any(dominates(y, x) for y in vectors)}
    print("Rules, ≥1 guaranteed, both guaranteed:", len(plans),
          sum(all(run(p)) for p in plans), sum(min(run(p)) == BOTH for p in plans))
    print("Distinct vectors, never both, undominated:", len(vectors),
          sum(BOTH not in x for x in vectors), len(frontier))
    for p in plans:
        if run(p) in frontier:
            print(" / ".join(p), " ".join(("-", "A", "B", "AB")[x] for x in run(p)))
    return vectors, frontier


# Initial position is E or W. A revolution through Park gives no feedback.
DRIVES = {"stop": {"E": "E", "W": "P", "P": "E"},
          "wrap": {"E": "W", "W": "P", "P": "E"}}


def position(drive, pos, strokes):
    for _ in range(strokes):
        pos = DRIVES[drive][pos]
    return pos


@lru_cache(None)
def good(drive, strokes):
    positions = {position(drive, ch, strokes) for ch in "EW"}
    # Verified type before rescue. Timely channel answer describes initial position.
    # With the wrap and silence, either authorised ferry remains feasible.
    return "P" not in positions and (drive == "wrap" or len(positions) == 1)


def latest(duration):
    """Search common prefixes, including a report mid-stroke. Whole seconds."""
    cap = 360 // duration
    # Given total counts h,r a policy can commit to min(h,r) strokes
    # before knowing the type. Start each such stroke as early as possible.
    # Extra strokes can start only when the type is known and the prefix is done.
    H = [k for k in range(cap+1) if good("stop", k)]
    R = [k for k in range(cap+1) if good("wrap", k)]
    return max((360 - abs(h-r)*duration for h in H for r in R), default=None)


def feasible(duration, arrival):
    """Independent feasible-prefix search, allowing the last stroke to cross arrival."""
    if arrival > 360:
        return False   # on silence neither one relay choice nor a ferry meets both promises
    # Reset belief after each stroke, preserving both possible origins. If the report
    # has arrived, continue independently on each design with time left.
    for n in range(1 + min(360 // duration, (arrival+duration-1) // duration)):
        extra = (360 - max(n*duration, arrival)) // duration
        if all(any(good(d, n+k) for k in range(extra+1)) for d in DRIVES):
            return True
    return False


def boundary():
    for d in range(1, 181):
        expected = 360 if d <= 120 else 360-2*d
        if latest(d) != expected:
            raise ValueError(("count search", d, latest(d), expected))
        for t in range(362):
            if feasible(d,t) != (t <= expected):
                raise ValueError(("prefix search", d,t))
    print("Type report by elapsed seconds (stroke, latest):", [(s,latest(s)) for s in (120,121,180,181)])
    print("Checked 180 × 362 equipment/arrival pairs. 361s represents any post-start type report.")


if __name__ == "__main__":
    report()
    boundary()
