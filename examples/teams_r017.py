"""Six seats. Compare one variable at a time and count safe transitions separately.

An edge directly serves its own pair. A non-edge needs a single intermediary.
The dispatcher knows who is absent and can see both messages in time.
All edges are undirected. This is a finite model, not a staffing formula.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations

V = frozenset(range(6))
E = tuple(combinations(sorted(V), 2))
HUBS = frozenset((h, v) for h in (0, 1) for v in range(2, 6))
TEN = HUBS | {(2, 3), (2, 4)}
NINE = frozenset((u, v) for u in range(3) for v in range(3, 6))
MODES = ('one', 'four', 'busy', 'twice', 'three', 'either')


def grade(graph):
    """Two nonempty sets admit distinct representatives iff their union has size >= 2."""
    neighbours = {a: set() for a in V}
    for a, b in graph:
        neighbours[a].add(b)
        neighbours[b].add(a)
    indirect = []
    for a, b in E:
        if (a, b) not in graph:
            via = neighbours[a] & neighbours[b]
            if len(via) < 2:
                # One loss can eliminate every relay for this pair. The pair
                # always extends to either shape of two surviving demands.
                return frozenset()
            indirect.append(({a, b}, via))
    four = three = busy = True
    # A direct job can occupy two endpoints in the busy-endpoint variant.
    # After a loss only one other seat remains outside the four endpoints.
    # Every non-edge must therefore admit all four possible intermediaries.
    if any(len(via) != 4 for _, via in indirect):
        busy = False
    for (a, x), (b, y) in combinations(indirect, 2):
        if a.isdisjoint(b):
            # With both jobs indirect, the one remaining seat would have
            # to relay twice when all four endpoints are busy.
            busy = False
        if any(len((x | y) - {loss}) < 2 for loss in V - a - b):
            if a.isdisjoint(b):
                four = False
            else:
                three = False
    wins = {'one', 'twice'}
    if four:
        wins.add('four')
    if four and busy:
        wins.add('busy')
    if three:
        wins.add('three')
    if four and three:
        wins.add('either')
    return frozenset(wins)


def routes(g, loss, pair, other=(), busy=False):
    """Literal single-pair options for checking witnesses and controls."""
    a, b = sorted(pair)
    if (a, b) in g:
        return {None}
    candidates = V - {a, b, loss}
    if busy:
        candidates = candidates.difference(other)
    return {r for r in candidates if all(tuple(sorted((v,r))) in g for v in (a,b))}


@lru_cache(None)
def census():
    scores = {}
    tables = {k: [Counter(), Counter()] for k in MODES}
    for n in range(16):
        for edges in combinations(E, n):
            g = frozenset(edges)
            scores[g] = grade(g)
            for k in scores[g]:
                tables[k][0][n] += 1
                if HUBS <= g:
                    tables[k][1][n] += 1
    return scores, {k: tuple((min(t), t[min(t)]) for t in row) for k, row in tables.items()}


def reachable(cap):
    """Change one link at a time. Never lose the original one-warning service."""
    scores, _ = census()
    seen = {HUBS}
    pending = deque([HUBS])
    while pending:
        g = pending.popleft()
        for edge in E:
            w = g ^ {edge}
            if w not in seen and len(w) <= cap and 'one' in scores[w]:
                seen.add(w)
                pending.append(w)
    return seen


def report():
    scores, counts = census()
    print('Labelled networks:', len(scores))
    print('Minimum links and number of minimisers. Free layout, then fixed hubs.')
    for k in MODES:
        print(k, *counts[k])
    for cap in (9, 10, 11):
        seen = reachable(cap)
        print('Limit, reachable layouts, nine-link winners:', cap, len(seen),
              sum(len(g) == 9 and 'four' in scores[g] for g in seen))
    print('Ten links, seat 0 absent, seat 5 to seats 2 and 3:',
          routes(TEN, 0, (5,2)), routes(TEN, 0, (5,3)))


if __name__ == '__main__':
    report()
