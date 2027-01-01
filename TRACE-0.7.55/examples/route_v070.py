"""TRACE 0.7 r034. Finite examples only. Python 3.11+ standard library."""
from itertools import product
from fractions import Fraction as F

NAMES=('Kim','Rio')
WORLDS=((34,True),(34,False),(35,True),(35,False))
# Times in minutes past 18:00. Jin is already served at 32.
def reached(name,runner,radio,extra=0):
    if name not in (*NAMES,None) or runner not in (34,35) or extra<0:
        raise ValueError("outside this example")
    r={'Jin'}
    if name and runner+extra<={'Kim':34,'Rio':38}[name]:r.add(name)
    if radio and 'Rio' not in r:r.add('Rio')
    return frozenset(r)

def decide(signal,*,may_name,tie_rule,fallback=None):
    """At 18:33 only. Refusal and lost authority cannot be bypassed. No radio foresight."""
    if not may_name:return None
    if signal not in ('yes','no',None):raise ValueError("unknown signal")
    if fallback not in (*NAMES,None):raise ValueError("unknown fallback")
    if signal is None:return fallback
    if signal=='no':return 'Rio'
    if not tie_rule:return None
    return 'Kim'

def choices():
    scores={p:tuple(len(reached(p,*w)) for w in WORLDS) for p in NAMES}
    best=tuple(max(s) for s in zip(*scores.values()))
    winners=[{p for p in NAMES if scores[p][j]==target} for j,target in enumerate(best)]
    return scores,best,winners

def warrant(truths):
    s=set(truths)
    if not s:return 'review'
    return '?' if len(s)>1 else 'Y' if True in s else 'N'

def gaps(issued,expected):
    if len(issued)!=len(expected):raise ValueError("align the observation times")
    return ([i for i,(x,y) in enumerate(zip(issued,expected),1) if x is not None and x!=y],
            [i for i,x in enumerate(issued,1) if x is None])

def press(cutoff,confirmed,live,grant,companion_grant):
    # Jobs K (caption) and L (independent). Authority to stop is given.
    # Keep actual command, stop receipt and reissue distinct.
    method='K' if cutoff>=3 else 'BOTH' if cutoff>=2 else 'unreachable'
    held=({'K'} if method=='K' else {'K','L'} if method=='BOTH' else set())
    if not confirmed:return method,None,set()
    restore={j for j in held if (live=='Y' and grant if j=='K' else companion_grant)}
    return method,held,restore

def check():
    scores,best,sets=choices()
    assert scores=={'Kim':(3,2,2,1),'Rio':(2,2,2,2)}
    assert best==(3,2,2,2)
    assert not set.intersection(*sets)
    assert sets==[{'Kim'},set(NAMES),set(NAMES),{'Rio'}]
    assert reached('Kim',34,False)^reached('Rio',34,False)==set(NAMES)
    assert reached('Kim',34,False)-reached('Rio',34,False)=={'Kim'}
    assert reached('Rio',34,False)-reached('Kim',34,False)=={'Rio'}
    # Check every binary observation on four rows, up to swapping the two labels.
    cuts=[]
    for obs in product((0,1),repeat=4):
        parts=[[j for j,y in enumerate(obs) if y==u] for u in set(obs)]
        compatible=all(set.intersection(*(sets[j] for j in p)) for p in parts)
        assert compatible==(obs[0]!=obs[3])
        if compatible:cuts.append(obs)
    assert len(cuts)==8 and (1,1,0,0) in cuts
    plan=[decide('yes' if time==34 else 'no',may_name=True,tie_rule=True) for time,_ in WORLDS]
    assert plan==['Kim','Kim','Rio','Rio']
    assert tuple(len(reached(p,*w)) for p,w in zip(plan,WORLDS))==best
    assert 44-10-1==33 and 44-10-2==32
    assert reached(plan[0],34,True,extra=1)=={'Jin','Rio'}
    assert reached('Kim',34,True)=={'Jin','Kim','Rio'}
    assert decide(None,may_name=True,tie_rule=True) is None
    assert decide('yes',may_name=True,tie_rule=False) is None
    assert decide(None,may_name=True,tie_rule=True,fallback='Rio')=='Rio'
    assert all(decide(x,may_name=False,tie_rule=True,fallback='Rio') is None for x in ('yes','no',None))
    assert warrant([])=='review'
    assert gaps('NN','YN')==([1],[])
    assert gaps(['Y',None,'Y'],'Y?Y')==([],[2])
    assert gaps('YYY','Y?Y')==([2],[]) and gaps('Y?Y','Y?Y')==([],[])
    bounded=[F(20,a) for a in range(100,131)]
    assert warrant(f==F(1,5) for f in bounded)=='?'
    assert warrant(f>F(1,4) for f in bounded)=='N'
    assert warrant(f==F(1,20) for f in bounded)=='N'
    assert warrant(F(20,a)==F(1,20) for a in [20,400])=='?'
    assert F(20,120)==F(1,6) and F(20,100)==F(1,5)
    count=0
    for t,receipt,live,permission,other in product([1,2,3],[False,True],'YN?',[False,True],[False,True]):
        command,stopped,again=press(t,receipt,live,permission,other)
        assert command=={1:'unreachable',2:'BOTH',3:'K'}[t]
        assert (stopped is None)==(not receipt)
        assert ('K' in again)==(receipt and t>=2 and live=='Y' and permission)
        assert ('L' in again)==(receipt and t==2 and other)
        assert again<=(stopped or set())
        count+=1
    assert count==72
    print("Counts",scores,"Deferred with permission",best)
    print("PASS 16 binary maps, 8 attain all four best counts. No constant choice can.")
    print("PASS setup, timing, authority, tie, missing reply, issue history and 72 press cases.")
    print("Stipulated limits. No recipient or human outcome follows.")

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    check()
