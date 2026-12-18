"""Fictional decisions. No filesystem changes, contact or live service.

The file example models one case-insensitive directory using ASCII codes.
The overlap between routes, deadline and visibility is stipulated in each case.
"""
from itertools import product
from collections import defaultdict


def plans(view):
    """Named local rules. At least one phone works. Dead phones cannot call."""
    states = [(1,0),(1,1),(0,1)]
    rows = [view(a,b) for a,b in states]
    keys = sorted({(i,v) for row in rows for i,v in enumerate(row)})
    solutions = []
    for bits in product((0,1),repeat=len(keys)):
        rule = dict(zip(keys,bits))
        calls = [[rule[i,v] for i,v in enumerate(row)] for row in rows]
        if all(sum(c)==1 and all(x<=y for x,y in zip(c,phones)) for c,phones in zip(calls,states)):
            solutions.append(rule)
    return solutions


def storage(code, encoded=False):
    if not code.isascii() or not code.isalnum():
        raise ValueError("example codes are nonempty ASCII letters and digits")
    return ((code.encode('ascii').hex() if encoded else code).lower() + '.txt')


def load_list(codes=('R7B','R7b'), choices=('HOLD','VAN'), reverse=False,
              encoded=False, exclusive=False):
    """Model two different codes. A failed exclusive write leaves an open job."""
    if len(codes)!=2 or len(set(codes))!=2 or len(choices)!=2:
        raise ValueError('two distinct claim codes and two instructions required')
    names = [storage(c,encoded) for c in codes]
    directory, immediate, due = {}, [], []
    for i in ([1,0] if reverse else [0,1]):
        key = names[i]
        if exclusive and key in directory:
            due.append(i)
            continue
        directory[key] = choices[i]
        immediate.append(directory[key] == choices[i])
    # A fresh desk following the old rule gets only the finished view.
    seen = tuple(directory.get(k) for k in names)
    return len(directory), tuple(immediate), seen, tuple(due)


def mae(routine, reveal_slot=False, reveal_notice=False, reveal_use=False, delay=1):
    """Minutes after eleven. The regular 11:58 route always runs.
    Both candidate routes are otherwise authorised. No spoken session.
    Check candidate policies in order of opportunity against the no-key case.
    """
    if delay < 0:
        raise ValueError('negative delay')
    for depart in (54,58):
        ready = depart + delay
        def visible(due):
            early = routine or (depart==54 and due)
            return (early, True, reveal_slot and due, reveal_notice and due,
                    reveal_use and due and ready<56)
        # A visible use might reveal the correction if Mae takes the option.
        if visible(False) == visible(True) and ready<=59:
            return depart, ready, ready<56
    return None  # no supported promise, private duty remains open


def exposure(observations):
    """Given a fixed public context, can the observed histories separate a private bit?"""
    groups = defaultdict(set)
    for bit, view in observations:
        groups[bit].add(view)
    if set(groups) != {0,1}:
        raise ValueError('both alternatives required')
    return groups[0] != groups[1]  # set comparison alone cannot assess probabilities


def report():
    print('Phone policies, local, pooled, one-way:',
          [len(plans(view)) for view in (lambda a,b:(a,b), lambda a,b:((a,b),(a,b)),
                                        lambda a,b:(a,(a,b)))])
    for rev, enc in product((False,True),repeat=2):
        print('Reverse, encoded, state:', rev,enc,load_list(reverse=rev,encoded=enc))
    print('Exclusive creation, unresolved index:',load_list(exclusive=True)[-1])
    print('Mae: special, routine, slot observable:',mae(False),mae(True),mae(True,True))


if __name__ == '__main__':
    report()
