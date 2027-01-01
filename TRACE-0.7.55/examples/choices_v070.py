"""TRACE 0.7 draft 1. Finite examples, not a general decision-maker.
Run python3 -IB examples/choices_v070.py. No external inputs or service calls.
A plan means the entire permitted continuation on a history, not its first action.
"""
from itertools import combinations,product
if not __debug__:raise SystemExit("Enable assertions")
def parts(items):
    t=tuple(items)
    for n in range(len(t)+1):
        yield from combinations(t,n)
def common(plans,ids):
    if not ids:raise ValueError("An empty group calls for a premise check")
    carry=set(plans[ids[0]])
    for i in ids[1:]:carry.intersection_update(plans[i])
    return carry
def obstructions(plans):
    """Within one existing record. Index sets with empty intersection, minimal by inclusion."""
    found=[]
    for group in parts(range(len(plans))):
        if group and not any(set(c).issubset(group) for c in found) and not common(plans,group):
            found.append(group)
    return found
def sufficient(plans,readings):
    """Exact for one actor, fixed finite histories, joint observations and independent local choices."""
    if not plans or len(plans)!=len(readings):raise ValueError("match nonempty histories")
    groups={}
    for i,r in enumerate(readings):groups.setdefault(r,[]).append(i)
    return all(common(plans,ids) for ids in groups.values())
def split(groups,readings):
    return all(len({readings[i] for i in g})>1 for g in groups)
def smallest(plans,fields):
    """All inclusion-minimal bundles of admissible costless fields, no preference between them."""
    if not plans or any(len(col)!=len(plans) for col in fields.values()):raise ValueError
    valid=[]
    for s in parts(fields):
        if any(set(t).issubset(s) for t in valid):continue
        if sufficient(plans,[tuple(fields[k][i] for k in s) for i in range(len(plans))]):
            valid.append(s)
    return valid
def exhaustive():
    # Include impossibility even with full information and the 3-way, pairwise-overlap trap.
    checks=0
    for plans in product(tuple(parts('ABC')),repeat=3):
        obs=obstructions(plans)
        for receipt in product(range(3),repeat=3):
            by_split=split(obs,receipt)
            by_group=sufficient(plans,receipt)
            # Enumerate assignments independently of the intersection procedure.
            by_rule=any(all(p[r] in x for x,r in zip(plans,receipt)) for p in product('ABC',repeat=3))
            assert by_split==by_group==by_rule,(plans,receipt)
            checks+=1
    return checks
def tell(clock):
    secs=clock+18*3600
    return f"{secs//3600:02d}:{secs%3600//60:02d}:{secs%60:02d}"
def desk(status,now,can_stage,answer):
    """Seconds relative to 18:00. One case at a time. No vehicle has left.
    status encodes a verified current source or explicitly limited knowledge.
    reply label includes the desk receipt time. No value authorises two loads.
    """
    result=dict(start=tell(now),listen=True,carry=False,destination=None)
    def done(code,action):
        return {**result,"case":code,"action":action}
    if status=='withdrawn':return done('stop','Stop delivery. Keep the listening place and check any earlier instruction.')
    if status=='looking':return done('open','No loading. Tala was exploring. Leave the decision with her.')
    if status=='missing':return done('unknown','No verified order or usable source. Keep listening open. Report what the desk cannot promise.')
    if status=='carry':
        if not can_stage:return done('blocked','The shared route is unavailable. Do not promise a later choice or displace another turn.')
        if now+60>0:return done('late-load','The load will miss the van. Keep the listening place. Check an alternative separately.')
        result['carry']=True
        if answer=='pass':return done('return','Return the instrument under the agreed terms. No destination is due.')
        if answer=='silent':return done('return','No verified destination by the deadline. Follow the agreed return. No refusal inferred.')
        if answer not in ('east','west','west-late'):raise ValueError(answer)
        received=181 if answer=='west-late' else 180
        result['received']=tell(received)
        if received+60>240:return done('late-fork','The driver cannot apply this in time. Follow the agreed return and report the late choice.')
        result['destination']=answer.title()
        return done('fork','Apply '+answer.title()+' by 18:04. Verify receipt and then whether Tala could play.')
    if status not in ('east','west','delegate','lookup'):raise ValueError(status)
    delay=30 if status=='lookup' else 0
    if now+delay+60>0:return done('late','This sequence misses the van. Do not claim delivery. Keep listening open and check a later opportunity.')
    result.update(carry=True,destination='East' if status in ('east','lookup') else 'West')
    suffix={'delegate':'The desk chose under the shorter-route rule.','west':'Replace East on the driver’s copy before loading.','lookup':'Use the permitted lookup which returns a standing East order.','east':'Tala’s current East order is already verified.'}
    return done('dispatch',suffix[status]+' Send once for '+result['destination']+'. Check arrival and use.')
def run():
    plans=['AB','BC','AC']
    assert obstructions(plans)==[(0,1,2)]
    assert smallest(plans,{'weather':'xxx','first':'100'})==[('first',)]
    assert smallest(['E','E'],{})==[()]
    assert smallest(['E',''],{'source':'12'})==[]
    assert smallest(['E','W','P'],{'name':'EEE','order':'EWP'})==[('order',)]
    assert not sufficient(['E','W'],['missing','missing'])
    assert sufficient(['E','W','P','P'],['E','W','P','P'])
    assert not sufficient(['E','P'],['East','East'])
    assert sufficient(['EC','WC','RC'],['van']*3)
    assert not sufficient(['E','W','R'],['van']*3)
    # C denotes the complete contingent plan, with agreement, fork observation and a funded return.
    cases={}
    for status,now,able,reply in product(['east','lookup','looking','delegate','west','withdrawn','missing','carry'],[-120,-90,-89,-60,-59],[False,True],['east','west','west-late','pass','silent']):
        d=desk(status,now,able,reply)
        assert d['listen']
        assert d['carry']==((status in ('east','delegate','west') and now<=-60) or (status=='lookup' and now<=-90) or (status=='carry' and able and now<=-60))
        if d['carry'] and status=='carry':
            assert d['destination']==({'east':'East','west':'West'}.get(reply))
        elif d['carry']:assert d['destination']==('East' if status in ('east','lookup') else 'West')
        else:assert d['destination'] is None
        cases['/'.join([status,str(now),str(int(able)),reply])]=d
    assert len(cases)==400
    assert desk('lookup',-90,False,'silent')['case']=='dispatch' and desk('lookup',-89,False,'silent')['case']=='late'
    assert desk('carry',-60,True,'west')['case']=='fork' and desk('carry',-60,True,'west-late')['case']=='late-fork'
    return cases
if __name__=='__main__':
    n=exhaustive()
    assert n==13824
    cases=run()
    print('PASS',n,'finite configurations matched by obstruction, grouping and policy enumeration.')
    print('PASS',len(cases),'input combinations including deliberately irrelevant inputs. No frequency claim.')
    for k in ['lookup/-90/0/east','lookup/-89/0/east','carry/-60/1/west','carry/-60/1/west-late']:
        print(k,cases[k]['action'])
