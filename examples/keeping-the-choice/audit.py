"""Checks on fictional examples. No network, model calls or bookings."""
from itertools import product
import json
from cases import OUTLETS, QUERY, WAIT, archive, maps, subsets, switches, station, make_session, SPEAKERS


def require(test, message):
    if not test:
        raise ValueError(message)


def exhaust():
    pairs = states = 0
    for n in range(1, 5):
        u = frozenset('r'+str(i) for i in range(n))
        masks = subsets(u)
        for d, p in product(masks, repeat=2):
            run = switches(u, d, [p], {t: t for t in masks})
            exact = d ^ (u-p)
            require(run.plans() == {exact}, 'unique exact switch set failed')
            pairs += 1
            for t, row in run.rows[p].items():
                branch, = row.branches
                x = {v.split('/')[1] for v in branch.breached}
                l = {v.split('/')[1] for v in branch.unmet}
                require(x == (d ^ t) & p and l == (u-p) - (d ^ t), 'error direction')
                require(not x & l and (x | l) == (t ^ exact), 'switch identity')
                states += 1
    return dict(default_file_pairs=pairs, transitions=states)


def compressions():
    worlds = subsets(OUTLETS)
    r = maps(worlds)
    privacy = maps(worlds, privacy_only=True)
    # Restricted growth strings name each partition exactly once.
    partitions = [dict(zip(worlds, tags, strict=True))
                  for tags in product(range(4), repeat=4)
                  if all(t <= 1+max(tags[:i], default=-1) for i, t in enumerate(tags))]
    def count(run):
        return sum(all(run.partition(p.__getitem__).values()) for p in partitions)
    return dict(distinct_partitions=len(partitions), exact=count(r), privacy_only=count(privacy),
                count_of_photos_suffices=all(r.partition(len).values()))


def constructive():
    r = archive()
    require(r.plans() == {QUERY}, 'unexpected scanner plan')
    workshop = make_session()
    minimum = sorted(sorted(p) for p in workshop.minimal_support('Rae', SPEAKERS[1]))
    return dict(archive_tables=len(next(iter(r.rows.values()))),
                accepted_tables=len(r.plans()),
                versus_waiting={bound: dict(gained=sorted(a), lost=sorted(b))
                                for bound, (a, b) in zip(['guaranteed','possible'],
                                                        r.change(QUERY, WAIT, 'Lin'), strict=True)},
                station={s: sorted(station(s).plans()) for s in ('cart', 'stop', 'send')},
                minimal_joint_support=minimum)


if __name__ == '__main__':
    print(json.dumps({'switches': exhaust(), 'summaries': compressions(),
                      'construction': constructive()}, indent=2))
