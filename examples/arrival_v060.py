"""Offline examples for TRACE 0.6.0. No external action or native shell.

Based on examples/arrival_r020.py at 569eaaf0. Station, backs and sealed
take already checked facts. The test importer has a separate format contract.
An accurate reading of a flag alone cannot establish anyone's authority.
"""
import csv
import io
import itertools as it
import json

# Whole seconds after 17:21. A request here has current authority, no charge,
# a usable private number and no change to the terms. Use is a later choice.
def station(instruction, now, requested=False, confirmed=False):
    """Defaults stipulate a clean first attempt. Never drop missing inputs.
    Pass None for an unknown. Only a checked clean log with no applicable
    receipt justifies False, False in the absence of a receipt field.
    A selected act does not record that the desk completed it.
    """
    if instruction == 'withdrawn':
        return 'stop and check any existing hold'
    if type(now) is not int:
        raise ValueError('expected whole seconds')
    if now < 10:
        raise ValueError('opening unobserved')
    if instruction == 'notify':
        # The standing request for news has no separate expiry in this example.
        action = 'private notice' if now <= 20 else 'private notice that opening occurred and booking deadline passed'
        if requested is not False or confirmed is not False:
            return action + ' and check any existing hold'
        return action
    if instruction != 'hold':
        raise ValueError('expected a known instruction and an observed opening')
    if requested is True:
        if now >= 240:
            return 'check use or expiry'
        return 'held' if confirmed is True else 'check record before any retry'
    if requested is not False or type(confirmed) is not bool:
        return 'check record before any retry'
    if confirmed is True:
        raise ValueError('unexpected receipt')
    # now is the earliest time the hold can take effect.
    return 'make hold' if now <= 20 else 'opening passed'


def received_station(instruction, now, fields, *, clean_log_verified=False):
    """Synthetic current request and confirmation fields for one booking.

    Use a sequence of (name, decoded value) pairs so duplicates survive.
    Decode separately under the agreed format. Bind source, currency,
    booking and instruction before using this helper. An independent
    current log may prove a clean start with no applicable receipt.
    Never infer that proof from a blank. A contradiction needs attention.
    One writer here. With competing desks, protect the check through
    the attempt or establish that a second attempt cannot duplicate it.
    """
    grouped = {'requested': [], 'confirmed': []}
    for key, value in fields:
        if key not in grouped:
            raise ValueError('unexpected booking field')
        grouped[key].append(value)
    req, conf = grouped['requested'], grouped['confirmed']
    if len(req) > 1 or len(conf) > 1:
        # A single verified request survives repetition of the receipt.
        # Keep the receipt unresolved. At expiry check use or expiry.
        if len(req) == 1 and req[0] is True and clean_log_verified is not True:
            return station(instruction, now, True, None)
        # A repeated negative is not the proof. The independent log is.
        if clean_log_verified is True and all(v is False for v in req + conf):
            return station(instruction, now, False, False)
        return station(instruction, now, None, None)
    request = req[0] if req else None
    receipt = conf[0] if conf else None
    if clean_log_verified is True:
        if any(v is not False and v is not None for v in req + conf):
            return station(instruction, now, None, None)
        request, receipt = False, False
    if request is False and receipt is True:
        return station(instruction, now, None, None)
    return station(instruction, now, request, receipt)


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
    """Seconds after 11:58. Default assumes Jo latched. Unknown is None."""
    if type(vic_sees) is not int:
        raise ValueError('expected whole seconds')
    return jo_latched is True and vic_sees + 30 <= 60


def sealed(circle_left, inventory_checked, marks_trusted, may_redirect, in_time):
    """Inventory check establishes exactly one sound pair of each kind.
    Orientation is observed separately without exposing the packet contents.
    """
    if not all(fact is True for fact in (inventory_checked, marks_trusted, may_redirect, in_time)):
        return 'pause and refer to desk'
    if type(circle_left) is not bool:
        return 'check external mark'
    return 'leave' if circle_left else 'swap'


# Python model only. Native transfer evidence is separate.
def imported(fmt, value):
    if fmt == 'json':
        return json.loads(json.dumps({'ScarfApproved': value}))['ScarfApproved']
    if fmt == 'csv':
        stream = io.StringIO()
        csv.writer(stream, quoting=csv.QUOTE_ALL).writerow([value])
        stream.seek(0)
        return next(csv.reader(stream))[0]
    raise ValueError(fmt)


def decode_flag(fmt, token):
    """Only for fields explicitly using these spellings and types.

    None means unresolved. Preserve false as a valid negative observation.
    """
    if fmt == 'json':
        return token if type(token) is bool else None
    if fmt == 'csv':
        return {'True': True, 'False': False}.get(token) if type(token) is str else None
    raise ValueError(fmt)


def bath(fmt, token, seconds, current_scarf_yes, *, verified_refusal=False):
    """Return swatch, naive action, checked action. Seconds relative to cutoff.
    Only True in current_scarf_yes supplies an independent yes for Kit,
    this scarf, terms and time. Supply a verified current refusal separately.
    It settles the choice. A check concerns the record, never a new request.
    Pass a known stale ticket as unresolved (None), preserving the original
    separately where allowed. KEEP alone does not prove a refusal.
    """
    if type(seconds) is not int:
        raise ValueError('expected whole seconds')
    timely = seconds <= 0
    # The deliberately naive comparison stays wrong on a nonempty "False".
    naive = 'DYE' if timely and token else 'KEEP'
    value = decode_flag(fmt, token)
    if type(verified_refusal) is not bool:
        raise ValueError('expected checked refusal flag')
    if verified_refusal:
        checked = 'KEEP'
    elif value is True and timely and current_scarf_yes is True:
        checked = 'DYE'
    elif seconds < 0 and (value is not False or current_scarf_yes is True):
        checked = 'KEEP and check'
    else:
        checked = 'KEEP'
    return 'GIVE', naive, checked


