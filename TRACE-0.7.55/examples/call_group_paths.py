"""Finite rehearsal for one authorised test call and twelve synthetic test visits.

All receipts refer to the same stipulated ingress, service window and destination.
Leg identifiers are local to this test. A link records a verified causal handoff
between legs. The caller's identity and audio are absent throughout.
"""

from itertools import product


def h3_outcome(selected, timely_arrivals, links, *, complete):
    """Assess delivery through the selected H3 after-rings leg for this probe."""
    # Preserve the finite evidence for every sweep, including one-pass input.
    if type(complete) is not bool:
        raise ValueError("coverage must be a Boolean")
    links = tuple((start, end) for start, end in links)
    timely_arrivals = set(timely_arrivals)
    reachable = set(selected)
    while True:
        extended = reachable | {end for start, end in links if start in reachable}
        if extended == reachable:
            break
        reachable = extended

    if reachable & timely_arrivals:
        return "confirmed"
    return "excluded" if complete else "open"


def check_split_calls():
    # Both outgoing legs belong to the same incoming test. An endpoint receipt
    # and a selection may sit on different legs even with an identical call ID.
    legs = ("left", "right")
    subsets = [
        {leg for leg, present in zip(legs, mask) if present}
        for mask in product((False, True), repeat=2)
    ]
    same_call_positive = 0
    linked = 0
    false_positives = 0
    same_counts = set()

    for selected, arrived in product(subsets, repeat=2):
        shared_call_pass = bool(selected and arrived)
        truth = bool(selected & arrived)
        result = h3_outcome(selected, arrived, (), complete=True)
        assert result == ("confirmed" if truth else "excluded")
        same_call_positive += shared_call_pass
        linked += truth
        false_positives += shared_call_pass and not truth
        if len(selected) == len(arrived) == 1:
            same_counts.add(result)

    assert same_counts == {"confirmed", "excluded"}
    assert (same_call_positive, linked, false_positives) == (9, 7, 2)
    print("16 two-leg histories. Same-call test passes 9. Linked H3 delivery in 7.")
    print("Two false positives from the same-call test.")


def check_receipt_examples():
    # Relative minutes. Reaching the agreed endpoint at the cutoff counts.
    # The sibling and the transferred leg both carry the same test call ID.
    selected = {"H3-out"}
    cutoff = 4
    links = (("H3-out", "transfer"), ("transfer", "last-leg"))
    # (case, actual endpoint receipts, links visible, coverage complete, result)
    cases = [
        ("H3 directly at cutoff", {"H3-out": 4}, (), True, "confirmed"),
        ("H3 via a transfer", {"last-leg": 3}, links, True, "confirmed"),
        ("H3 and fallback both deliver", {"last-leg": 3, "backup": 2}, links, True, "confirmed"),
        ("fallback delivers alone", {"backup": 2}, links, True, "excluded"),
        ("fallback in time, H3 late", {"backup": 2, "last-leg": 5}, links, True, "excluded"),
        ("transfer join withheld", {"last-leg": 3}, links[1:], False, "open"),
        ("fallback receipt, partial coverage", {"backup": 2}, links, False, "open"),
        ("positive chain, other records unavailable", {"last-leg": 3}, links, False, "confirmed"),
        ("complete coverage, no arrival", {}, links, True, "excluded"),
        ("no receipts yet", {}, (), False, "open"),
    ]
    for case, receipts, available_links, complete, expected in cases:
        timely = {leg for leg, elapsed in receipts.items() if 0 <= elapsed <= cutoff}
        assert h3_outcome(selected, timely, available_links, complete=complete) == expected, case
    for ordered in (links, links[::-1]):
        assert h3_outcome({"H3-out"}, {"last-leg"}, iter(ordered), complete=True) == "confirmed"
        assert h3_outcome({"H3-out"}, {"last-leg"}, iter(ordered[:1]), complete=False) == "open"
    print("PASS one-pass links, both transfer orders and incomplete records.")
    print(f"{len(cases)} receipt cases passed, including transfer, cutoff and partial disclosure.")


def outcome_ranges(known, missing):
    # Each independently rostered probe ends, for the chosen deadline, in one
    # of three categories: H3 delivered, only the fallback delivered, or missed.
    service_counts = []
    h3_counts = []
    for rest in product(("H3", "fallback", "miss"), repeat=missing):
        outcomes = known + rest
        service_counts.append(sum(outcome != "miss" for outcome in outcomes))
        h3_counts.append(outcomes.count("H3"))
    return (min(service_counts), max(service_counts)), (min(h3_counts), max(h3_counts))


def check_twelve_probes():
    before = ("H3",) * 8 + ("miss",) * 4
    observed = ("H3",) * 6 + ("fallback", "miss")
    assert outcome_ranges(before, 0) == ((8, 8), (8, 8))
    assert outcome_ranges(observed, 4) == ((7, 11), (6, 10))
    assert outcome_ranges(observed + ("fallback", "fallback"), 2) == ((9, 11), (6, 8))
    assert outcome_ranges(observed + ("H3",) * 3, 1) == ((10, 11), (9, 10))
    print("12 probes per round. Initially service 7..11, via H3 6..10 (81 completions).")
    print("Verify two more fallback-only arrivals: service 9..11, via H3 6..8 (9 completions).")
    print("Verify three more H3 arrivals instead: service 10..11, via H3 9..10.")


if __name__ == "__main__":
    check_split_calls()
    check_receipt_examples()
    check_twelve_probes()
