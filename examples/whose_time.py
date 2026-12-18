"""Paid time, first turns and the survival of a correction. Run offline with Python 3.11+."""
from fractions import Fraction as F
from itertools import combinations


def counts(*xs):
    if any(type(v) is not int or v < 0 for v in xs):
        raise ValueError("Supply nonnegative integer counts or minutes.")


def fraction(x):
    if type(x) not in (int, F) or not 0 <= x <= 1:
        raise ValueError("Use an exact share from zero to one.")
    return F(x)


def capacity(preparation=35, review=5, lookup=0, *, paid=60, reserve=5):
    """Net minutes available in one contiguous interval. Negative means an unmet duty."""
    counts(preparation, review, lookup, paid, reserve)
    return paid - preparation - review - lookup - reserve


def options(minutes, controller, kit=None):
    """Available actions for Sam in the fixed case. Asking takes place before the block."""
    if type(minutes) is not int or controller not in ("sam", "queue", "unknown"):
        raise ValueError("Check time and allocation rule.")
    if kit is not None and type(kit) is not bool:
        raise ValueError("Check Kit's reply.")
    if minutes < 15 or controller != "sam":
        return set()
    return {"rest", "next job"} | ({"first page"} if kit is True else set())


def common_routes(views, *, service=False, received=55, verify_apply=5,
                  lookup=0, finish=60, strict=False, active=True):
    """For each view, intersect the permitted, effective routes over its histories."""
    counts(received, verify_apply, lookup, finish)
    if any(type(b) is not bool for b in (service, strict, active)):
        raise ValueError("Check scope, authority and timing convention.")
    if not views or set(views) != {"east","west"} or any(
            type(v) is not str or not v.strip() for v in views.values()):
        raise ValueError("Two queues and a nonempty observation per queue required.")
    ok = received + lookup + verify_apply + int(strict) <= finish
    answer = {}
    for origin, view in views.items():
        routes = ({origin} | ({"both-desk"} if service else set())) if ok and active else set()
        answer[view] = answer.get(view, routes) & routes
    return answer


def handover(p, r, q, c=0):
    """Mix, transmit, then repair a fraction c of the deficient outputs."""
    p,q,c=map(fraction,(p,q,c))
    if type(r) not in (int,F) or r <= 0:
        raise ValueError("Use positive exact relative weight.")
    u = q*r*p/(r*p+1-p)
    return u+c*(1-u)


def required(p, r, q, target):
    u = handover(p,r,q)
    t = fraction(target)
    return (t-u)/(1-u) if t>u else F(0)


def bounds(n, good, checked):
    """Checks on distinct copies with perfect restoration, no collateral loss."""
    counts(n,good,checked)
    if good>n or checked>n:
        raise ValueError("Counts exceed population.")
    return max(good,checked), min(n,good+checked)


def enumerate_bounds(n, good, checked):
    """Brute-force oracle, independent of the overlap formula. Small inputs only."""
    counts(n,good,checked)
    if n>12 or max(good,checked)>n:
        raise ValueError("Check input or use the closed form.")
    intact = set(range(good))
    return {len(intact.union(selected)) for selected in combinations(range(n),checked)}


def recovered(intact, checks, *, universe):
    """Count actual successful distinct restorations. Repeated visits add no copies."""
    good = set(intact)
    if not good <= universe:
        raise ValueError("Reconcile roster.")
    for item, timely, authorised, effective in checks:
        if item not in universe or any(type(x) is not bool for x in (timely,authorised,effective)):
            raise ValueError("Check roster, clocks and authority.")
        if timely and authorised and effective:
            good.add(item)
    return len(good)


def report():
    print("Minutes released by preparation:",55-35)
    print("Usable:",capacity(), "after a one-minute lookup:",capacity(lookup=1))
    for owner in ("queue","sam","unknown"):
        print("Sam can choose with Kit willing:",owner,sorted(options(capacity(),owner,True)))
    print("Kit passes:",sorted(options(capacity(),"sam",False)))
    ready={"east":"ready","west":"ready"}
    for view, kw in [(ready,{}),({"east":"E","west":"W"},{}),(ready,{"service":True}),
                     (ready,{"service":True,"lookup":1})]:
        print("Common routes:",{k:sorted(v) for k,v in common_routes(view,**kw).items()})
    p,q=F(1,2),F(2,5)
    print("Before recovery:", handover(p,2,q))
    print("Restoration required among losses:", required(p,2,q,p))
    print("Final count under 15 distinct perfect checks:",bounds(60,16,15))
    print("Sensitivity under 0, 1, 2, 5, 10 and 20 handovers, without recovery")
    for fidelity in (1,F(9,10),F(3,4),F(1,2),q):
        seq=[p]
        for _ in range(20):
            seq.append(handover(seq[-1],2,fidelity))
        print(fidelity,*[f"{float(seq[i]):.6f}" for i in (0,1,2,5,10,20)])
    ncases=0
    for n in range(1,13):
        for g in range(n+1):
            for a in range(n+1):
                lo,hi=bounds(n,g,a)
                if enumerate_bounds(n,g,a)!=set(range(lo,hi+1)):
                    raise ArithmeticError((n,g,a))
                ncases+=1
    print("All attainable counts agree with bounds for", ncases, "small triples.")


if __name__=="__main__":
    report()