def tickets():
    for fmt, val, offset in it.product(('csv', 'json'), (True, False, 'pending', ''), (-1, 0, 1)):
        # Fixtures stipulate separate verification in the positive cases only.
        yield fmt, val, offset, bath(fmt, imported(fmt, val), offset, val is True)


def check_handover():
    """Probe decisions on both sides of the format boundary."""
    if not __debug__:
        raise SystemExit("Enable assertions for the example checks")
    check = 'check record before any retry'
    for fmt in ('csv', 'json'):
        for flag in (True, False):
            raw = imported(fmt, flag)
            fact = decode_flag(fmt, raw)
            assert fact is flag
            assert station('hold', 12, True, fact) == ('held' if flag else check)
            assert backs(30, fact) is flag
            assert sealed(False, True, True, fact, True) == (
                'swap' if flag else 'pause and refer to desk')
            assert bath(fmt, raw, 0, False)[2] == 'KEEP'
        for token in ('pending', '', None, 1, 0, 'true', 'False ', ' True'):
            assert decode_flag(fmt, token) is None
    assert decode_flag('json', 'True') is None
    assert decode_flag('csv', True) is None
    for token in ('True', 'False', 'pending', '', 1, 0, None):
        assert station('hold', 12, True, token) == check
        assert station('hold', 10, token, False) == check
        assert station('hold', 10, False, token) == check
        assert station('notify', 10, token, None).startswith('private notice')
        assert station('withdrawn', 12, True, token) == 'stop and check any existing hold'
        assert backs(30, token) is False
        assert sealed(token, True, True, True, True) == 'check external mark'
        for i in range(4):
            guards = [True] * 4
            guards[i] = token
            assert sealed(False, *guards) == 'pause and refer to desk'
    assert station('hold', 20, False, False) == 'make hold'
    assert station('hold', 21, False, False) == 'opening passed'
    fields = [('requested', False)]
    assert received_station('hold', 20, fields) == check
    assert received_station('hold', 20, fields, clean_log_verified='True') == check
    assert received_station('hold', 20, fields, clean_log_verified=True) == 'make hold'
    assert received_station('hold', 20, [], clean_log_verified=False) == check
    assert received_station('hold', 20, [('requested', True)], clean_log_verified=True) == check
    repeated = [('requested', False), ('confirmed', False), ('confirmed', False)]
    assert received_station('hold', 20, repeated) == check
    assert received_station('hold', 20, repeated, clean_log_verified=True) == 'make hold'
    assert received_station('hold', 21, repeated, clean_log_verified=True) == 'opening passed'
    for extra in (True, None, 0, 'False'):
        assert received_station('hold', 20, repeated + [('confirmed', extra)], clean_log_verified=True) == check
    echo = [('requested', True), ('confirmed', True), ('confirmed', True)]
    assert received_station('hold', 240, echo) == 'check use or expiry'
    assert received_station('hold', 240, echo, clean_log_verified=True) == check
    assert received_station('hold', 20, echo) == check
    dup = [('requested', True), ('confirmed', False), ('confirmed', True)]
    assert received_station('hold', 20, dup) == check
    assert received_station('hold', 20, reversed(dup)) == check
    assert received_station('notify', 21, dup).endswith('check any existing hold')
    assert received_station('hold', 20, [('requested', True), ('confirmed', True)]) == 'held'
    assert station('notify', 10) == 'private notice'
    assert station('notify', 20) == 'private notice'
    assert station('notify', 21) == 'private notice that opening occurred and booking deadline passed'
    assert station('notify', 21, None, None) == 'private notice that opening occurred and booking deadline passed and check any existing hold'
    assert station('withdrawn', 21) == 'stop and check any existing hold'
    assert bath('csv', None, -1, None)[2] == 'KEEP and check'
    assert bath('csv', None, -1, None, verified_refusal=True)[2] == 'KEEP'
    assert bath('csv', 'True', -1, None)[2] == 'KEEP and check'
    assert bath('csv', 'True', -1, False, verified_refusal=True)[2] == 'KEEP'
    assert bath('csv', 'True', -1, True, verified_refusal=True)[2] == 'KEEP'
    assert bath('csv', 'False', -1, True)[2] == 'KEEP and check'
    assert bath('csv', 'False', -1, False)[2] == 'KEEP'
    assert bath('csv', 'False', 0, True)[2] == 'KEEP'
    assert backs(30, True) and not backs(31, True)
    assert sealed(True, True, True, True, True) == 'leave'
    assert sealed(False, True, True, True, True) == 'swap'
    assert sorted(d for m, d in policies() if m == 4) == [0, 4]
    for _, value, offset, (sample, _, checked) in tickets():
        assert sample == 'GIVE'
        assert (checked == 'DYE') == (value is True and offset <= 0)
    print('PASS permission, receipt, notice, latches, routing and swatch controls')


if __name__ == '__main__':
    check_handover()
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
