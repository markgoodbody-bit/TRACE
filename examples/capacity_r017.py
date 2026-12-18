"""Fixed plan, one class of interchangeable places. Untimed obligations stay separate."""
from typing import NamedTuple


class Peak(NamedTuple):
    material: int
    committed: int
    extra: int


def size(initial, capacity, events):
    """Count one RESERVED place until release or conversion to resident stock.

    Events follow actual tie order. A reservation is already exclusive.
    This scalar model assumes all booked quantities represent distinct places.
    """
    if any(type(x) is not int or x < 0 for x in (initial, capacity)):
        raise ValueError("nonnegative whole places required")
    s, r = initial, 0
    material = committed = s
    for kind, n in events:
        if type(n) is not int or n < 1:
            raise ValueError("positive whole places required")
        if kind == 'reserve':
            r += n
        elif kind == 'arrive':
            s, r = s+n, r-n
        elif kind == 'cancel':
            r -= n
        elif kind == 'take':
            s -= n
        elif kind == 'unreserved':
            s += n
        else:
            raise ValueError(kind)
        if min(s,r)<0:
            raise ValueError("impossible event in proposed path")
        material, committed = max(material,s), max(committed,s+r)
    return Peak(material, committed, max(0,committed-capacity))


if __name__ == '__main__':
    for order in [('reserve','take','arrive'), ('take','reserve','arrive')]:
        print(order, size(6,6,[(k,2) for k in order]))
