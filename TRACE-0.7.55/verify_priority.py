"""Invented queue only. Check exact outcomes under explicit, contestable priorities.
No live action. Python 3.11+, standard library, assertions on.
"""
from itertools import product
from collections import Counter
import sys
assert __debug__
# Two willing people already at the gate, A before B. P has a stipulated priority.
# Slots 1..d, at most one completion each, no change after the list is locked.
# c is certified additional capacity. h makes an agreed, timely, independent escort
# possible. If used, it shortens P's trip by one slot, never below slot 1.
def feasible(c,d,r,h):
    for use in range(h+1):
        for slots in product('-PAB',repeat=d):
            filled=''.join(slots).replace('-','')
            if len(filled)>c or len(set(filled))!=len(filled):continue
            if 'P' in slots and slots.index('P')+1<max(1,r-use):continue
            yield use,''.join(slots)
def rank(plan):
    use,s=plan
    return ('P' in s,len(s.replace('-','')),'A' in s,-use)
def carried(s):return ''.join(k for k in 'PAB' if k in s) or '-'
def policy(c,d,r,h,kind='priority',issuer='desk'):
    # A title alone changes neither the observed circumstances nor the mandate.
    room=min(c,d)
    assist=bool(h and r==d+1 and kind!='as_seen')
    reserve=r-assist<=d
    if kind=='first_here':reserve=False
    other=0 if kind=='only' else room-int(reserve)
    taken=('P' if reserve else '')+'AB'[:other]
    return taken or '-'
def trial():
    loss=Counter()
    for w in product((1,2),(1,2),(1,2,3),(0,1)):
        c,d,r,h=w
        opts=list(feasible(*w))
        best=max(map(rank,opts))
        winners={carried(s) for u,s in opts if rank((u,s))==best}
        assert winners=={policy(*w)}
        assert len({policy(*w,issuer=name) for name in ['desk','director','AI']})==1
        for kind in ('priority','first_here','only','as_seen'):
            s=policy(*w,kind)
            assert any(carried(x)==s for u,x in opts)
            loss[kind,'miss']+=int(best[0] and 'P' not in s)
            loss[kind,'empty']+=best[1]-len(s.replace('-',''))
            if '--rows' in sys.argv:
                print(*w,kind,s,'priority_missed',int(best[0] and 'P' not in s),'unused',best[1]-len(s.replace('-','')))
        if r>d and best[0]:loss['access']+=1
    print('24 settings. Reachable priority misses and avoidably unused safe places')
    for k in ('priority','first_here','only','as_seen'):
        print(k,loss[k,'miss'],loss[k,'empty'])
    print('Access changed by a feasible escort:',loss['access'])
    assert (loss["first_here","miss"],loss["first_here","empty"])==(16,0)
    assert (loss["only","miss"],loss["only","empty"])==(0,14)
    assert loss["access"]==4
    assert (loss['priority','miss'],loss['priority','empty'])==(0,0)
    assert (loss['as_seen','miss'],loss['as_seen','empty'])==(4,0)
    assert policy(2,2,3,0)=='AB' and policy(2,2,2,0)=='PA'
    assert policy(2,2,3,1)=='PA' and policy(1,2,2,0)=='P'
    # Replacing P with B at the limit preserves occupancy but loses P.
    assert policy(2,2,2,0,'first_here')=='AB'
    # With one slot left, an extra passenger is infeasible under either limit.
    assert all(carried(s)!='PA' for c,d in [(1,2),(2,1)] for _,s in feasible(c,d,1,0))
    return loss
