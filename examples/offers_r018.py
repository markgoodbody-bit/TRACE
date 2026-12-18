"""Synthetic assignments, decisions and clocks. No authority or contact is created.
Checks are conditional on the supplied domain and the independence of its evidence.
"""
from itertools import product


def warrant(possible, claim):
    """Keep inconsistency separate from failed or missing support."""
    answers = {bool(claim(h)) for h in possible}
    if not answers:
        return "reopen"
    if len(answers) == 2:
        return "open"
    return "supported" if True in answers else "refuted"


PASSES = tuple(product((False, True), repeat=2))


def free_if_either(assume_voucher=False, assume_waiver=False, either_known=False):
    worlds = [(v, w) for v, w in PASSES
              if (not assume_voucher or v) and (not assume_waiver or w)
              and (not either_known or v or w)]
    return warrant(worlds, any)


def offer(today=None, desk_role=None, accepted=None):
    """Each world admits a private rehearsal at some date, with both modes.
    Approval for six sessions is unspecified. Asking is never a booking.
    Hypothesis for this fixture only: acceptance is current and scoped to
    solo practice today, and all other terms and access are confirmed.
    """
    if any(x is not None and type(x) is not bool for x in (today, desk_role, accepted)):
        raise ValueError("unknown, yes or no expected")
    worlds = [r for r in product((False, True), repeat=4)
              if all(x is None or x == val for val, x in
                     zip(r, (today, desk_role, accepted)))]
    return {
        "may offer today": warrant(worlds, lambda h: h[0] and h[1]),
        "may book solo today": warrant(worlds, lambda h: all(h[:3])),
        "may offer six": warrant(worlds, lambda h: h[1] and h[3]),
    }


def effects(receipt, available=48, setup=10, intake=60, finish=None,
            inclusive=False, continuing=None):
    """Minutes after 16:00, work runs uninterrupted if continuing is true.
    Readiness calculation alone does not grant use of a room or staff.
    """
    if setup < 0:
        raise ValueError("negative duration")
    ready = max(receipt, available) + setup
    timely = finish is None or ready < finish or (inclusive and ready == finish)
    admitted = receipt < intake
    possible = admitted and timely
    return admitted, ready, possible and continuing


def register(access, would_reply, delivery):
    """True means a reply reached this register, independent of its content."""
    return access and would_reply and delivery


def correction(seconds_left, routes, enquiry=0, delivery=90):
    """One private correction, strict deadline, route permissions supplied.
    Verification time included. Return alternatives, never infer permissions.
    """
    if min(enquiry, delivery) < 0:
        raise ValueError("negative duration")
    return set(routes) if enquiry + delivery < seconds_left else set()


if __name__ == "__main__":
    print("Free pass, vary unsupported assumptions, then use independent evidence")
    for v, w in PASSES:
        print("voucher assumed", v, "waiver assumed", w, free_if_either(v,w))
    print("disjunction independently supported", free_if_either(either_known=True))
    for facts in [(), (True, True), (True, True, True)]:
        print("today / role / solo yes", facts, offer(*facts))
    for receipt in (42, 49, 50, 55, 60):
        print("receipt / first ready / strict / inclusive", receipt,
              effects(receipt)[1], effects(receipt,finish=60,continuing=True)[2],
              effects(receipt,finish=60,inclusive=True,continuing=True)[2])
    print("Receipt possible in", sum(register(*h) for h in product((0,1),repeat=3)),
          "of 8 binary rows. These rows have no probability weights.")
    for check in (0, 29, 30, 40):
        print("extra seconds / route still timely", check, sorted(correction(120, ["agreed"], check)))
