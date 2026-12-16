"""Finite examples for TRACE 0.6.8 r007. There are no live decisions or sends."""
from fractions import Fraction
from itertools import product
from math import expm1, log1p


def histories(enabled=None, usable=None, booked=None):
    """Enumerate the one-route model. None leaves a bit unresolved."""
    evidence = enabled, usable, booked
    if any(v is not None and (type(v) is not int or v not in (0, 1)) for v in evidence):
        raise ValueError("Use 0, 1 or None for each field")
    return tuple(row for row in product((0, 1), repeat=3)
                 if row[2] <= row[1] <= row[0]
                 and all(v is None or v == bit for v, bit in zip(evidence, row)))


def hits(**evidence):
    """All compatible (disabled, unusable, usable but unbooked) contributions. No reply inferred."""
    rows = histories(**evidence)
    if not rows:
        raise ValueError("Revisit the evidence or the one-route assumption")
    return {(1-e, e-u, u-b) for e, u, b in rows}


def comparison():
    """Hold the first two places fixed and vary C's route and booking."""
    for e, u, b in histories():
        # A can book and books. B can book and declines this round.
        yield (e, u, b), 2+u, 2-b


def clerk(instruction, *, receipt=None, can_book=False):
    """Actions under the workshop's fixed permissions, terms and resources.
    receipt is the first feasible minute of receipt by C after 15:00.
    can_book means a free, authorised booking can still be completed in time.
    """
    if instruction == "stop invitations":
        return "stop invitations"
    if instruction == "book if free":
        if type(can_book) is not bool:
            raise ValueError("Booking feasibility and authority must be a Boolean")
        return "book and verify" if can_book else "check terms and remaining time"
    if instruction == "send terms":
        if receipt is None:
            return "check delivery window"
        if type(receipt) is not int or receipt < 0:
            raise ValueError("Expected whole minutes since 15:00")
        return "send private offer" if receipt + 6 < 60 else "seek extension or later offer"
    if instruction is None:
        return "no new authority from a correction"
    raise ValueError("Outside this example")


def from_history(q, d, n):
    """Best expected accuracy on today's answer in the separate independent-offer model."""
    if type(n) is not int or n < 0 or not 0 <= q <= 1 or not 0 <= d <= 0.5:
        raise ValueError("Need n >= 0 whole rounds, 0 <= q <= 1 and 0 <= d <= 1/2")
    if not n or not q or d == 0.5:
        return 0.5
    # Keep the ratio and n*loss finite even for subnormal q or very large n.
    q, d = Fraction(q), Fraction(d)
    loss = q + 2*d*(1-q)
    exposure = n*loss
    if exposure >= 40 or float(loss) == 1:
        # The omitted residual is below binary64 precision at the result.
        mass = 1.0
    elif loss < Fraction(1, 2**54):
        # log(1-loss)/loss differs from -1 by less than a binary64 ulp.
        mass = -expm1(-float(exposure))
    else:
        x = float(loss)
        mass = -expm1(float(exposure) * (log1p(-x)/x))
    return 0.5 + 0.5 * float(q*(1-2*d)/loss) * mass


if __name__ == "__main__":
    print("C (enabled, usable, booked) | usable out of 3 | no-booking hits out of 3")
    for row, usable, score in comparison():
        print(f"{row!s:26} | {usable:15} | {score}")
    for minute in (53, 54):
        print(f"Receipt at 15:{minute}", clerk("send terms", receipt=minute))
    for request in ("book if free", "stop invitations", None):
        print(request, "→", clerk(request, can_book=True))
    print("Separate probability example")
    print(f"Always predict no booking: {1 - 0.02/2:.2%}")
    print(f"Predict the present answer: {from_history(0.02, 0.05, 10**6):.2%}")
