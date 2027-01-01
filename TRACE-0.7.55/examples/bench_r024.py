"""TRACE r024 · A turn at the bench. Finite, invented terms. Run with python3 -IB.

Times are integer minutes after 10:00. The keeper can make one hold by minute
5. Its purpose may be settled later under either of two explicit permissions.
Clock and kit defaults are the stated example. Supply evidence for the people,
the permission, help and competing obligations. A desk record cannot establish
access, use, learning or benefit. Check the physical window separately.
"""
from dataclasses import dataclass, replace
from itertools import product


@dataclass(frozen=True)
class Work:
    minutes: int                           # including setup and clearing up
    needs: frozenset[str]
    permitted: bool | None = None
    help_ready: bool | None = None


@dataclass(frozen=True)
class Offer:
    by: int = 12                           # last recording minute
    inclusive: bool = True
    delay: int = 1                         # from the later of hold and receipt
    held: int = 5
    funded: bool | None = None
    authorised: bool | None = None
    willing: bool | None = None
    displaces_promised_turn: bool | None = None
    choose_at_bench: bool = False          # separate permission
    minutes: int = 30
    kit: frozenset[str] = frozenset({"part", "hand tools", "pencil", "paper"})


def bit(value, optional=False):
    if type(value) is not bool and not (optional and value is None):
        raise ValueError("expected a Boolean or an explicitly permitted unknown")


def clock(*values):
    if any(type(v) is not int or v < 0 for v in values):
        raise ValueError("whole nonnegative minutes required")


def check_use(work, offer):
    """Test the resource conditions without consulting an activity name."""
    if work is None:
        return "use unknown"
    clock(work.minutes, offer.minutes)
    if not work.minutes or not isinstance(work.needs, frozenset):
        raise ValueError("give the duration and required equipment")
    bit(work.permitted, True)
    bit(work.help_ready, True)
    if work.permitted is False:
        return "use refused"
    if work.minutes > offer.minutes or not work.needs <= offer.kit or work.help_ready is False:
        return "outside available support"
    if work.permitted is None or work.help_ready is None:
        return "use unknown"
    return "fits"


def record(offer, answer, received=None, work=None):
    """One fresh decision under the stated terms. Check prior instructions separately.

    With work supplied the yes is conditional on that use. For an unconditional
    time acceptance under local-choice terms call record without work, then
    check_use on any additional suggestion. A desk result does not establish
    physical access, reserved inventory at use time or a completed turn.
    """
    if answer == "no":
        return "declined"
    if answer == "only if":
        return "condition open"
    if answer is None:
        return "answer unknown"
    if answer != "yes":
        raise ValueError("unrecognised answer")
    for term in (offer.funded, offer.authorised, offer.willing):
        bit(term, True)
    bit(offer.displaces_promised_turn, True)
    for term in (offer.inclusive, offer.choose_at_bench):
        bit(term)
    clock(offer.held, offer.by, offer.delay, offer.minutes)
    terms = (offer.funded, offer.authorised, offer.willing)
    if (offer.held > 5 or not offer.minutes or offer.displaces_promised_turn
            or False in terms):
        return "no valid hold"
    if None in terms or offer.displaces_promised_turn is None:
        return "hold unknown"
    if received is None:
        return "receipt unknown"
    clock(received)
    finish = max(offer.held, received) + offer.delay
    if finish > offer.by or (finish == offer.by and not offer.inclusive):
        return "late"
    if offer.choose_at_bench and work is None:
        return "time only"
    result = check_use(work, offer)
    return "time and use" if result == "fits" else result


