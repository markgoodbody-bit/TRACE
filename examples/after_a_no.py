"""Who can still act after Lee leaves? Offline, synthetic, Python 3.11+."""
from fractions import Fraction as F
from itertools import product
from typing import NamedTuple

# Histories order the maker's route first, then Ari's. Consent is specific to
# the shared desk. In the proof both people always want a correction.
HISTORIES = tuple(product(('M0', 'M1'), ('A0', 'A1')))
REPLIES = ((True, True), (True, False), (False, True), (False, False))
SHARED = 'shared'
HOSTS = 'Jo or Lee may host Ari today.'
LEE_ONLY = 'Only Lee may host Ari today.'
HEADING = 'Who may host'
CLOSED = ('14:45–14:55. Jo chooses paid rest, another job or hosting Ari’s first turn if authorised.\n'
          'Ari can decline or stop. Keep 14:55–15:00 for corrections.\n' + HEADING)


def host(copy, *, jo_willing=True, ari_willing=True):
    """Use only the two trusted versions of this shift note, never arbitrary text."""
    if jo_willing is not True or ari_willing is not True:
        return 'no joint turn'
    if copy == CLOSED + '\n' + HOSTS:
        return 'Jo may host'
    if copy == CLOSED + '\n' + LEE_ONLY:
        return 'Jo may not host'
    return 'check before starting'


def plans(history, consent):
    """All valid simultaneous pairs of desks (one paid shared slot)."""
    choices = [(desk, SHARED) if yes else (desk,)
               for desk, yes in zip(history, consent, strict=True)]
    return set(product(*choices)) - {(SHARED, SHARED)}


def common(histories, consent):
    # No history would indicate inconsistent premises, not universal permission.
    if not histories:
        raise ValueError('Recheck the evidence')
    return set.intersection(*(plans(h, consent) for h in histories))


def works(labels, replies):
    """An advance label must support every later reply, decision made after reply."""
    blocks = {}
    for h, label in zip(HISTORIES, labels, strict=True):
        blocks.setdefault(label, []).append(h)
    return all(common(block, consent) for block in blocks.values() for consent in replies)


def counts(replies):
    return tuple(sum(works(labels, replies) for labels in product(range(k), repeat=4))
                 for k in range(1, 5))


class Outcome(NamedTuple):
    desk: str | None
    time: int | None  # seconds after 14:55, completed change and readback
    record: str


def reference(desk, i):
    """Use current evidence for this job only. Pass None for unresolved claims."""
    if desk not in (None, 'MA'[i]+'0', 'MA'[i]+'1'):
        raise ValueError('Check job-specific references')
    return desk


def dispatch(known, consent, directory=None, delay=30, failed=(), *, verified=(True,True)):
    """Both fixes are requested. Refusal applies to the shared desk only.
    verified = terms for this correction are independently established.
    Known = independently verified current routes, never disputed values.
    Directory = permitted lookup by index. Do not inspect it before charging
    for the query. A missing or stale answer is represented by None.
    The only other server has one slot. Break ties maker first for this demo.
    """
    if type(delay) is not int or delay < 0:
        raise ValueError('Expected seconds >= 0')
    if len(known) != 2 or len(consent) != 2 or any(type(x) is not bool for x in consent):
        raise ValueError('One reference and one shared-desk answer per claim')
    if len(verified) != 2 or any(type(x) is not bool for x in verified):
        raise ValueError('Check the grounds for each change')
    desk = [reference(x, i) if verified[i] else None for i, x in enumerate(known)]
    for i in range(2):
        if verified[i] and desk[i] is None and consent[i]:
            desk[i] = SHARED
            break
    result = []
    elapsed = 0
    for i, route in enumerate(desk):
        ready = 0  # known routes start immediately, even during another lookup
        if verified[i] and route is None and directory is not None and elapsed + delay + 240 < 300:
            elapsed += delay
            ready = elapsed
            route = reference(directory[i], i)
        if route is None or ready + 240 >= 300:
            result.append(Outcome(None, None, ('hold proof', 'protect credit')[i]))
        elif route in failed:
            result.append(Outcome(route, None, ('hold proof', 'protect credit')[i]))
        else:
            result.append(Outcome(route, ready + 240,
                                  ('new date on held proof', '1 turn available')[i]))
    return tuple(result)


