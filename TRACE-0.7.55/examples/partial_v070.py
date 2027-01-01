"""TRACE 0.7 r033. Stipulated workshop, archive and fixed-list calculations.
Python 3.11+. No outside access. Times count minutes from 16:00.
"""
from itertools import product
from math import prod
if not __debug__: raise SystemExit("Enable assertions.")
COLOURS=tuple(product((0,1),repeat=2))
def send(order,pair):
    i,n=pair
    return {'I':(i,n),'N':(n,i),'D':(i^n,i)}[order]
def recover(order,first):
    if order not in ('I','N','D') or len(first)>2 or any(x not in (0,1) for x in first):
        raise ValueError('Recover the order or the message.')
    return [h for h in COLOURS if send(order,h)[:len(first)]==first]
def resolve(candidates):
    if not candidates:raise ValueError('Inconsistent. Reopen premises.')
    return tuple(v[0] if len(set(v))==1 else None for v in zip(*candidates))
def workshop(order,pair,received,deadlines,whole=False):
    assert received in range(3) and pair in COLOURS
    word=send(order,pair)
    ready=[None,None]
    for t in range(1,received+1):
        if whole and t<2:continue
        known=resolve(recover(order,word[:t]))
        for j,value in enumerate(known):
            if value is not None and ready[j] is None:
                assert value==pair[j]
                ready[j]=t+1
    return tuple('unknown' if t is None else 'late' if t>limit else 'fits'
                 for t,limit in zip(ready,deadlines))
def grounds(different=True,own=None,menu=(0,1),blue=True):
    # Rebuild from retained facts, including alternatives previously removed.
    h=[(i,n) for i,n in product((0,1),menu) if (i==0 or not blue)
       and (not different or i!=n) and (own is None or n==own)]
    return resolve(h)
def width(n):
    assert n>0
    return (n-1).bit_length()
def bird(order):
    options={'AA':'AGR','RR':'AR','RA':'A','AR':'R','GR':'R','GA':'A','GG':'G','AG':'G'}
    xs=[options[x] for x in order]
    assert len(xs)==12 and sorted(map(len,xs))==[1]*6+[2]*2+[3]*4
    lists=[''.join(row) for row in product(*xs)]
    k=order.index('AA')
    omit=lambda r:r[:k]+r[k+1:]
    eleven=sorted({omit(r) for r in lists})
    assert len(eleven)==108 and len(lists)==324
    assert sum(width(len(v)) for v in xs)==10
    assert width(324)==9 and width(108)==7 and width(162)==8 and 64*3<324
    for mode in ('ordinary','reserve'):
        table={}
        for i,row in enumerate(lists):
            code=(format(i,'09b') if mode=='ordinary' else
                  format(eleven.index(omit(row)),'07b')+{'A':'00','G':'10','R':'11'}[row[k]])
            assert code not in table
            table[code]=row
        for bits in (7,8,9):
            groups={}
            for msg,v in table.items():groups.setdefault(msg[:bits],[]).append(v)
            for prefix,group in groups.items():
                answers=resolve(group)
                pending=[j for j,x in enumerate(answers) if x is None]
                if bits==9:assert not pending and len(group)==1
                if mode=='reserve':
                    assert pending==([k] if bits==7 or bits==8 and prefix[-1]=='1' else [])
                    assert all(int(prefix[:7],2)<108 and not msg.endswith('01')
                               for msg in table if msg.startswith(prefix))
            yield mode,bits,table,groups
def run():
    tests={}
    for order,pair,n,early,whole in product('IND',COLOURS,range(3),('I','N','both'),(False,True)):
        d={'I':(2,3),'N':(3,2),'both':(2,2)}[early]
        r=workshop(order,pair,n,d,whole)
        for j,person in enumerate('IN'):
            minute=1 if not whole and order==person else 2
            assert r[j]==('unknown' if minute>n else 'fits' if minute+1<=d[j] else 'late')
        tests[order+str(pair[0])+str(pair[1])+str(n)+early+str(int(whole))]=r
    assert len(tests)==216
    assert grounds()==(0,1) and grounds(False)==(0,None)
    assert grounds(False,1)==(0,1) and grounds(True,menu=(0,1,2))==(0,None)
    assert grounds(False,blue=False)==(None,None)
    for fn,args in ((grounds,(True,0)),(recover,('I',(2,))),(recover,('?',(0,)))):
        try:fn(*args)
        except ValueError:pass
        else:raise AssertionError('ambiguous or contradictory input treated as settled')
    for sizes,expected in [((3,4,2,2),(6,6)),((8,9,3,3),(11,10)),((11,9,3,3),(12,10))]:
        assert (sum(map(width,sizes)),width(prod(sizes)))==expected
    order='GR RR RA AA RR AG AA GA AA AA GG AR'.split()
    real='RAARRGAAGRGR'
    for mode,bits,table,groups in bird(order):
        code=next(k for k,v in table.items() if v==real)
        actual=''.join(x or '?' for x in resolve(groups[code[:bits]]))
        if mode=='ordinary' and bits==8:assert actual=='RAARRGAA??GR'
        if mode=='reserve' and bits<9:assert actual=='RAA?RGAAGRGR'
        if bits==9:assert actual==real
    return tests
if __name__=='__main__':
    print('PASS',len(run()),'workshop combinations, revised grounds, incompatible inputs and fixed widths.')
    print('324 sheets. Seven bits protect eleven positions when a three-way card may wait.')
    print('At eight bits the open positions on order 2 move from 9 and 10 to 4.')
    print('Stipulated facts and finite checks only. No recipient or field outcome inferred.')
