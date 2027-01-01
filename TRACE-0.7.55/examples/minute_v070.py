"""Two decisions change. How many records need checking?
Run with python3 -IB examples/minute_v070.py. No prior files or network required.
These are stipulated cases. This is not a replay of recipient behaviour.
"""
from fractions import Fraction
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Run with assertions enabled")
# Minutes relative to 11:00. Equality is allowed. Every row is a possible
# independent record. The recipient cannot deduce one row from a sample quota.
REPLIES = ("yes", "pending", "no")
WORLD = tuple(product(REPLIES, (0, 1, 2)))
CHECK = "?"
MOVE, ASK, LEAVE = "MQL"
# The bench and class choice are unchanged in every branch. ASK means the
# one private question already authorised in the case. CHECK goes to the keeper.
def required(row, cutoff):
    answer, arrival = row
    if arrival > cutoff or answer == "no":
        return LEAVE
    return MOVE if answer == "yes" else ASK

def combined(row, t=0):
    answer, minute = row
    return minute <= t and answer == "yes", minute <= t and answer == "pending"

def raw(row):
    answer, minute = row
    return answer == "yes", answer == "no", minute <= 0

def ahead(row):
    return *combined(row, 1), row[1] <= 0

def receive(packet, cutoff, encode):
    # All decisions use the delivered packet. No access to the actual row.
    acts = {required(h, cutoff) for h in WORLD if encode(h) == packet}
    return next(iter(acts)) if len(acts) == 1 else CHECK

def decide_two(flags):
    return {(1, 0): MOVE, (0, 1): ASK, (0, 0): LEAVE}.get(flags, CHECK)

def decide_ahead(flags, cutoff):
    if flags is None or len(flags) != 3 or cutoff not in (0, 1):
        return CHECK
    answer = decide_two(flags[:2])
    if answer == CHECK:
        return CHECK
    return LEAVE if cutoff == 0 and not flags[2] else answer

def spelling(flags):
    return "".join(str(int(x)) for x in flags)

def check_fair():
    vectors = [tuple(required(h,t) for t in (0,1)) for h in WORLD]
    assert vectors == list(map(tuple, ("MM","LM","LL","QQ","LQ","LL","LL","LL","LL")))
    assert sum(a != b for a,b in vectors) == 2
    assert [(len(v), (len(v)-1).bit_length()) for v in
            ({a for a,b in vectors},set(vectors))] == [(3,2),(5,3)]
    # Each raw field is needed from that menu. Combined questions change the menu.
    sufficient = []
    for n in range(4):
        for fields in combinations(range(3), n):
            subset = lambda h: tuple(raw(h)[i] for i in fields)
            if all(receive(subset(h),0,subset) == required(h,0) for h in WORLD):
                sufficient.append(fields)
    assert sufficient == [(0,1,2)]
    for broken in (None, (), (True, True)):
        assert decide_two(broken) == receive(broken,0,combined) == CHECK
    assert all(decide_ahead((1,1,0), c) == CHECK for c in (0,1))
    assert decide_ahead(None,0) == CHECK
    # Lose the "no" flag. A supported pause differs from an accidental match.
    partial = lambda h: (raw(h)[0],raw(h)[2])
    assert partial(("no",0)) == partial(("pending",0)) == (False,True)
    assert receive((False,True),0,partial) == CHECK
    # Full first sheet, changed rule with the same packet, then selective refresh.
    print("M move, Q ask privately, L leave, ? check the record")
    print("design   reply    minute flags  first revised refreshed")
    for encode, reopen, cost in [(combined,7,32),(raw,4,31),(ahead,0,27)]:
        checks = bits = 0
        for row, (first,last) in zip(WORLD,vectors):
            packet = encode(row)
            bits += len(packet)
            start, changed = (receive(packet,t,encode) for t in (0,1))
            assert start == first
            if encode == combined:
                assert decide_two(packet) == first
            if encode == ahead:
                assert [decide_ahead(packet,t) for t in (0,1)] == [first,last]
            final = changed
            if changed == CHECK:
                checks += 1
                refresh = (lambda h: combined(h,1)) if encode == combined else (lambda h: (h[1] <= 1,))
                new = refresh(row)
                bits += len(new)
                final = receive(packet+new,1,lambda h: encode(h)+refresh(h))
            assert final == last
            print(f"{encode.__name__:8} {row[0]:8} {row[1]:+3}    {spelling(packet):5}    {start}      {changed}       {final}")
        assert (checks,bits) == (reopen,cost)
        print(f"Reopen {checks}/9, total {bits} answer bits")
    assert raw(("no",2)) != raw(("yes",2))
    assert len({ahead((a,2)) for a in REPLIES}) == 1
    assert 18 + 14 * Fraction(9,14) == 27

def check_flight():
    # These four possible last values exhibit the boundary and margin losses.
    count = lambda xs, test: next((i for i,x in enumerate(xs) if test(x)), None)
    rows = lambda x: (60,36,21,8,x)
    gt = lambda x: x > 60
    ge = lambda x: x >= 60
    outcomes = lambda flag: {count(rows(x),gt) for x in (59,60,61,62) if flag(x)}
    assert outcomes(gt) == {4} and outcomes(ge) == {None,4}
    assert count(rows(62),ge) == 0
    assert {x > 61 for x in (61,62) if gt(x)} == {False, True}
    print("EV4257 with 62 gives 4 under >60 and 0 under >=60. An inclusive flag leaves two outcomes for >60.")

if __name__ == "__main__":
    check_flight()
    check_fair()
    print("PASS 9 records, 5 pairs, 2 changed actions, 7 / 4 / 0 checks and 32 / 31 / 27 answer bits.")
