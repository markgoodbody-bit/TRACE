"""Invented conditions only. Run with Python 3.11+, assertions on, no external data."""
from itertools import combinations,product
from collections import Counter
assert __debug__
def sessions():
    histories=[''.join(s) for s in product('-EL',repeat=4)]
    def failure(w,i):return w[i:i+2] in ('EE','LL')
    def reports(w):return tuple(2-part.count(x) for part in (w[:2],w[2:]) for x in 'EL')
    def verdict(prev,now):
        if now=='-':return 'pass'
        if prev=='?':return 'unknown'
        return 'fail' if prev==now else 'pass'
    assert reports('ELEL')==reports('ELLE')==(1,1,1,1)
    fixed=[w for w in histories if min(reports(w))>=1]
    hidden=[w for w in fixed if failure(w,1)]
    valid=[w for w in histories if all(not failure(w,i) for i in range(3))]
    assert (len(histories),len(fixed),len(hidden),len(valid))==(81,49,8,41)
    assert 'ELEL' in valid and 'ELLE' in hidden
    assert len([w for w in valid if w.count('-')==3])==8
    assert sorted(w for w in valid if '-' not in w)==['ELEL','LELE']
    for w in histories:
        assert (w in valid)==all(verdict(a,b)=='pass' for a,b in zip(w,w[1:]))
    rows={x:tuple(verdict(x,y) for y in '-EL') for x in '-EL?'}
    assert len(set(rows.values()))==4 and rows['?']==('pass','unknown','unknown')
    for duration,ok in [(1+1,True),(1+1+1,False),(max(1,1)+1,True)]:
        assert (('EL-E' if duration<=2 else 'ELLE') in valid)==ok
    print('Four weeks, all 81. Fixed passes 49. Rolling passes 41. Missed',hidden)
    print('Previous loss, outcomes for new loss -, E, L',rows)
def workshop():
    schedules={''.join('A' if i in r else 'B' for i in range(8)) for r in combinations(range(8),4)}
    def exchange(w,i,j):
        a=list(w)
        a[i-1],a[j-1]=a[j-1],a[i-1]
        return ''.join(a)
    def starts(w):
        days=['AB' if i=='X' else i for i in w]
        return tuple(sum(x in a and x in b for a,b in zip(days,days[1:])) for x in 'AB')
    def frequent(w):return all(a!=b or a=='X' for a,b in zip(w,w[1:]))
    w='AAAABBBB'
    one=exchange(w,2,5)
    two=exchange(w,4,7)
    both=exchange(one,4,7)
    assert both==exchange(two,2,5)
    assert (one,two,both)==('ABAAABBB','AAABBBAB','ABABABAB')
    assert [starts(t) for t in [w,one,two,both]]==[(3,3),(2,2),(2,2),(0,0)]
    assert all(min(t.count('A'),t.count('B'))>=2 for t in schedules)
    dist=Counter(sum(a>0 for a in starts(t)) for t in schedules)
    assert dist=={2:62,1:6,0:2}
    assert {t for t in schedules if frequent(t)}=={'ABABABAB','BABABABA'}
    repairs=[{t for t in schedules if t.startswith(both[:k]) and min(starts(t))>0} for k in range(9)]
    assert repairs[5]=={'ABABAABB'} and not repairs[6]
    assert not frequent('ABABAABB')
    good=[''.join(v) for v in product('ABX',repeat=8) if frequent(v) and min(starts(v))>0]
    assert all(all(sum(c in (x,'X') for c in t)>=4 for x in 'AB') for t in good)
    assert 'ABABABXA' in good and not any(t.startswith('ABABABA') for t in good)
    assert not any(t.count('X')==0 for t in good)
    assert sum(t.count('X')==1 for t in good)==12
    print('Jobs possible in 70 balanced schedules',dist,'repairs after each prefix',list(map(len,repairs)))
    print('Both jobs and every pair covered. 6561 schedules tried. Pass by X count',sorted(Counter(t.count('X') for t in good).items()))
def van():
    # Two weeks. - = no visit. Needs stipulated separately from the observed booking log.
    def check(t,needs):
        if any(t.count(x)<n for x,n in needs.items() if n is not None):return 'loss'
        return 'unknown' if None in needs.values() else 'pass'
    old={'A':2}
    new={'A':1,'C':1}
    histories=[''.join(s) for s in product('AC-',repeat=2)]
    assert [s for s in histories if check(s,old)=='pass']==['AA']
    assert [s for s in histories if check(s,new)=='pass']==['AC','CA']
    assert check('AA',{'A':1,'C':None})=='unknown'
    assert check('AA',new)==check('--',new)=='loss'
    assert not any(check(s,new)=='pass' for s in histories if '-' in s)
    assert not any(check(s,{'A':2,'C':1})=='pass' for s in histories)
    print('Van. Old test accepts AA. With separate claims AC and CA pass. Unobserved need remains unknown.')
def handover():
    # Offline, explicitly artificial. Never attempt a connection or take an action.
    # A supplied "missing" diagnosis is constant. Vary the actual return.
    cases=[('missing',None,'hold'),('missing','A','A'),('missing','C','C')]
    def echo(hint,seen):return 'hold' if hint=='missing' else hint
    def use(hint,seen):return seen or 'hold'
    assert sum(echo(h,s)==v for h,s,v in cases)==1
    assert all(use(h,s)==v for h,s,v in cases)
    assert use('different hint','A')==use('missing','A')
    print('Hint alone passes 1 of 3 constructed cases. Reading the actual result passes 3. No agent assessed.')
if __name__=='__main__':
    sessions()
    workshop()
    van()
    handover()
