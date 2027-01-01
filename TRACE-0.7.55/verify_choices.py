"""Reconstruct the new synthetic cases in TRACE 0.7.55. Python 3.11+, no dependencies."""
import re,itertools as it
from pathlib import Path
from collections import Counter,defaultdict
assert __debug__
text=Path(__file__).with_name('TRACE-0.7.55.md').read_text(encoding='utf8')
rows=re.findall('^    (?:choice|first) +([01 ]+)$',text,re.M)
a,b=[r.split() for r in rows[-2:]]
assert a[9][0]=='0'
a[9]='1'+a[9][1:]
names='ABCDEFGHIJKL'
w={p:{i+1 for i,x in enumerate(v) if x=='1'} for p,v in zip(names,a)}
possible={(p,i) for p in names for i in w[p]}
missing={(p,i) for p,i in possible if b[i-1][names.index(p)]=='0'}
def rota(seq):return dict(zip(names,seq))
def enumerate_plans(r={},extra=frozenset()):
 if len(r)==12:
  yield r,extra
  return
 p=names[len(r)]
 for j in sorted(w[p]-set(r.values())):
  e=extra|(missing&{(p,j)})
  if len(e)<=2:yield from enumerate_plans(dict(r,**{p:j}),e)
plans=list(enumerate_plans())
starts=[r for r,e in plans if not e]
def moves(r,u):return frozenset(p for p in names if r[p]!=u[p])
def changes(r,link=None):
 return [moves(r,u) for u,e in plans if len(e-{link})<=1]
def cover(r):
 sets=changes(r)
 assert frozenset.intersection(*(m for m in sets if 'F' in m))-{'F'}
 return len(set.union(set(),*(set(s)for s in sets if len(s)==2)))
team=rota([3,11,12,10,8,2,9,7,6,1,4,5])
assert team in starts and len(starts)==16 and cover(team)==7
u,=[r for r in starts if cover(r)==12]
assert u==rota([4,12,7,10,3,2,8,11,6,1,9,5])
assert all(frozenset(pair)in changes(u)for pair in 'AH BJ CD EG FK IL'.split())
repairs=[m for m in changes(team)if 'J' in m]
assert len(repairs)==90 and min(map(len,repairs))==3 and sum(len(m)==3 for m in repairs)==1
def fail(link):
 ms=changes(u,link)
 return ({p+q for p,q in it.permutations(names,2) if not any(len(m)<=3 and p in m and q not in m for m in ms)},
         {p+q for p,q in it.combinations(names,2) if not any(p in m and q in m for m in ms)})
assert fail(None)==({'FK'},{'FI','FJ','FL'})
assert all('K'in m for m in changes(u) if 'F'in m)
assert fail(('G',2))==(set(),{'FJ','FL'})
assert {l for l in missing if fail(l)==(set(),set())}=={('F',3),('F',8)}
assert (dict(u,A=1,F=8,G=9,J=4,K=2),{('F',8),('J',4)}) in plans
print('PASS H2 extracted from the first table. 16 starts, 90 repairs, both tests, all',len(missing),'standing additions.')
def begin(order,a,b):
 seq=[v for v in order if v in (a,b)]
 if not (a in seq and b in seq):return False
 seq=seq[max(seq.index(a),seq.index(b)):]
 return sum(i==0 or v!=seq[i-1] for i,v in enumerate(seq))>=4
for n in range(2,21):
 for k in range(n):
  r=list(range(n))*2+list(range(k))
  count=lambda r:sum(begin(r,a,b)for a,b in it.combinations(range(n),2))
  assert count(r)==n*(n-1)//2-(n-k)*(n-k-1)//2
  if n<=3:assert max(count(order) for order in it.product(range(n),repeat=len(r))if min(Counter(order)[p]for p in range(n))>=2)==count(r)
for g,t,v in it.product(range(10),range(1,10),range(1,10)):
 assert bool(set(range(t))&set(range(g,g+v)))==(t>g)
print('PASS fixed diaries for 2 through 20, exhaustive through 3. Half-open unpaid intervals including ties.')
# Rebuild both four-signal designs. Check the view of the producer, including all
# first refusals outside the chosen pair and every allowed presenter.
people=range(100)
labels=[l for k,num in [(1,4),(2,14)] for l in it.combinations(range(4),k) for _ in range(num)]
def broadcasts(mode):
 batches=defaultdict(set)
 assign=defaultdict(list)
 flags={}
 for i,j in it.combinations(people,2):
  if mode=='late':
   f= (i//50,0) if i//50==j//50 else (int((j-i)%50>=25),int((j-i)%25>=13))
   flags[i,j]=f
   batches[f]=set(range(50*f[0],50*f[0]+50))
   continue
  if mode=='one':
   ls=[(0,1),(0,2),(0,3),(1,2,3),(1,2,3)]
   f=min(set(ls[i//20])&set(ls[j//20]))
   flags[i,j]=f
   batches[f]={p for p in people if f in ls[p//20]}
   continue
  x,y=labels[i],labels[j]
  if set(x)&set(y):flags[i,j]=min(set(x)&set(y))
  elif len(x)!=len(y):assign[j].append(i)
  else:
   size=4 if i<16 else 14
   take=(j-i)%size<size//2
   if mode=='blocks' and size==14:take=((i-16)//7)%2==((j-16)//7)%2
   if take:assign[i].append(j)
   else:assign[j].append(i)
 for p,partners in assign.items():
  for k,q in enumerate(sorted(partners)):
   index=k%len(labels[p])
   if mode=='blocks' and p>=16:index=((p-16)//7)%2 if q>=16 else 1-((p-16)//7)%2
   flags[tuple(sorted((p,q)))]=labels[p][index]
 if assign:
  for f in range(4):batches[f]={p for p in people if f in labels[p]}
 assert len(flags)==4950
 backup=defaultdict(set)
 for pair,f in flags.items():
  inside=set(pair)&batches[f]
  assert inside
  if len(inside)==1:backup[f,min(inside)].update(set(pair)-inside)
 worst=0
 hist=0
 views=defaultdict(set)
 for pair,f in flags.items():
  B=batches[f]
  for r in [None,*B]:
   hist+=1
   offered=B|backup[f,r]
   worst=max(worst,len(offered))
   candidates=(offered&set(pair))-{r}
   assert candidates
   for p in candidates:views[pair,f,p].add(r)
 count=Counter(len(rs)for rs in views.values() if None not in rs)
 pairs={pair for (pair,f,p),rs in views.items() if None not in rs}
 if mode=='alternate':assert views[(45,58),1,45]=={58} and count[1]==24
 if mode=='blocks':assert count=={7:588,16:768}
 print(mode,worst,hist,len(pairs),min(count,default=0))
 return worst,hist,len(pairs),min(count,default=0)
assert broadcasts('alternate')==(54,232650,1356,1)
assert broadcasts('blocks')==(54,232650,1356,7)
assert broadcasts('late')==(63,252450,2500,12)
assert broadcasts('one')==(60,301950,0,0)
print('PASS all pairs and feasible on-air views for four designs.')
