"""One of several jobs runs. Public completion, private readiness, strict limits.
Each row gives (earliest start, continuous duration, exclusive deadline).
"""
from itertools import product

JOBS = ((1, 4, 6), (2, 3, 6), (2, 1, 6))
EARLY = JOBS[:2] + ((2, 1, 4),)


def check(rows):
    if not rows or any(len(row) != 3 or any(type(x) is not int for x in row)
                       or row[0] < 0 or row[1] <= 0 or row[2] <= 0 for row in rows):
        raise ValueError('nonempty integer schedules with positive durations and deadlines')


def bound(rows):
    check(rows)
    finish = max(r + d for r, d, _ in rows)
    if any(finish >= limit for _, _, limit in rows):
        return None
    lengths = {d for _, d, _ in rows}
    return 0 if len(lengths) == 1 else finish - min(lengths)


def visible(start, duration, room):
    # Independently record each visible working minute and the service time.
    return tuple(t for t in range(start, start + duration) if t >= room), start + duration


def scan(rows):
    """Intersect sets of possible public records across alternative jobs."""
    check(rows)
    for h in range(max(limit for _, _, limit in rows) + 1):
        possible = [{visible(s, d, h) for s in range(r, limit - d)}
                    for r, d, limit in rows]
        if set.intersection(*possible):
            return h
    return None


def grid():
    """Ordered groups, supplied ready times, individual deadlines.
    The grid makes no assertion that a given communication scheme supplies them.
    """
    choices = tuple(product((1, 2), (1, 2, 3), (4, 5, 6)))
    count = 0
    for n in (1, 2, 3):
        for rows in product(choices, repeat=n):
            result = scan(rows)
            if result != bound(rows):
                raise AssertionError((rows, result, bound(rows)))
            count += 1
    return count


def count_observations():
    """Recount CC's three-job grid, separating matched from tested pairs.
    Compare all assignments of distinct timetable slots at depths 1..4
    that fit sixteen units, at the original one-digit-per-minute rate.
    """
    def together(times):
        return {(i, j) for i, j in ((0, 1), (1, 2), (0, 2)) if times[i] == times[j]}

    records = same = different = lost = 0
    for ready in product(range(1, 5), repeat=3):
        if sum(2 ** (4 - r) for r in ready) > 16:
            continue
        end = together(ready)
        for durations in product(range(1, 6), repeat=3):
            served = tuple(r + d for r, d in zip(ready, durations))
            # Count the strict deadlines in 2..9 which admit this schedule.
            n = max(0, 9 - max(served))
            finish = together(served)
            joint = together(tuple(zip(ready, served)))
            if joint != end & finish:
                raise AssertionError((ready, served))
            records += n
            same += n * len(joint)
            different += n * (len(end) * len(finish) - len(joint))
            lost += n * len(end - joint) * len(finish - joint)
    return records, same, different, lost


if __name__ == '__main__':
    natural = [(r, r + d) for r, d, _ in JOBS]
    print('Message end and service:', natural)
    print('Distinct readings, end alone / service alone / joint:',
          *(len(set(col)) for col in zip(*natural)), len(set(natural)))
    for h in (3, 4):
        print('Room to', h, [visible(5 - d, d, h) for _, d, _ in JOBS])
    for rows in (JOBS, EARLY):
        print('Deadlines', tuple(k for _, _, k in rows), 'minimum room, formula and scan:',
              bound(rows), scan(rows))
    print('Ordered groups checked with individual deadlines:', grid())
    print('Schedules, same pair passes both, different pairs pass, lose both:', count_observations())