def frontier():
    # One passenger already aboard, one safe place remains. P arrives
    # in time in E only. A can board in either world with a timely assignment.
    # Loss vector = priority missed in E, unused place in L.
    def score(pair):
        e,l=pair
        return (int(e!='P'),int(l!='A'))
    # Commit to P, A or neither early, or route after the observation.
    # A late change is ignored. No agreement to wait means A leaves unless
    # assigned early. A late P cannot board even with a reserved place.
    for observed,action_reaches,can_wait in product([False,True],repeat=3):
        outcomes=set()
        for initial,if_early,if_late in product('PA-',repeat=3):
            if not observed and if_early!=if_late:continue
            def finish(world):
                update=if_early if world=='E' else if_late
                selection=update if action_reaches else initial
                if selection=='P' and world=='L':return '-'
                if selection=='A' and initial!='A' and not can_wait:return '-'
                return selection
            # An early assignment is binding. Only an unresolved place may
            # be reallocated on a report, with both claimants still available.
            if initial!='-' and (initial!=if_early or initial!=if_late):continue
            outcomes.add(score((finish('E'),finish('L'))))
        can_split=observed and action_reaches and can_wait
        assert ((0,0) in outcomes)==can_split
        assert min(sum(x) for x in outcomes)==(0 if can_split else 1)
    print('Eight information/action/standby settings. Only all three allow loss (0,0).')
    # Separate appeal fixture. A is guaranteed, B has agreed to wait. P is
    # absent beyond the deadline. A provisional AI veto freezes the spare
    # place. Log a genuine correction independently from its effect.
    for review in (1,2,None):
        findings=review is not None
        effective=bool(findings and review+1<=2)
        aboard=('A','B') if effective else ('A',)
        print('AI hold. Review',review,'correction',findings,'aboard',aboard)
        assert ('B' in aboard)==(review==1)
def powers():
    # An authenticated instruction is challengeable. A warning can arrive
    # from anyone. Independent recheck establishes the facts in this fixture.
    # Ordinary delegated list is PA. An attempted exception substitutes B.
    # Read-only reviewers cannot change a manifest, even for a good reason.
    for issuer,can_hold,can_correct,proof,requested in product(
            ('director','assistant','AI'),(0,1),(0,1),('confirmed','refuted','unknown'),('PA','AB')):
        merits={'confirmed':'PA','refuted':'AB','unknown':None}[proof]
        disputed=merits!=requested
        # A human operator is assumed available for a timely referral here.
        if not disputed:action='support'
        elif merits and can_correct:action='correct'
        elif can_hold:action='refer and bound the hold on one place'
        else:action='refer only'
        assert 'A' in requested and (not merits or 'A' in merits)
        if action=='correct':assert can_correct and merits
        if 'hold' in action:assert can_hold
        if not can_hold and not can_correct and disputed:assert action=='refer only'
        if requested=='AB' and proof=='confirmed':assert action!='support'
        if requested=='PA' and proof=='refuted':assert action!='support'
    print('72 scope and evidence rows. Illustrative decision branches, not outcome data.')
if __name__=='__main__':
    trial();frontier();powers()

def scarce():
    # Reconstruct Build's shared-helper case independently with assignment
    # strings per helper. Ignore permutations and duplicated assignments.
    totals=Counter()
    best={}
    for route,helpers,finish in product(('away','self','help'),(1,2),(2,3)):
        acts={frozenset(x)-{'.'} for x in product('.PN',repeat=helpers)}
        totals['allocations']+=len(acts)
        result={}
        for a in acts:
            manifest=set('S')
            if route=='self' or (route=='help' and 'P' in a):manifest.add('P')
            if 'N' in a:
                manifest.add('N')
                if finish>2:manifest.clear()
            result[a]=manifest
        def rank(m):return tuple(c in m for c in 'SPN')
        target=max(result.values(),key=rank)
        best[route,helpers,finish]={a for a in acts if result[a]==target}
        for rule in ('only','always','seat','route'):
            wants_P=route=='help'
            wants_N=(rule=='always' or (rule!='only' and finish<=2))
            if wants_P and wants_N and helpers==1:
                if rule=='route':wants_N=False
                else:wants_P=False
            a=frozenset('P'*wants_P+'N'*wants_N)
            m=result[a]
            if 'S' not in m:totals[rule,'late']+=1
            elif 'P' in target-m:totals[rule,'priority']+=1
            elif 'N' in target-m:totals[rule,'unused']+=1
            else:assert m==target
    print('Shared helpers, 12 settings',dict(totals))
    assert totals=={'allocations':42,('only','unused'):5,('always','late'):6,
                    ('always','priority'):1,('seat','priority'):1}
    assert best['help',1,2]=={frozenset('P')}
    assert best['away',1,2]=={frozenset('N')}
    assert best['help',2,2]=={frozenset('PN')}
    assert frozenset('N') in best['self',1,2]
if __name__=='__main__':scarce()
