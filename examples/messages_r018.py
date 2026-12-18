"""Finite one-way deadline problem. A row is a sender view.
Input is column-major, one tuple per plan. columns[j][i] gives
the last whole bit length at which plan j works for all of row i. -1 excludes it even with no message. Same
agreed start, no loss, no extra effects and earlier is always allowed.
"""
from itertools import combinations, product
from functools import lru_cache


def validated(columns):
    data = tuple(tuple(c) for c in columns)
    if not data or not data[0] or any(len(c) != len(data[0]) for c in data):
        raise ValueError("nonempty rectangular table required")
    if any(type(x) is not int or x < -1 for c in data for x in c):
        raise ValueError("entries must be integer budgets at least -1")
    return data


@lru_cache(None)
def choices(column):
    # Any useful prefix word can be shortened to at most n-1 bits
    # after pruning unused paths and contracting one-child nodes.
    n = len(column)
    return tuple((cover, 1 << (n - 1 - length))
                 for length in range(n)
                 if (cover := sum(1 << i for i, last in enumerate(column)
                                  if last >= length)))


def prefix_cost(columns):
    """Minimise occupied leaves at depth n-1. Return cost and capacity."""
    columns = validated(columns)
    n = len(columns[0])
    cost = {0: 0}
    for column in columns:
        more = cost.copy()
        for covered, spent in cost.items():
            for cover, weight in choices(column):
                union = covered | cover
                if union not in more or spent + weight < more[union]:
                    more[union] = spent + weight
        cost = more
    return cost.get((1 << n) - 1, float("inf")), 1 << (n - 1)


def fixed(columns):
    columns = validated(columns)
    n = len(columns[0])
    # At ceil(log2 n) we already have a word per row.
    for b in range((n - 1).bit_length() + 1):
        for selected in combinations(columns, min(1 << b, len(columns))):
            if all(max(row) >= b for row in zip(*selected)):
                return b
    return None


def oracle():
    """Independent exhaustive word / decoder search on 3 views, 3 plans.
    Pack the 4**9 possible input tables into a bitset in product order.
    A bit is 1 if the concrete code works for that input. No weights.
    """
    universe = 4**9
    mask = (1 << universe) - 1
    allowed = {}
    for col in range(3):
        for row in range(3):
            run = 4 ** (8 - (3 * col + row))
            repeats = mask // ((1 << (4 * run)) - 1)
            for length in range(3):
                pattern = ((1 << ((3 - length) * run)) - 1) << ((1 + length) * run)
                allowed[row, col, length] = repeats * pattern
    words = ("", "0", "1", "00", "01", "10", "11")
    variable = uniform = 0
    for size in range(1, 4):
        for code in combinations(words, size):
            if any(b.startswith(a) for a, b in combinations(code, 2)):
                continue
            for decoder in product(range(3), repeat=size):
                good = mask
                for row in range(3):
                    possible = 0
                    for word, action in zip(code, decoder):
                        possible |= allowed[row, action, len(word)]
                    good &= possible
                variable |= good
                if len(set(map(len, code))) == 1:
                    uniform |= good
    return (x.to_bytes(universe // 8, "little") for x in (variable, uniform))


def exhaustive():
    var, uni = oracle()
    counts = [0, 0, 0]
    columns = list(product(range(-1, 3), repeat=3))
    for i, table in enumerate(product(columns, repeat=3)):
        price, capacity = prefix_cost(table)
        v, f = price <= capacity, fixed(table) is not None
        for actual, truth in ((v, var), (f, uni)):
            if actual != bool(truth[i // 8] & (1 << (i % 8))):
                raise AssertionError((i, table))
        if f and not v:
            raise AssertionError(table)
        if v and not f:
            # Characterise every gain, separately from either solver.
            rows = list(zip(*table))
            assert all(sum(x >= 1 for x in line) == 1 for line in [*table, *rows])
            assert sorted(max(line) for line in rows) == [1, 2, 2]
            assert all(-1 in line for line in table)
        counts[0 if f else 1 if v else 2] += 1
    assert counts[1] == 6 * 3 * 3**3
    print("3 views x 3 plans, last bits -1/0/1/2:", sum(counts))
    print("both / prefix only / neither:", *counts)


def example():
    for deadline, inclusive, expected in [(6, False, (False, True)),
                                           (6, True, (True, True)),
                                           (5, False, (False, False))]:
        times = (4, 3, 1)
        table = tuple(tuple(deadline - d - int(not inclusive) if i == j else -1
                            for i in range(3)) for j, d in enumerate(times))
        uniform = fixed(table)
        used, capacity = prefix_cost(table)
        if (uniform is not None, used <= capacity) != expected:
            raise AssertionError((table, uniform, used))
        print("Finish", "<=" if inclusive else "<", deadline, "fixed bits", uniform,
              "minimum leaf cost / capacity", used, "/", capacity)
    words = ("0", "10", "11")
    assert all(not b.startswith(a) for a, b in combinations(words, 2))
    finishes = tuple(len(w) + d for w, d in zip(words, times))
    assert finishes == (5, 5, 3)
    print("Prefix example", words, "finishes", finishes)


if __name__ == "__main__":
    example()
    exhaustive()
