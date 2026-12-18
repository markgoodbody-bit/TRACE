"""Four synthetic decisions. The stated service bounds are inputs.
Offline Python 3.11+. No messages sent. No native display emulation.
"""
from itertools import product


def rehearsal(visible):
    """The room stands. Only Pat can supply the paid cover in this fixture.
    A tick does not say whether the cover agreement took effect.
    The duet label concerns its booking under Sam's stated condition.
    """
    rows = {False, True} if visible == 'asked' else {
        'cover verified': {True}, 'cover ruled out': {False}}[visible]
    claim = {frozenset([True]):'agreed', frozenset([False]):'unavailable'}
    return dict(room=True, piano=True, solo=False,
                duet=claim.get(frozenset(rows),'unconfirmed'))


def starts(k, need=10):
    if not (0 <= k <= 10 and 1 <= need <= 15):
        raise ValueError('outside the gap')
    return {b for b in range(16-need) if b+need <= k or b >= k+5}


def scan(k, need=10):
    """Minute by minute, allowing no handover time."""
    return {b for b in range(16-need)
            if not set(range(k,k+5)).intersection(range(b,b+need))}


def cover_rows():
    return [(k, k+(10-k), max(k,10-k), sorted(starts(k))) for k in range(11)]


def fixed_break(positions):
    if not positions:
        raise ValueError('reopen empty premises')
    return set.intersection(*(starts(k) for k in positions))


ALL = tuple(product('EW-', repeat=2))
SHOP = tuple(p for p in ALL if '-' not in p)
FIXED = tuple(p for p in ALL if p[0]==p[1])
BINDING = (('E','W'),)


def delivery(policies, act=60, travel=17*60):
    """Seconds from dispatch's 16:42 report. Latest departure 16:43,
    latest physical handover 17:00. The booked order is already accepted.
    """
    if not policies or any(p not in ALL for p in policies) or min(act,travel)<0:
        raise ValueError('unknown policy set or times')
    return (act <= 60 and act+travel <= 18*60 and
            all(all(route==ready for route,ready in zip(p,'EW')) for p in policies))


def latest(rounds):
    """Minute after 16:00 for serial one-minute rounds. Any re-entry uses
    the same credit only after an assured void within those bounds.
    """
    if type(rounds)!=int or rounds<1:
        raise ValueError('positive number of rounds needed')
    return 40-rounds


def guess(scheme_permits, player_assents, now):
    return scheme_permits is True and player_assents is True and now <= latest(1)


WEB, PRINT = 1, 2
BOTH = WEB | PRINT


def corrections(histories):
    """Actual prior flips relative to both outlets on. Only toggles available."""
    if not histories or any(h not in range(4) for h in histories):
        raise ValueError('check prior states')
    return {more for more in range(4)
            if all(BOTH ^ earlier ^ more == PRINT for earlier in histories)}


def main():
    for seen in ['asked','cover verified','cover ruled out']:
        print(seen,rehearsal(seen))
    print('key offset / total / continuous / starts',cover_rows())
    assert all(starts(k,n)==scan(k,n) for k in range(11) for n in range(1,16))
    assert fixed_break((0,10)) == set()
    assert all(starts(k) for k in (0,10)) and not starts(5)
    for name,policies in [('desk',FIXED),('may choose either shop',SHOP),
                          ('include stand down',ALL),('binding',BINDING)]:
        print(name,len(policies),'rules, winners',
              [p for p in policies if delivery((p,))], 'guarantee',delivery(policies))
    assert not delivery(SHOP) and delivery(BINDING)
    print('latest submissions', ['16:%02d'%latest(n) for n in (1,2,3)])
    print('additional flips 0 none, 1 web, 2 print, 3 both')
    for states in [(WEB,),(PRINT,),(WEB,PRINT)]:
        print(states,sorted(corrections(states)))
    assert not corrections((WEB,PRINT))


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('enable assertions')
    main()
