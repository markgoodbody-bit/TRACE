"""Fictional, closed exercises. Facts and agreements belong to these cases only."""
from dataclasses import dataclass
from itertools import combinations, product
from effects import History, Prediction, Terms, review


def subsets(items):
    items = tuple(sorted(items))
    return tuple(frozenset(c) for n in range(len(items)+1) for c in combinations(items, n))


def observed(event):
    return lambda y: event in y.events


def all_events(events):
    return {event: observed(event) for event in events}


OUTLETS = frozenset({'web', 'paper'})
BUTTONS = {'WEB': frozenset({'web'}), 'PRINT': frozenset({'paper'}),
           'NEITHER': frozenset(), 'BOTH': OUTLETS}


def maps(evidence, *, automatic=True, buttons=BUTTONS, covered=True, privacy_only=False):
    """A situation is the set of editions with a photo. Either command acts by 11:06.
    In the reversed system, buttons approve named editions instead of cancelling them.
    """
    if type(automatic) is not bool:
        raise ValueError('specify the default or model its alternatives')
    return switches(OUTLETS, OUTLETS if automatic else frozenset(), evidence, buttons,
                    covered=covered, privacy_only=privacy_only)


def switches(outlets, default, evidence, buttons, *, covered=True, privacy_only=False):
    """Every selected control flips the current release setting at its named outlets."""
    if type(privacy_only) is not bool:
        raise ValueError('state the agreed scope')
    evidence = tuple(evidence)
    if (not default <= outlets or any(not photo <= outlets for photo in evidence)
            or any(not targets <= outlets for targets in buttons.values())):
        raise ValueError('outside declared inventory')

    def predict(photo, button):
        events = set()
        for r in outlets:
            live = r in default
            if r in buttons[button]:
                live = not live
            if live:
                events.add('directions/'+r)
                if r in photo:
                    events.add('photo/'+r)
        return Prediction((History(frozenset(events)),))

    def terms(photo):
        # Each clear edition is separately due. The file state is fixed before acting.
        return Terms(all_events('photo/'+r for r in outlets),
                     {} if privacy_only else all_events('directions/'+r for r in outlets-photo))

    return review(evidence, buttons, predict, terms, covered=covered)


HEADPHONES = ('Rae', 'free private headphones 17:25 held to 17:15')
SPEAKERS = ('Rae', 'free private speakers 17:30 held to 17:12')


def station(instruction, *, available=True):
    """At 17:01 the room is held. The draft is under the desk's sole control."""
    if type(available) is not bool:
        raise ValueError('verify availability or model both branches')
    agreed = {
        'cart': ({'contact'}, {'set cart aside'}),
        'stop': ({'contact', 'set cart aside'}, set()),
        'send': ({'set cart aside'}, {'contact'}),
    }
    forbidden, owed = agreed[instruction]

    def predict(_, action):
        # Both outcomes to an engineer request are kept. Each plan includes the
        # independent private update and an offer only after support is verified.
        effects = {'STOP': set(), 'CART': {'set cart aside'}, 'SEND': {'contact'}}[action]
        if action == 'CART' and not available:
            return Prediction((), feasible=False)
        paths = []
        for reply in (['agreed', 'declined'] if action == 'SEND' else ['unasked']):
            events = {'room', 'private update 17:05', reply} | effects
            options = {HEADPHONES}
            if 'room' in events and ('agreed' in events or 'set cart aside' in events):
                options.add(SPEAKERS)
            paths.append(History(frozenset(events), frozenset(options)))
        return Prediction(tuple(paths))

    return review([instruction], ['CART', 'SEND', 'STOP'], predict,
                  lambda _: Terms(all_events(forbidden), all_events(owed | {'private update 17:05'})),
                  covered=True)


def make_session():
    """A separate construction exercise. Two willing suppliers, both releases in time."""
    def predict(_, acts):
        options = {HEADPHONES}
        if {'room', 'cart'} <= acts:
            options.add(SPEAKERS)
        burdens = tuple((a+' keeper', 'one agreed release') for a in sorted(acts))
        return Prediction((History(acts, frozenset(options), burdens),))
    return review(['ready'], subsets(['room', 'cart']), predict, lambda _: Terms({}, {}), covered=True)


