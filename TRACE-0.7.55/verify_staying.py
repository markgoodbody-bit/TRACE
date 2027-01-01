"""Replay the nine remaining learners. Python 3.11 or later, standard library."""
from itertools import combinations
from collections import Counter
from itertools import permutations
from pathlib import Path
import re
t=Path(__file__).with_name('TRACE-0.7.55.md').read_text(encoding='utf-8')
a='ABCDEFGHIJKL'
c,s=[x.split() for x in re.findall(r'^    (?:choice|first) +([01 ]+)$',t,re.M)[-2:]]
want={p:{i for i,b in enumerate(row,1) if b=='1'} for p,row in zip(a,c)}
want['J'].add(1) # hypothetical original table before J’s change
missing={(p,i) for p in a for i in want[p] if s[i-1][a.index(p)]=='0'}
bound={'F':8,'G':2,'K':9}
standing={('F',8),('G',2)}
start=dict(zip(a,(4,12,7,10,3,8,2,11,6,1,9,5)))
free=[p for p in a if p not in bound]
assert len(missing-standing)==34
plans=[]
for seats in permutations(sorted(set(start.values())-set(bound.values()))):
 u=dict(zip(free,seats))|bound
 if all(v in want[k] for k,v in u.items()):
  moved={p for p in free if u[p]!=start[p]}
  gaps=(set(u.items())&missing)-standing
  plans.append((moved,gaps,u))
assert __debug__ and len(plans)==1320
# Collapse equal movement sets only after testing each support set.
order=[''.join(q) for q in permutations(free,2)]
masks={frozenset(m):sum(1<<i for i,(x,y) in enumerate(order) if x in m and y not in m) for m,e,u in plans}
all_pairs=(1<<72)-1
def audit(extra=()):
 q=[(m,e-set(extra),u) for m,e,u in plans if len(e-set(extra))<=1]
 sol={k:[(len(m),u,e) for m,e,u in q if k[0] in m and k[1] not in m] for k in order}
 print('Added',extra,'full rotas',len(q))
 assert len(q)==(39 if extra else 25)
 assert set(''.join(sorted(m)) for m,e,u in q if len(m)==2)==set('AE AH AJ BJ CD CH CL IL'.split())
 best={k:min((n for n,u,e in v),default=None) for k,v in sol.items()}
 print('minimum moves',Counter(best.values()))
 assert Counter(best.values())==({2:68,3:3,5:1} if extra else {2:68,3:2,None:2})
 assert {k for k in best if not best[k]}==(set() if extra else {'EA','IL'})
 if extra:
  assert len(sol['EA'])==1 and all(u['C']==10 and u['D']!=10 for k in ['EA','IL'] for n,u,e in sol[k])
audit()
audit([('C',10)])
def cells(s):return {(x[0],int(x[1:])) for x in s.split()}
def witness(extra,pair,changes,visitor):
 u=start|dict(cells(changes))
 assert u[pair[0]]!=start[pair[0]] and u[pair[1]]==start[pair[1]]
 e,=[e for m,e,v in plans if v==u]
 assert e-cells(extra)==cells(visitor)
witness('','BJ','B11 C12 H7','')
witness('','DC','D6 I5 L10','I5')
witness('C10','EA','B11 C10 D3 E12 H7','E12')
witness('C10','IL','C10 D6 I7','I7')
witness('A6 B5','EA','B5 D3 E12 L10','E12')
witness('A6 B5','IL','A6 I1 J4','J4')
witness('A6 B5 E12','EA','B5 E12 L3','L3')
witness('A6 B5 E12','IL','A6 I1 J4','J4')
assert {tuple(sorted(m)) for m,e,u in plans if 'E' in m and len(m)==2}=={('A','E')}
# For each finish, catalogue all minimal sets of extra standing support that
# suffice with one visitor. A larger budget may use any subset of its links.
from collections import defaultdict
need=defaultdict(lambda:[0]*10)
for m,e,u in plans:
 for r in combinations(sorted(e),max(0,len(e)-1)):
  need[r][len(m)]|=masks[frozenset(m)]
def worst(extra):
 rows=[need[r] for n in range(len(extra)+1) for r in combinations(sorted(extra),n)]
 covered=0
 for b in range(2,10):
  for row in rows:covered|=row[b]
  if covered==all_pairs:return b
 return None
links=sorted(missing-standing)
for n in range(1,4):
 results={s:worst(s) for s in combinations(links,n)}
 counts=Counter(results.values())
 print(n,'new links',len(results),'sets. Worst movement count (None = some impossible)',counts)
 assert len(results)==[34,561,5984][n-1]
 assert min(v for v in counts if v is not None)==6-n
 if n==1:assert [s for s in results if results[s]]==[(('C',10),)]
 if n==2:assert counts[4]==28
 if n==3:assert counts[3]==36
assert worst(cells('A6 B5'))==4 and worst(cells('A6 B5 E12'))==3
print('PASS. Different plans, one visitor, no measured real-world burdens.')
witness('C10 B5','EA','B5 D3 E12 L10','E12')
# A second view of the observed reading errors. Restore the first columns for
# the pre-commitment experiment only. No previously promised ticket applies.
r=dict(start,F=2,G=8)
def complete(i=0,v=(),gaps=0):
 if i==len(a):
  yield v
  return
 for j in want[a[i]]:
  k=gaps+int((a[i],j) in missing)
  if j not in v and k<=1:yield from complete(i+1,v+(j,),k)
pool=[(dict(zip(a,v)),{k for k,j in zip(a,v) if r[k]!=j}) for v in complete()]
assert len(pool)==258
for withdrawn in [False,True]:
 routes=[(u,m) for u,m in pool if not withdrawn or 'J' in m]
 counts=[0]*3
 for x,y in permutations(a,2):
  stay={u[x] for u,m in routes if x in m and y not in m and len(m)<=3}
  move={u[x] for u,m in routes if x in m and y in m}
  counts[0]+=bool(stay)
  counts[1]+=bool(stay and move)
  counts[2]+=bool(stay&move)
 assert counts==([58,52,51] if withdrawn else [131,125,121])
 print('J1 withdrawn in finishes',withdrawn,'stay, both separately, early',counts)

# A cheaper route for one request, and the consequences of keeping C in place.
def minimum(extra,pair,stay=''):
 return min((len(m) for m,e,u in plans if pair[0] in m and not m.intersection(pair[1]+stay) and len(e-cells(extra))<=1),default=None)
witness('B5','EA','B5 D3 E12 L10','E12')
witness('C10 B5 E12','EA','B5 E12 L3','L3')
assert minimum('B5','EA','C')==4 and minimum('B5','IL') is None
assert [k for k in order if minimum('C10',k)>3]==['EA']
for n,extra in enumerate(('C10','C10 B5','C10 B5 E12'),1):
 assert worst(cells(extra))==6-n
 assert minimum(extra,'EA','C')==[None,4,3][n-1]
 assert minimum(extra,'IL','C') is None
 witness(extra,'IL','C10 D6 I7','I7')
for extra in ('A6 B5','A6 B5 E12'):
 assert minimum(extra,'IL','C')==3 and minimum(extra,'EA','C')==6-len(cells(extra))
for fix,n,count in [('C10',2,4),('C10',3,6),('C10 B5',3,2)]:
 assert sum(cells(fix)<=set(p) and worst(p)==6-n for p in combinations(links,n))==count
print('Verified staged choices, separate requests, C staying, alternative supports and optimal extensions.')
