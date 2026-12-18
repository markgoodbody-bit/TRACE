"""A finite workshop. Count material units, duties and copies separately."""
from itertools import combinations, product
from dataclasses import dataclass


@dataclass(frozen=True)
class State:
    press: int = 6
    receiver: int = 4
    recovered: int = 0


def tick(s, move, collect, produced, authorised=True, paid=True, capacity=(8,6)):
    """A move reserves two free receiving spaces at the START of a minute.
    At the END finish the move, then any collection, then the booked print.
    Collector has separate staff and an authorised downstream destination.
    """
    p, r, out = s.press, s.receiver, s.recovered
    if not (0 <= p <= capacity[0] and 0 <= r <= capacity[1]) or min(out, produced) < 0:
        raise ValueError("invalid opening state or production in a feasibility run")
    if move:
        if not (paid and authorised and p >= 2 and r+2 <= capacity[1]):
            return None
        p, r = p-2, r+2
    if collect:
        if r < 2:
            return None
        r, out = r-2, out+2
    p += produced
    if p > capacity[0]:
        return None
    if p+r+out != sum((s.press, s.receiver, s.recovered)) + produced:
        raise ValueError("missing or double-counted material")
    return State(p, r, out)


def schedules(load=3, collection=3, start=State(), **conditions):
    feasible = {}
    for actions in product((0,1), repeat=4):
        path = [start]
        for t,move in enumerate(actions,1):
            end = tick(path[-1], move, t == collection, load if t in (2,4) else 0, **conditions)
            if end is None:
                break
            path.append(end)
        if len(path)==5:
            feasible[tuple(i for i,m in enumerate(actions) if m)] = path
    return feasible


def duty_locations(events):
    """Stipulated one owner until confirmed acceptance, unique case IDs.
    Input events are already authenticated and permitted under this agreement.
    A challenge reopens the case with the last holder. Only confirmed acceptance
    transfers that duty. A holder can send it again. Each (case, holder) flag
    means at least one copy. Use erase only for verified removal of ALL copies
    there. The set cannot establish erasure of an individual object.
    """
    case = {}
    copies = set()
    for key, event, actor in events:
        before = case.get(key)
        if before is None:
            if event != 'owe':
                raise ValueError('no original case')
            case[key] = (actor,'held')
        elif event == 'copy':
            copies.add((key, actor))
        elif event == 'erase':
            copies.discard((key,actor))
        elif event == 'send' and actor == before[0] and before[1] in ('held','accepted'):
            case[key] = (actor,'in transit')
        elif event == 'lost' and before[1] == 'in transit':
            case[key] = (before[0],'location unknown')
        elif event == 'confirm' and before[1] in ('in transit','location unknown'):
            case[key] = (actor,'accepted')
        elif event == 'effect verified' and before in ((actor,'accepted'),(actor,'held')):
            case[key] = (actor,'done')
        elif event == 'reopen' and before[1]=='done':
            case[key] = (before[0],'held')  # actor is the challenger
        else:
            raise ValueError('unsupported transition')
    return {k:v for k,v in case.items() if v[1]!='done'}, copies


def usable(ready, check, action, lock, authorised=True, visible_request=False, adequate=True):
    """Strict deadline only. A revealing lookup fails. Before setting authorised,
    assess exposure across the whole observable sequence including the remedy.
    This helper does not derive permission or infer what a bystander learns."""
    return authorised and not visible_request and adequate and ready+check+action < lock


def answer_map(code):
    """Four private originals. The authorised desk choice A or B is the only target.
    Remaining field is an unrelated personal detail. Test behaviour on every fibre.
    """
    originals = tuple(product('AB', (0,1)))
    required = {}
    for source in originals:
        view = code(*source)
        required.setdefault(view,set()).add(source[0])
    adequate = all(len(choices)==1 for choices in required.values())
    detail_hidden_given_route = all(code(r,0)==code(r,1) for r in "AB")
    return adequate,detail_hidden_given_route


if __name__ == "__main__":
    for load, collect in ((3,3),(3,4),(1,3)):
        runs = schedules(load, collect)
        print("Load, collection, feasible transfer starts:", load, collect, list(runs))
    for move in ((1,3),(1,)):
        load = 3 if len(move)==2 else 1
        print("Path for",move,[(s.press,s.receiver,s.recovered) for s in schedules(load)[move]])
    print("Preserve action / hide unrelated field conditional on known route")
    for name,fn in (("retain all",lambda r,d:(r,d)),("discard all",lambda r,d:0),
                    ("keep detail",lambda r,d:d),("keep restricted route",lambda r,d:r)):
        print(name,answer_map(fn))