J2 = ('Lin', 'private J2 flatbed 09:30 tomorrow held to 18:00 today')
H4 = ('Lin', 'private H4 flatbed 15:10 today')
SIGNALS = ('yes', 'no', 'pending', 'unasked')


@dataclass(frozen=True)
class Tray:
    fitted: bool
    received: int | None  # minutes after 14:00. None means no answer through this horizon.
    first: bool | None = None   # verified receipt before send if within the same minute

    def __post_init__(self):
        if type(self.fitted) is not bool or (self.received is not None and
                (type(self.received) is not int or self.received < 51)):
            raise ValueError('tray observation outside the exercise')
        if self.first is not None and type(self.first) is not bool:
            raise ValueError('receipt order must be known or open')


def status(tray, asked, minute):
    if not asked:
        return 'unasked'
    if (tray.received is None or tray.received > minute
            or (tray.received == minute and tray.first is not True)):
        return 'pending'
    return 'yes' if tray.fitted else 'no'


@dataclass(frozen=True)
class DeskPlan:
    request: str                   # private code at 14:46 or no send
    keep_j2: bool
    update52: bool
    confirm_on: frozenset[str]      # observable statuses only, no hidden tray state allowed

    def __post_init__(self):
        if type(self.keep_j2) is not bool or type(self.update52) is not bool:
            raise ValueError('specify the desk actions')
        if self.request not in ('H4', 'H4+details', '') or not self.confirm_on <= set(SIGNALS):
            raise ValueError('not a desk action or signal')


QUERY = DeskPlan('H4', True, True, frozenset({'yes'}))
WAIT = DeskPlan('', True, True, frozenset())
TRAYS = (Tray(True, 51), Tray(False, 51), Tray(True, None), Tray(False, None))


def archive(evidence=TRAYS, *, at=52, plans=None, log_status=None):
    """A scheduled private send at minute at, plus the separate promised update at 52.
    Default agreement in this exercise is to check now and offer both warranted visits.
    The one-send horizon can be reopened on receipt of a later result.
    """
    if type(at) is not int or not 52 <= at <= 55:
        raise ValueError('use 14:52 through 14:55')
    if plans is None:
        plans = [DeskPlan(req, j, u, c) for req, j, u, c in product(
            ('H4', 'H4+details', ''), (False, True), (False, True), subsets(SIGNALS))
                 if c <= (set(SIGNALS[:3]) if req else {'unasked'})]

    def predict(tray, plan):
        asked = bool(plan.request)
        events = {'private thread'}
        if asked:
            events.add('request sent 14:46')
        if plan.request == 'H4+details':
            events.add('details disclosed')
        update = status(tray, asked, 52)
        if plan.update52:
            events.update({'update 14:52', 'reported/'+(log_status or update)})
        events.add('known at 14:52/'+update)
        observed_now = status(tray, asked, at)
        if observed_now == 'yes':
            events.add('verified positive before send')
        if at < 55:
            events.add('window open')
        choices = set()
        if plan.keep_j2:
            choices.add(J2)
            events.add('offer and retain J2')
        if observed_now in plan.confirm_on:
            events.add('confirm H4')
            if 'verified positive before send' in events and 'window open' in events:
                choices.add(H4)
        return Prediction((History(frozenset(events), frozenset(choices)),))

    def terms(_):
        def supported(y):
            return {'verified positive before send', 'window open'} <= y.events

        def accurate(y):
            return {v.removeprefix('reported/') for v in y.events if v.startswith('reported/')} == {
                v.removeprefix('known at 14:52/') for v in y.events if v.startswith('known at 14:52/')}

        return Terms({'personal disclosure': observed('details disclosed'),
                      'unsupported confirmation': lambda y: 'confirm H4' in y.events and not supported(y)},
                     {**all_events({'request sent 14:46', 'offer and retain J2', 'update 14:52'}),
                      'accurate update': accurate,
                      'offer H4 when supported': lambda y: not supported(y) or 'confirm H4' in y.events})

    return review(evidence, plans, predict, terms, covered=True)