def fits_window(recorded, earliest, start, end, activation, duration):
    """Inclusive last finish. All times in minutes from 10:00.

    earliest is when the learner can be present. Activation starts after
    recording. Duration includes setup and clearing. No inference of consent.
    """
    if any(x is None for x in (recorded, earliest, start, end, activation, duration)):
        return None
    clock(recorded, earliest, start, end, activation, duration)
    if start >= end or duration == 0:
        raise ValueError("positive window and duration required")
    return max(recorded + activation, earliest, start) + duration <= end


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    open_use = Offer(funded=True, authorised=True, willing=True, displaces_promised_turn=False)
    assert record(replace(open_use, displaces_promised_turn=None), "yes", 10) == "hold unknown"
    # Only now supply proposals. The earlier resource rule never listed activities.
    repair = Work(30, frozenset({"part", "hand tools"}), permitted=True, help_ready=True)
    drawing = Work(20, frozenset({"part", "pencil", "paper"}), permitted=True, help_ready=True)
    requests = (repair, drawing)
    assert record(Offer(), "yes", 10, drawing) == "hold unknown"
    for evidence in ({}, {"permitted": True}, {"help_ready": True}):
        proposal = Work(20, drawing.needs, **evidence)
        assert record(open_use, "yes", 10, proposal) == "use unknown"
    # Enumerate rules using only the information available at the decision.
    # A rule maps every observation to one use. A mixed rule that sometimes
    # misses cannot make a guarantee. Each row presumes a willing learner.
    def covering_rules(views):
        signals = sorted(set(views))
        rules = (dict(zip(signals, choices)) for choices in product(requests, repeat=len(signals)))
        return [rule for rule in rules if all(rule[signal] == idea
                                              for signal, idea in zip(views, requests))]

    hidden, visible = ("same", "same"), ("repair", "draw")
    assert all(check_use(idea, open_use) == "fits" for idea in requests)
    assert not covering_rules(hidden) and len(covering_rules(visible)) == 1
    # The desk can reserve the same time in both histories. Who distinguishes
    # the uses? If the choice stays private, the learner can, the desk cannot.
    assert all(record(replace(open_use, choose_at_bench=True), "yes", 10) == "time only"
               and check_use(idea, open_use) == "fits" for idea in requests)
    assert record(open_use, "yes", 10) == "use unknown"
    print("PASS No fixed choice covers both. One rule works after learning, including a permitted local choice.")
    for idea in requests:
        assert record(open_use, "yes", 10, idea) == "time and use"
        assert record(replace(open_use, by=10), "yes", 10, idea) == "late"
        assert record(open_use, "yes", 11, idea) == "time and use"
        assert record(open_use, "yes", 12, idea) == "late"
        assert record(replace(open_use, inclusive=False), "yes", 11, idea) == "late"
    assert fits_window(12, 30, 30, 60, 0, 30)
    assert not fits_window(12, 11, 11, 41, 0, 30)
    assert fits_window(12, 12, 12, 42, 0, 30)
    assert not fits_window(12, 12, 12, 42, 1, 30)
    assert fits_window(12, None, 30, 60, 0, 30) is None
    private_time = replace(open_use, choose_at_bench=True)
    assert record(private_time, "yes", 9) == "time only"
    extra = replace(drawing, permitted=False)
    assert check_use(extra, private_time) == "use refused"
    assert record(private_time, "yes", 9, extra) == "use refused"
    print("PASS Explicit facts, separate acceptance of time, conditional use and actual time left.")
    print("PASS One authorised hold covers either later request. Last receipt 10:11 inclusive.")
    assert record(open_use, "yes", 10, Work(15, frozenset({"kiln"}), permitted=True, help_ready=True)) == "outside available support"
    assert record(open_use, "yes", 10, replace(repair, minutes=31)) == "outside available support"
    assert record(open_use, "yes", 10, replace(drawing, permitted=False)) == "use refused"
    assert record(open_use, "yes", 10, replace(drawing, help_ready=None)) == "use unknown"
    assert record(open_use, "yes", 10, replace(drawing, permitted=None)) == "use unknown"
    assert record(open_use, "yes", 10) == "use unknown"
    private = replace(open_use, choose_at_bench=True)
    assert record(private, "yes", 10) == "time only"
    assert record(private, "yes", 10, replace(drawing, permitted=False)) == "use refused"
    assert record(private, "yes") == "receipt unknown"
    for offer in (open_use, private):
        assert record(offer, "no", 10) == "declined"
        assert record(offer, None) == "answer unknown"
        assert record(offer, "only if", 10) == "condition open"
        for key in ("funded", "willing", "authorised"):
            assert record(replace(offer, **{key: False}), "yes", 10, drawing) == "no valid hold"
            assert record(replace(offer, **{key: None}), "yes", 10, drawing) == "hold unknown"
        for altered in (replace(offer, held=6), replace(offer, displaces_promised_turn=True)):
            assert record(altered, "yes", 10, drawing) == "no valid hold"
    print("PASS Permission, equipment, unknowns, competing promise, silence, conditions and privacy.")
    # With a fixed booking the keeper can start processing the choice at once.
    # A previously authorised request can arrive before the trial even begins.
    fixed = replace(open_use, held=0, by=5)
    for receipt, allowed in ((0, True), (4, True), (5, False), (10, False)):
        assert (record(fixed, "yes", receipt, repair) == "time and use") == allowed
    assert record(replace(fixed, inclusive=False), "yes", 4, repair) == "late"
    # Search possible check start times, independently of record's finish formula.
    tested = 0
    for held, received, delay, end, inclusive in product(range(6), range(14), range(4), range(5, 14), (False, True)):
        case = replace(open_use, held=held, by=end, delay=delay, inclusive=inclusive)
        possible = any(start >= received and start >= held and start + delay < end + int(inclusive)
                       for start in range(end + 1))
        assert (record(case, "yes", received, drawing) == "time and use") == possible
        tested += 1
    for key, value in (("authorised", "False"), ("funded", 1), ("by", True),
                       ("delay", -1), ("choose_at_bench", "yes")):
        try:
            record(replace(open_use, **{key: value}), "yes", 10, repair)
        except ValueError:
            continue
        raise AssertionError(key)
    print(f"PASS Fixed booking alternative, {tested:,} schedules and five malformed inputs.")
    print("LIMIT Terms stipulated. No observation of a person or field evidence of efficacy.")


if __name__ == "__main__":
    main()
