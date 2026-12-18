"""Enumerate actual route bundles independently as bitsets of all labelled graphs."""
from functools import lru_cache
from itertools import combinations, product


@lru_cache(None)
def winners():
    seats = set(range(6))
    edges = tuple(combinations(range(6), 2))
    width = 1 << len(edges)
    all_graphs = (1 << width) - 1
    # Each bit position corresponds to a complete network. Build masks for
    # the networks containing a given edge, then AND along an actual route.
    contains = {}
    for index, pair in enumerate(edges):
        block = 1 << index
        contains[pair] = (all_graphs // ((1 << block) + 1)) << block
    def link(i,j):
        return contains[tuple(sorted((i,j)))]
    def routes(pair, eligible):
        a, b = pair
        yield None, link(a,b)
        for r in eligible - set(pair):
            yield r, link(a,r) & link(r,b)
    ok = dict.fromkeys(('one','four','busy','twice','three','either'), all_graphs)
    for missing in seats:
        live = seats - {missing}
        pairs = list(combinations(sorted(live),2))
        for pair in pairs:
            union = 0
            for _, mask in routes(pair, live):
                union |= mask
            ok['one'] &= union
        for x, y in combinations(pairs,2):
            same = bool(set(x) & set(y))
            valid, twice, busy = 0, 0, 0
            for (r, u), (s, v) in product(routes(x,live), routes(y,live)):
                bundle = u & v
                twice |= bundle
                if r is not None and r == s:
                    continue
                valid |= bundle
                if r not in y and s not in x:
                    busy |= bundle
            ok['either'] &= valid
            if same:
                ok['three'] &= valid
            else:
                ok['four'] &= valid
                ok['twice'] &= twice
                ok['busy'] &= busy
    return ok


def compare(teams):
    ok = winners()
    edges = list(combinations(range(6), 2))
    scores, _ = teams.census()
    assert len(scores) == 32768
    for g, actual in scores.items():
        pos = sum(1 << edges.index(e) for e in g)
        expected = {mode for mode,win in ok.items() if (win >> pos) & 1}
        if expected != actual:
            raise ValueError((g, expected, actual))
    return {mode: mask.bit_count() for mode, mask in ok.items()}
