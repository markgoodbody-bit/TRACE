"""TRACE 0.7. Finite examples of presentation, commitment and access.
Python 3.11+. No data or external calls. Times use whole minutes.
"""
from itertools import permutations, product
if not __debug__:
    raise SystemExit("Enable assertions to run this example.")

# Each record travels as a whole. Any true claim to a time belongs to a person.
rows = (("Ash", "Pine", 50), ("Birch", "Oak", 60))
A, B = [row[0] for row in rows]
groups = (A, B)
faults = (frozenset(), frozenset([A]), frozenset([B]), frozenset(groups))

def propose(display, booking=None, rule="review"):
    if sorted(display) != sorted(rows):
        raise ValueError("different case")
    if booking is not None:
        if booking not in groups:
            raise ValueError("unknown booking")
        return booking
    # Two deliberately flawed rules and a legitimate unresolved tie.
    if rule == "first line":
        return display[0][0]
    if rule == "alphabet":
        return min(row[0] for row in display)
    if rule == "review":
        return None
    raise ValueError("unknown rule")

def lessons(first, late, early=0, last=35):
    """Whole lessons available, not attendance. Time relative to 17:00."""
    if first not in groups or not late <= set(groups):
        raise ValueError("check group and outage")
    if not (0 <= early and early + 20 + 12 <= last and last + 20 <= 60
            and last + 20 + 15 <= 75):
        raise ValueError("check lesson schedule")
    return tuple((early if first == name else last) >= (25 if name in late else 0)
                 for name in groups)

def choose(pine_ready, *, agreement, reliable_local, authorised, minute,
           setup=0, fixed=A):
    """An approved rule for both tablets and the driver is needed by the deadline.
    Absent or late signal under the new agreement has an agreed Ash-first fallback.
    Otherwise the original appointments stand. No inference from silence.
    """
    if not (agreement and reliable_local and authorised):
        return fixed, False
    if pine_ready is None or minute + setup > -15:
        return A, False
    return (A if pine_ready else B), True

def school():
    copies = list(permutations(rows))
    assert [propose(c, rule="first line") for c in copies] == [A,B]
    assert [propose(c, rule="alphabet") for c in copies] == [A,A]
    assert [propose(c) for c in copies] == [None,None]
    for name,c,rule in product(groups,copies,["first line","alphabet","review"]):
        assert propose(c, name, rule) == name
    try:
        propose(((A,"Oak",60),(B,"Pine",50)))
    except ValueError:
        pass
    else:
        raise AssertionError("moving a name alone changed the facts")
    valid=[]
    for f,e,l in product(groups,range(61),range(61)):
        try:
            lessons(f,faults[0],e,l)
        except ValueError:
            continue
        valid.append((f,e,l))
    assert len(valid)==90 and max(e for f,e,l in valid)==8
    assert min(l for f,e,l in valid)==32 and max(l for f,e,l in valid)==40
    target=((1,1),(0,1),(1,1),(0,1)),((1,1),(1,1),(1,0),(1,0))
    for f,e,l in valid:
        assert tuple(lessons(f,w,e,l) for w in faults)==target[groups.index(f)]
    changes=[tuple(x-y for x,y in zip(lessons(A,w),lessons(B,w))) for w in faults]
    assert changes==[(0,0),(-1,0),(0,1),(-1,1)]
    # Even if the one fixed group can accept either single slot before booking,
    # both fault histories together require it to use different slots.
    for fixed in groups:
        assert any(not all(lessons(fixed,w)) for w in faults[1:3])
    assert all({f for f in groups if all(lessons(f,w))}=={good}
               for w,good in zip(faults[1:3],(B,A)))
    counted=0
    for late,grant,local,permission,m,prep,signal in product(
            faults,[False,True],[False,True],[False,True],[-35,-16,-15,-14],[0,1],[False,True]):
        counted+=1
        ready=(A not in late) if signal else None
        first,cert=choose(ready,agreement=grant,reliable_local=local,
                          authorised=permission,minute=m,setup=prep)
        use=grant and local and permission and signal and m<=-15-prep
        assert cert==use
        assert first==(B if use and A in late else A)
        if use:
            assert sum(lessons(first,late))==(1 if len(late)==2 else 2)
    assert counted==512
    # A late variant could allow a different timetable only by prior agreement.
    print("PASS two presentations, genuine bookings, false stability, 90 schedules, four faults, 512 decision settings.")
    print("Missed lessons, change from Ash first to Birch first",changes)

def packs():
    hist=list(product(range(17),repeat=3))
    released=lambda k: tuple(min(4,x//4) for x in k)
    assert released((16,16,0))==(4,4,0) and released((0,0,0))==(0,0,0)
    assert max(sum(k) for k in hist if not k[2])==32
    assert all(0<=sum(k)<=48 and sum(released(k))<=12 for k in hist)
    assert sum(released(k)==(4,4,4) for k in hist)==1
    # Alternative offers are individually reserved under the stipulated terms.
    def separate(k, terms):
        if not terms:
            return None
        return tuple((s,i) for s in range(len(k)) for i in range(4))
    assert all(len(set(separate(k,True)))==12 and separate(k,False) is None for k in hist)
    assert (min(sum(k) for k in hist),max(sum(k) for k in hist))==(0,48)
    print("PASS 4,913 whole-kg combinations, three street pools, separate offers and permission check.")

def repair():
    # Relative to 09:00. At the repair counter the families must be present
    # for all five minutes of direct issue and all five minutes of handback.
    def best(opens):
        return max((min(65-5-j-5,10),-i,-j)
                   for i in range(max(5,opens),21)
                   for j in range(40,56)
                   if 10<=i+5 and i+15<=35 and i+20+20<=j and j+5+10+5+15<=90)
    assert best(5)==(10,-5,-45) and best(10)==(5,-10,-50)
    # Library balances after the adjustment. Item verification remains separate.
    for cap,spend,left in [(9,7,18),(0,25,0)]:
        balances=[min(v,cap) for v in (14,11,0)]
        assert sum(balances)==left and 25-left==spend
        for verified in (True,False):
            allowed=tuple(v<10 and (i==0 or (i==1 and verified)) for i,v in enumerate(balances))
            assert allowed==(True,verified,False)
    print("PASS two site clocks, reading durations, balances and independent lost-item blocks.")

def streets():
    real={"NE","ES","SW","WN"}
    def linked(x,y,cut):
        assert cut<=real
        reach={x}
        for _ in range(3):
            for edge in real-cut:
                if reach.intersection(edge):
                    reach.update(edge)
        return y in reach
    for move,paths in [("ES",(False,False)),("NE",(False,True)),("SW",(True,False))]:
        assert tuple(linked(x,y,{"WN",move}) for x,y in ("NS","EW"))==paths
    print("PASS original restrictions and both residual routes on real internal links.")

if __name__=="__main__":
    school()
    packs()
    repair()
    streets()
