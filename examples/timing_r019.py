"""Small scheduling model. Each digit costs one minute. Only the endpoint is
observable unless a test explicitly gives the observer another observation.
No claim about any other channel or any population of real tasks.
"""
from itertools import product, combinations
from functools import lru_cache


def schedules(budgets, groups):
    """One nonnegative integer duration limit per (case, plan), -1 for never.
    Entries are whole bit budgets after all required lead times. The groups
    partition sender observations into classes requiring equal public times.
    Returns feasible length vectors, including dominated alternatives.
    Small instances only. The largest finite budget bounds the search.
    """
    if (not budgets or not budgets[0] or
            any(len(row) != len(budgets[0]) for row in budgets) or
            any(type(x) is not int or x < -1 for row in budgets for x in row)):
        raise ValueError('nonempty rectangular integer table required')
    n, p = len(budgets), len(budgets[0])
    if (any(not g for g in groups) or
            sorted(i for g in groups for i in g) != list(range(n))):
        raise ValueError('groups must partition the cases')
    limits = [min(max(budgets[i]) for i in g) for g in groups]
    for lengths in product(*(range(limit+1) for limit in limits)):
        per_row = [None]*n
        for g, length in zip(groups,lengths):
            for i in g:
                per_row[i] = length
        depth = max(per_row)
        used = 0
        for length in set(per_row):
            together = [i for i in range(n) if per_row[i] == length]
            # Count a plan once at this length across every group using it.
            count = next(k for k in range(1,p+1)
                         if any(all(any(budgets[i][j] >= length for j in selected)
                                    for i in together)
                                for selected in combinations(range(p),k)))
            used += count << (depth-length)
        if used <= 1 << depth:
            yield tuple(per_row)


def example():
    single = ((0,),(1,),(2,))
    pairs = [((0,1),(2,)), ((0,2),(1,)), ((1,2),(0,))]
    def matrix(h):
        return tuple(tuple(h-d-1 if i == j else -1 for j in range(3))
                     for i,d in enumerate((4,3,1)))
    valid = sorted(schedules(matrix(6), single))
    assert valid == [(1,2,2),(1,2,3),(1,2,4)]
    print('A, B, C lengths for strict 6:',valid)
    hidden = [list(schedules(matrix(6), g)) for g in pairs]
    assert hidden == [[],[],[(1,2,2)]]
    assert (2,2,2) in schedules(matrix(7), ((0,1,2),))
    assert (2,2,1) in schedules(matrix(7), pairs[0])
    print('Equal end for AB, AC, BC:', hidden, 'All equal at strict 7: 2,2,2')
    # One shared plan covers two groups using the same length.
    assert (0,0,0) in schedules(((0,), (0,), (0,)), pairs[0])
    # The board shows identical booking intervals. A separate worker starts
    # in private. The room stays reserved until 2 in all three cases.
    durations = (4,3,1)
    early = (1,2,2)
    for name, starts, seen in [
        ('end visible', early, early),
        ('separate worker, public slot only', early, (2,2,2)),
        ('first movement also visible', early, tuple(zip((2,2,2), early))),
        ('same worker occupied until 2', (2,2,2), (2,2,2))]:
        finishes = tuple(a+b for a,b in zip(starts,durations))
        print(name, 'finish', finishes, 'same observation', len(set(seen))==1)
        assert (max(finishes)<6 and len(set(seen))==1) == (name.startswith('separate'))


def grid():
    """Independent bitset check. Bit i denotes the i-th row-major table of
    nine entries from [-1,0,1,2]. Test actual word assignments against the
    minimum cover at each length. No floating point arithmetic.
    """
    count = 4**9
    all_tables = (1 << count)-1
    permitted = {}
    for case, plan in product(range(3), repeat=2):
        stride = 4**(8-3*case-plan)
        repetitions = all_tables // ((1 << (4*stride))-1)
        for length in range(3):
            stripe = ((1 << ((3-length)*stride))-1) << ((1+length)*stride)
            permitted[case,plan,length] = repetitions * stripe

    @lru_cache(None)
    def covered(cases,length,k):
        # Tables whose specified cases can be served by at most k plans.
        found = 0
        for plans in combinations(range(3),k):
            cells = all_tables
            for i in cases:
                choices = 0
                for j in plans:
                    choices |= permitted[i,j,length]
                cells &= choices
            found |= cells
        return found

    def covers(pair):
        result = 0
        for lengths in product(range(3),repeat=3):
            if not pair(lengths):
                continue
            batches = [(l,tuple(i for i,x in enumerate(lengths) if x==l))
                       for l in sorted(set(lengths))]
            for counts in product(*(range(1,len(idx)+1) for l,idx in batches)):
                if sum(k*(4>>l) for k,(l,idx) in zip(counts,batches)) > 4:
                    continue
                mask = all_tables
                for k,(l,idx) in zip(counts,batches):
                    mask &= covered(idx,l,k)
                result |= mask
        return result

    @lru_cache(None)
    def word_availability(positions,length):
        # Same word means exactly one decoded action for these positions.
        mask = 0
        for action in range(3):
            possible = all_tables
            for case in positions:
                possible &= permitted[case,action,length]
            mask |= possible
        return mask

    def word_search(equal, explicit_end=False):
        result = 0
        for words in product(('', '0','1','00','01','10','11'),repeat=3):
            if not equal(tuple(map(len,words))):
                continue
            if '' in words and len(set(words))!=1:
                continue
            if not explicit_end and any(v!=u and v.startswith(u)
                                        for v,u in product(words,repeat=2)):
                continue
            mask = all_tables
            for w in set(words):
                mask &= word_availability(tuple(i for i,t in enumerate(words) if t==w),len(w))
            result |= mask
        return result

    any_lengths = lambda x: True
    common = lambda x: len(set(x))==1
    short, fixed = word_search(any_lengths), word_search(common)
    assert covers(any_lengths)==short and covers(common)==fixed
    extra = short & ~fixed
    print('Tables / fixed / variable / new',count,fixed.bit_count(),short.bit_count(),extra.bit_count())
    assert (fixed.bit_count(),short.bit_count(),extra.bit_count())==(230757,231243,486)
    retained = []
    for i,j in combinations(range(3),2):
        same = lambda v: v[i]==v[j]
        feasible = word_search(same)
        assert covers(same)==feasible
        assert fixed & ~feasible == 0 and feasible & ~short == 0
        assert (short & ~feasible).bit_count()==324
        keep = feasible & extra
        print('Equal time',i,j,'feasible',feasible.bit_count(),'lost', (short & ~feasible).bit_count(),
              'retained gains',keep.bit_count())
        assert keep.bit_count()==162
        retained.append(keep)
    a,b,c = retained
    assert (a|b|c)==extra and not (a&b or a&c or b&c)
    delimiter = word_search(any_lengths,True)
    assert not short & ~delimiter and (delimiter & ~short).bit_count()==486
    print('Separate free end signal at receiver',delimiter.bit_count())


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    example()
    grid()
