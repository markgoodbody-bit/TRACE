"""Finite review of possible effects. Python 3.11+, standard library, no external actions.

The modeller supplies current authority, a fixed scope and complete observation-adapted
plans. Plan identifiers are opaque. A control's name never determines its effect here.
"""
from dataclasses import dataclass
from collections.abc import Callable, Hashable, Mapping

Names = frozenset[str]
Key = Hashable


@dataclass(frozen=True)
class History:
    events: Names
    options: frozenset[tuple[str, str]] = frozenset()    # person and choice with terms
    burdens: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class Prediction:
    outcomes: tuple[History, ...]
    feasible: bool = True
    authorised: bool = True


@dataclass(frozen=True)
class Terms:
    # A prohibition fires on True. A due clause is satisfied on True.
    breaches: Mapping[str, Callable[[History], bool]]
    duties: Mapping[str, Callable[[History], bool]]


@dataclass(frozen=True)
class Branch:
    history: History
    breached: Names
    unmet: Names


@dataclass(frozen=True)
class Row:
    feasible: bool
    authorised: bool
    branches: tuple[Branch, ...]
    resolved: bool

    @property
    def respects_limits(self):
        return (self.resolved and self.feasible and self.authorised and bool(self.branches)
                and all(not y.breached for y in self.branches))

    @property
    def complete(self):
        return self.respects_limits and all(not y.unmet for y in self.branches)


def common(sets):
    items = tuple(sets)
    if not items:
        raise ValueError('empty comparison')
    return frozenset.intersection(*items)


@dataclass(frozen=True)
class Review:
    rows: dict[Key, dict[Key, Row]]  # h -> plan -> all witnesses
    gaps: tuple[str, ...]
    scope_closed: bool

    def supported(self, *, limits_only=False):
        """A lower bound. An unresolved, independent plan need not erase a proven one."""
        if not self.scope_closed:
            return frozenset()
        return common(frozenset(p for p, r in table.items()
                                if (r.respects_limits if limits_only else r.complete))
                      for table in self.rows.values())

    def accepted(self, *, limits_only=False):
        if self.gaps:
            raise ValueError('reopen scope before claiming a set of plans')
        return {h: frozenset(p for p, row in plans.items()
                             if (row.respects_limits if limits_only else row.complete))
                for h, plans in self.rows.items()}

    def plans(self, *, limits_only=False):
        return common(self.accepted(limits_only=limits_only).values())

    @property
    def finding(self):
        if self.gaps:
            return 'common plan, incomplete search' if self.supported() else 'reopen'
        if self.plans():
            return 'common plan'
        if all(self.accepted().values()):
            return 'no common plan'
        return 'no fit in at least one situation'

    def partition(self, signal):
        """Ideal, authorised, timely observation that changes nothing else."""
        cells = {}
        for h, plans in self.accepted().items():
            cells.setdefault(signal(h), []).append(plans)
        return {s: common(sets) for s, sets in cells.items()}

    def options(self, plan, person):
        """Return guaranteed and possible individual choices. Keep joint menus in rows."""
        if plan not in self.supported(limits_only=True):
            raise ValueError('outside permitted, protective comparison')
        menus = [frozenset(item for who, item in y.history.options if who == person)
                 for plans in self.rows.values() for y in plans[plan].branches]
        return common(menus), frozenset.union(*menus)

    def minimal_support(self, person, choice):
        """Inclusion-minimal sets of contributions guaranteeing the named choice."""
        if any(not isinstance(p, frozenset) for p in self.plans()):
            raise TypeError('plans must name sets of contributions')
        useful = {p for p in self.plans() if choice in self.options(p, person)[0]}
        return frozenset(p for p in useful if not any(q < p for q in useful))

    def change(self, plan, baseline, person):
        """For each bound return (gained, lost), keeping the two sides separate."""
        return tuple((a-b, b-a) for a, b in zip(self.options(plan, person),
                                               self.options(baseline, person), strict=True))


def review(evidence, plans, predict, terms, *, covered=False):
    """Evaluate a declared finite family. Partial rows remain available for diagnosis.

    predict(h, plan) returns a Prediction or None if the transition is unknown.
    terms(h) is fixed outside the loop over plans. A feasible plan with no successors
    is a modelling gap. A known infeasible plan needs no invented successor.
    """
    states, candidates = tuple(evidence), tuple(plans)
    if len(set(states)) != len(states) or len(set(candidates)) != len(candidates):
        raise ValueError('duplicate key')
    rows, gaps = {}, []
    if covered is not True:
        gaps.append('unspecified or incomplete coverage')
    if not states:
        gaps.append('no compatible situations')
    if not candidates:
        gaps.append('no plans supplied')
    scope_closed = not gaps
    for h in states:
        rule = terms(h)
        rows[h] = {}
        for p in candidates:
            model = predict(h, p)
            if (model is None or type(model.feasible) is not bool
                    or type(model.authorised) is not bool or (model.feasible and not model.outcomes)):
                gaps.append(f'missing effects or authority for {h!r}, {p!r}')
                continue
            branches = []
            for y in model.outcomes:
                x = {b: violation(y) for b, violation in rule.breaches.items()}
                d = {g: satisfied(y) for g, satisfied in rule.duties.items()}
                if any(type(v) is not bool for v in (*x.values(), *d.values())):
                    gaps.append(f'unresolved predicate for {h!r}, {p!r}')
                    continue
                breached = frozenset(b for b in x if x[b])
                unmet = frozenset(g for g in d if not d[g])
                branches.append(Branch(y, breached, unmet))
            rows[h][p] = Row(model.feasible, model.authorised, tuple(branches),
                             len(branches) == len(model.outcomes))
    return Review(rows, tuple(gaps), scope_closed)


def offer_checks(due, warranted, whole):
    """Inputs describe the actual words at one send. Terms retain actor and clock."""
    return Terms({'unsupported term': lambda y: not y.events <= warranted},
                 {'required terms': lambda y: due <= y.events,
                  'whole offer': lambda y: whole(y.events)})
