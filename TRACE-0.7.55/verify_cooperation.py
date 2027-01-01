"""Earlier review 14 and r048. Check synthetic claims, independent of the text renderer."""
from itertools import combinations,product,permutations
from pathlib import Path
import re
src=Path(__file__).resolve().parent
book=(src/'TRACE-0.7.55.md').read_text()
assert __debug__
rows=re.findall(r'^\| (Ada|Ben|Cleo) \| ([0-9, ]+) \| ([0-9, ]+) \| ([0-9, ]+) \|',book,re.M)
assert len(rows)==3
def cells(s):return set(map(int,s.strip().split(', ')))
N=[(cells(a),cells(b)) for i,a,b,c in rows]
H=set(range(1,6))
for (_,a,b,c) in rows:assert cells(a)&cells(b)==cells(c)
def subs(items):
    for n in range(len(items)+1):
        for s in combinations(items,n):yield set(s)
def guaranteed(D,A):
    for ans in product((0,1),repeat=3):
        links=[u&v if i in D else (u,v)[ans[i]] for i,(u,v) in enumerate(A)]
        for loss in range(6):
            if not any(all(x in L for x,L in zip(choice,links)) for choice in permutations(H-{loss},3)):return False
    return True
def cut(D,A):
    for T in subs(H):
        B={i for i,(u,v) in enumerate(A) if u<=T or v<=T}
        C={i for i,(u,v) in enumerate(A) if u&v<=T}
        if len(B)+len(D&(C-B))>max(0,len(T)-1):return False
    return True
def verify(A):
    good=set()
    for D in subs(range(3)):
        v=guaranteed(D,A)
        assert v==cut(D,A)
        if v:good.add(tuple(sorted(D)))
    return good
assert verify(N)=={(),(0,),(1,),(2,),(1,2)}
repairs=[]
for i,j in product(range(3),range(2)):
    for h in H-N[i][j]:
        N[i][j].add(h)
        if (0,1,2) in verify(N):repairs.append((i,j,h))
        N[i][j].remove(h)
assert set(repairs)=={(0,0,4),(0,1,3),(1,1,3)}
print('PASS 8 named sets on 13 versions of the table. Three sufficient one-skill repairs.')
def signal(i,j):
    if j<50:return 0
    if i>=50:return 1
    return int((j-50-i)%50>=25)
for i,j in combinations(range(100),2):
    g=signal(i,j)
    asked=set(range(g*50,g*50+50))
    assert asked&{i,j}
    for refusal in asked&{i,j}:
        extra={k for k in set(range(100))-asked if signal(*sorted([refusal,k]))==g}
        assert len(asked|extra)==75 and ((asked|extra)-{refusal})&{i,j}
print('PASS 4,950 shortlists. Relevant single refusals covered within 75 approaches.')
# Enumerate one town's transitions. Test the sustainable average from full capacity by checking every step.
for K,b,d in product(range(1,26),range(2,7),range(1,9)):
    R=K-(K+b-1)//b-d
    viable=set()
    for n in range(d,K+1):
        for w in range(n-d+1):
            x=n-d-w
            for m in range(min(b*w,K)+1):
                assert x+m-n<=R
                if m==n:viable.add(n)
    assert viable==set(range((b*d+b-2)//(b-1),K+1))
    assert (K in viable)==(R>=0)
print('PASS 1,000 local parameter combinations. Renewal threshold and one-step bound.')
for a,b in product(range(3,8),repeat=2):
    for w,v in product(range(a-2),range(b-2)):
        x=a+b-6-w-v
        for s in (0,1):
            if s>2*w:continue
            M=min(7,2*w-s)+min(7,2*v+s)
            assert x+M-a-b<=s
for N,s in product((13,14),(0,1)):
    assert N-13+(13+s)-N==s
assert [min(7,2*(n-3)) for n in (5,4)]==[4,2]
print('PASS two towns, interrupted visit, collapse and restoration.')
def orders(role,send,e,w):
    return (role=='lead' and e<=43200,role in ('lead','coordinator') and send<43200 and w<=43800)
assert orders('coordinator',43140,43200,43800)==(False,True)
assert orders('lead',43200,43200,43200)==(True,False)
assert orders('lead',43140,43201,43801)==(False,False)
print('PASS separate sender and receipt boundaries in the loom example.')
