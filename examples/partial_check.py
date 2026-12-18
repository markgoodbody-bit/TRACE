"""B36 with one conditional-independence assumption relaxed. Python 3.11+.

All figures are stipulated. C = cupboard, L = loan, '+' = partial report.
Rows are (cupboard works, loan works, report positive, mass in units of 1/24).
Each strategy is a single local rule (what to book after minus, after plus).
No probabilities over the alternative rules or the labelled allocations.
"""
from fractions import Fraction as F
from itertools import product

ACTIONS = ("C", "L")
POLICIES = tuple(product(ACTIONS, repeat=2))


def table(a, b):
    """a,b are positive-report loan failures in the working and failed C strata.

    Each stratum weighs 12 units. Three loans fail. The report is positive
    in 8 working-cupboard units and 4 failed-cupboard units.
    """
    if any(isinstance(v, bool) or not isinstance(v, (int, F)) or
           not 0 <= v <= 3 for v in (a, b)):
        raise ValueError("Use an exact mass in [0,3] for each cupboard state.")
    cells = []
    for cupboard, positives, lost_plus in ((True, 8, a), (False, 4, b)):
        for report, width, lost in ((True, positives, lost_plus),
                                    (False, 12-positives, 3-lost_plus)):
            cells.extend(((cupboard, True, report, width-lost),
                          (cupboard, False, report, lost)))
    return tuple(cells)


def score(cells, policy, *, full=False):
    """Fixed effects, full permission, both routes feasible. Timing checked separately."""
    if policy not in POLICIES:
        raise ValueError("Give a booking for each of the two observable answers.")
    return sum((F(n, 24) for c, loan, signal, n in cells
                if (c if policy[int(c if full else signal)] == "C" else loan)), F())


def branch(cells, positive):
    """The actor sees only the answer, never a,b or a hidden route outcome."""
    if type(positive) is not bool:
        raise ValueError("A missing signal is not a negative answer.")
    subset = [(c, loan, n) for c, loan, signal, n in cells if signal == positive]
    total = sum(n for _, _, n in subset)
    if not total:
        raise ValueError("Do not condition on an empty observation.")
    return {"C": F(sum(n for c, _, n in subset if c), total),
            "L": F(sum(n for _, loan, n in subset if loan), total)}


def possible_switch(known_plus=0, known_minus=0):
    """Sharp ex ante gain range for switching to C on + versus always L.

    The only extra evidence is the sign attached to a subset of the six
    failed-loan units. Inputs are masses, never failed booking counts
    inferred from an empty register or missing availability.
    """
    if any(isinstance(v, bool) or not isinstance(v, (int, F)) or v < 0
           for v in (known_plus, known_minus)) or known_plus+known_minus > 6:
        raise ValueError("Inconsistent evidence on the six failures. Reopen.")
    return F(known_plus-4, 24), F(2-known_minus, 24)


def early_enough(minute, *, cost=2, lock=10):
    """Minutes from 16:00. If late, book on earlier information before waiting."""
    if any(type(x) is not int or x < 0 for x in (minute, cost, lock)):
        raise ValueError("Expected nonnegative whole minutes.")
    return minute + cost < lock


def report():
    for a,b in ((0,0), (2,1), (2,2), (3,3)):
        t = table(a,b)
        partial = {"".join(p): str(score(t,p)) for p in POLICIES}
        print(f"a={a}, b={b}, k={a+b}: (-,+) {partial}, full LC={score(t,('L','C'),full=True)}")
    for pos,neg in ((0,0),(0,3),(4,2),(5,0)):
        low,high=possible_switch(pos,neg)
        print(f"Verified failure mass +{pos} -{neg}: change [{low}, {high}]")
    print("Can use a guaranteed full reply at :07, :08?",early_enough(7),early_enough(8))


if __name__ == "__main__":
    report()
