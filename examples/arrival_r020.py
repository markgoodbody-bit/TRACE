"""Synthetic press, cards and dye tickets. No external actions or native shell."""
import csv
import io
import itertools as it
import json

# Whole seconds after 17:21. A request here has current authority, no charge,
# a usable private number and no change to the terms. Use is a later choice.
def station(instruction, now, requested=False, confirmed=False):
    if instruction == 'withdrawn':
        return 'stop and check any existing hold'
    if now < 10:
        raise ValueError('opening unobserved')
    if instruction == 'notify' and not requested and not confirmed:
        return 'private notice' if now <= 20 else 'opening passed'
    if instruction != 'hold':
        raise ValueError('expected a known instruction and an observed opening')
    if requested:
        if now >= 240:
            return 'check use or expiry'
        return 'held' if confirmed else 'check record before any retry'
    if confirmed:
        raise ValueError('unexpected receipt')
    # now is the earliest time the hold can take effect.
    return 'make hold' if now <= 20 else 'opening passed'


# Trays are indexed in final card positions. A local rule says swap or
# keep for each possible order. No information about the other tray.
SLOTS = ('circle', 'square')
ORDERS = tuple(it.permutations(SLOTS))
RULES = tuple(it.product((False, True), repeat=2))
FIXED = tuple(rule for rule in RULES if rule[0] == rule[1])


def position(tray, rule):
    return tray[::-1] if rule[ORDERS.index(tray)] else tray


def score(jo, vic, reverse_chute=False):
    pairs = delivered = 0
    for front, back in it.product(ORDERS, repeat=2):
        photos, poems = position(front, jo), position(back, vic)
        pairs += photos == poems
        packets = list(zip(photos, poems))
        if reverse_chute:
            packets.reverse()
        delivered += packets == list(zip(SLOTS, SLOTS))
    return pairs, delivered


def policies(vic_rules=RULES, reverse_chute=False):
    return [score(j, v, reverse_chute) for j, v in it.product(RULES, vic_rules)]


def backs(vic_sees, jo_latched=True):
    """Seconds after 11:58. Complete on the tick, then sample both latches."""
    return jo_latched and vic_sees + 30 <= 60


def sealed(circle_left, inventory_checked, marks_trusted, may_redirect, in_time):
    """Inventory check establishes exactly one sound pair of each kind.
    Orientation is observed separately without exposing the packet contents.
    """
    if not (inventory_checked and marks_trusted and may_redirect and in_time):
        return 'pause and refer to desk'
    if type(circle_left) is not bool:
        return 'check external mark'
    return 'leave' if circle_left else 'swap'


# Python import and action model only. The PowerShell result is the
# Windows contributor's native observation described in the r020 notes.
def imported(fmt, value):
    if fmt == 'json':
        return json.loads(json.dumps({'ScarfApproved': value}))['ScarfApproved']
    if fmt == 'csv':
        stream = io.StringIO()
        csv.writer(stream, quoting=csv.QUOTE_ALL).writerow([value])
        stream.seek(0)
        return next(csv.reader(stream))[0]
    raise ValueError(fmt)


def bath(fmt, token, seconds, current_scarf_yes):
    """Return swatch, naive action, checked action. Seconds relative to cutoff.
    The last input is independent evidence for Kit, this scarf, terms and time.
    A failed check leaves the scarf out while any timely resolution is sought.
    """
    timely = seconds <= 0
    naive = 'DYE' if timely and token else 'KEEP'
    if fmt == 'json':
        yes, no = token is True, token is False
    elif fmt == 'csv':
        yes, no = token == 'True', token == 'False'
    else:
        raise ValueError(fmt)
    if yes and timely and current_scarf_yes is True:
        checked = 'DYE'
    elif seconds < 0 and not no:
        checked = 'KEEP and check'
    else:
        checked = 'KEEP'
    return 'GIVE', naive, checked


def tickets():
    for fmt, val, offset in it.product(('csv', 'json'), (True, False, 'pending', ''), (-1, 0, 1)):
        # Fixtures stipulate separate verification in the positive cases only.
        yield fmt, val, offset, bath(fmt, imported(fmt, val), offset, val is True)


if __name__ == '__main__':
    print('Station:', station('hold', 10), station('hold', 12, True, True),
          station('hold', 12, True), station('hold', 31), station('notify', 10))
    rows = policies()
    print('Cards: policies, always paired, always delivered, always paired but never delivered:',
          len(rows), sum(m == 4 for m, _ in rows), sum(d == 4 for _, d in rows), rows.count((4, 0)))
    print('Blind backs: policies, best correct orders of four:', len(policies(FIXED)),
          max(d for _, d in policies(FIXED)))
    print('Backs when Vic sees marks at :30 and :31:', backs(30), backs(31))
    print('Verified sealed packets, circle right:', sealed(False, True, True, True, True))
    cases = list(tickets())
    print('Tickets: cases, naive DYE, checked DYE, swatches:',
          len(cases), *(sum(row[-1][j] == 'DYE' for row in cases) for j in (1, 2)),
          sum(row[-1][0] == 'GIVE' for row in cases))
    for fmt in ('csv', 'json'):
        v = imported(fmt, False)
        print(fmt, repr(v), type(v).__name__, bath(fmt, v, 0, False))