def loss_time(n, fidelity, weight=2):
    """Exact expected copying rounds to lose the last intact copy, starting full.
    Independent replacement given current count. No outside restoration.
    Solve (I-Q)t=1 on transient states using rational row reduction.
    """
    from math import comb
    if not 0 <= fidelity < 1 or not 1 <= n <= 10 or weight <= 0:
        raise ValueError('Finite check needs a possible loss, positive weight and 1..10 copies')
    rows = []
    for i in range(1, n+1):
        p = F(fidelity) * F(weight*i, weight*i + n-i)
        rows.append([int(i == j) - comb(n, j)*p**j*(1-p)**(n-j)
                     for j in range(1, n+1)] + [F(1)])
    for k in range(n):
        rows[k] = [x/rows[k][k] for x in rows[k]]
        for i in range(n):
            if i != k:
                rows[i] = [x-rows[i][k]*y for x, y in zip(rows[i], rows[k])]
    return rows[-1][-1]


def copies(x, q, weight, c, policy):
    """One deterministic round in CC's model. Ties are left unchanged."""
    y = q*weight*x/(weight*x + 1-x)
    if policy == 'reference':
        return y + c*(1-y)
    if policy == 'majority':
        if y > F(1,2):
            return y + c*(1-y)
        if y < F(1,2):
            return y*(1-c)
    elif policy != 'none':
        raise ValueError('Unknown correction rule')
    return y


def report():
    print('Shift copy:', len(CLOSED.encode()), 'UTF-8 bytes with the host line hidden')
    print('Host:', [host(CLOSED+s) for s in ('\n'+HOSTS, '\n'+LEE_ONLY, '')])
    for label, replies in [('both willing', REPLIES[:1]), ('up to one refusal', REPLIES[:3]),
                           ('both can refuse', REPLIES)]:
        print('Successful codes with 1..4 labels,', label, counts(replies))
    for label, known, consent, book, delay in [
            ('Both keys', ('M0','A1'), REPLIES[1], None, 0),
            ('Lost A1', ('M0',None), REPLIES[1], None, 0),
            ('A1 check', ('M0',None), REPLIES[1], ('M0','A1'), 30),
            ('Late check', ('M0',None), REPLIES[1], ('M0','A1'), 60),
            ('No keys, two refusals', (None,None), REPLIES[3], ('M0','A1'), 30),
            ('One key, two refusals', ('M0',None), REPLIES[3], ('M0','A1'), 30)]:
        print(label)
        for outcome in dispatch(known,consent,book,delay):
            t = outcome.time
            time = 'OPEN' if t is None else f'14:{55+t//60:02}:{t%60:02}'
            print(' ', outcome.desk or 'no dispatch', time, outcome.record)
    print('Both desk codes, free-turn agreement unresolved',
          dispatch(('M0','A1'), (True,False), verified=(True,False)))
    for delay in (29, 30, 59, 60):
        for carry in (False, True):
            rates = []
            for replies in (REPLIES[:3], REPLIES[3:]):
                rates.append(sum(all(out.time is not None for out in dispatch(
                    (h[0] if carry else None, None), r, h, delay)) for h in HISTORIES for r in replies))
            print(f'{delay}s, M known={carry}: up to one refusal {rates[0]}/12, both {rates[1]}/4')
    print('One round from 1/5 at q=7/10, weight 2, c=3/10')
    for policy in ('reference','none','majority'):
        print(policy, copies(F(1,5), F(7,10), 2, F(3,10), policy))
    print('Five copies, q=4/5, no recovery: mean rounds until loss',
          round(float(loss_time(5,F(4,5))),4))


if __name__ == '__main__':
    report()
