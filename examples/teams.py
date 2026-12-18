"""Small handover network. All 32,768 labelled undirected graphs on six seats."""
from itertools import combinations, product
from collections import Counter

V = frozenset(range(6))
EDGES = tuple(combinations(sorted(V),2))
HUBS = frozenset(product((0,1), (2,3,4,5)))


def cover(edges):
    neighbours = {i:set() for i in V}
    for a,b in edges:
        neighbours[a].add(b)
        neighbours[b].add(a)
    paths = []
    for i,j in EDGES:
        if j in neighbours[i]:
            continue
        relays = neighbours[i] & neighbours[j]
        if len(relays)<2:
            return 0
        paths.append(({i,j},relays))
    # One absence cannot prevent a single warning.
    for (a,x),(b,y) in combinations(paths,2):
        if a.isdisjoint(b):
            for missing in V-a-b:
                if len((x|y)-{missing}) < 2:
                    return 1
    return 2


def literal(edges):
    # Independently route the two messages after each possible absence.
    def options(pair, gone):
        if pair in edges:
            return (None,)
        return tuple(r for r in V-set(pair)-{gone}
                     if all(tuple(sorted((r,i))) in edges for i in pair))
    outcome = 2
    for gone in V:
        routes = [(e,options(e,gone)) for e in EDGES if gone not in e]
        if any(not choices for _,choices in routes):
            return 0
        for (a,x),(b,y) in combinations(routes,2):
            if set(a).isdisjoint(b) and not any(u is None or u != v for u,v in product(x,y)):
                outcome = 1
    return outcome


def census():
    singles, pairs, extensions = Counter(), Counter(), Counter()
    for size in range(len(EDGES)+1):
        for edges in combinations(EDGES,size):
            g = frozenset(edges)
            score = cover(g)
            if score!=literal(g):
                raise ValueError(g)
            if score:
                singles[size] += 1
            if score==2:
                pairs[size] += 1
                if HUBS <= g:
                    extensions[size-8] += 1
    print("One warning:",dict(singles))
    print("Two simultaneous warnings:",dict(pairs))
    print("Two with hub links retained, extra links:",dict(extensions))
    return singles,pairs,extensions


if __name__=="__main__":
    census()
