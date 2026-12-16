"""Model checks, adversarial controls and preservation of the numbered and long working texts."""
from dataclasses import replace
from itertools import product
from pathlib import Path
import re
import unittest

from audit import compressions, exhaust
from cases import (BUTTONS, H4, HEADPHONES, J2, OUTLETS, QUERY, SPEAKERS, TRAYS, WAIT,
                   Tray, archive, make_session, maps, station, status, subsets)
from effects import History, Prediction, Terms, offer_checks, review

EMPTY = frozenset()
NO_RULES = Terms({}, {})


def fixed(outcomes, terms=NO_RULES, **flags):
    return review([0], ['try'], lambda *_: Prediction(tuple(outcomes), **flags),
                  lambda _: terms, covered=True)


def menus(candidates, rule):
    return review([0], candidates, lambda _, m: Prediction((History(m),)),
                  lambda _: rule, covered=True)


class Maps(unittest.TestCase):
    def test_four_labeled_files_and_reversed_control(self):
        for photo, cancel, approve in [(EMPTY, 'NEITHER', 'BOTH'),
                                       (frozenset(['paper']), 'PRINT', 'WEB'),
                                       (frozenset(['web']), 'WEB', 'PRINT'),
                                       (OUTLETS, 'BOTH', 'NEITHER')]:
            self.assertEqual(maps([photo]).plans(), {cancel})
            self.assertEqual(maps([photo], automatic=False).plans(), {approve})

    def test_permuted_buttons(self):
        swapped = dict(zip(['D','C','B','A'], BUTTONS.values(), strict=True))
        self.assertEqual(maps([frozenset(['paper'])], buttons=swapped).plans(), {'C'})

    def test_both_failures_in_one_history(self):
        photo = frozenset(['web'])
        y, = maps([photo]).rows[photo]['PRINT'].branches
        self.assertEqual(y.breached, {'photo/web'})
        self.assertEqual(y.unmet, {'directions/paper'})

    def test_information_remedy(self):
        r = maps([frozenset(['web']), frozenset(['paper'])])
        self.assertEqual(r.finding, 'no common plan')
        self.assertEqual(r.plans(limits_only=True), {'BOTH'})
        self.assertFalse(r.partition(len)[1])
        self.assertTrue(all(r.partition(lambda h: 'web' in h).values()))

    def test_switch_remedy(self):
        p = frozenset(['paper'])
        shared = {b: BUTTONS[b] for b in ('BOTH', 'NEITHER')}
        r = maps([p], buttons=shared)
        self.assertEqual(r.finding, 'no fit in at least one situation')
        self.assertFalse(r.partition(lambda h: h)[p])
        self.assertEqual(r.plans(limits_only=True), {'BOTH'})
        self.assertEqual(maps([p], buttons={**shared, 'split': p}).plans(), {'split'})

    def test_all_summary_partitions(self):
        self.assertEqual(compressions(), {'distinct_partitions': 15, 'exact': 1,
                                         'privacy_only': 15, 'count_of_photos_suffices': False})

    def test_mixed_defaults(self):
        self.assertEqual(exhaust(), {'default_file_pairs': 340, 'transitions': 4680})


class Evidence(unittest.TestCase):
    def test_no_vacuous_success(self):
        h = History(EMPTY)
        cases = [maps([]), maps([EMPTY], covered=False), maps([EMPTY], buttons={}),
                 fixed([]), fixed([h], authorised=None),
                 fixed([h], Terms({'scope': lambda _: None}, {})),
                 review([0], ['go'], lambda *_: None, lambda _: NO_RULES, covered=True)]
        for result in cases:
            self.assertEqual(result.finding, 'reopen')
            with self.assertRaises(ValueError):
                result.plans()

    def test_unrelated_gap_does_not_erase_a_verified_offer(self):
        r = review([0], ['J2','H4'],
                   lambda h, p: Prediction((History(EMPTY, frozenset([J2])),)) if p=='J2' else None,
                   lambda _: NO_RULES, covered=True)
        self.assertEqual(r.supported(), {'J2'})
        self.assertEqual(r.options('J2','Lin')[0], {J2[1]})
        self.assertEqual(r.finding, 'common plan, incomplete search')
        with self.assertRaises(ValueError):
            r.plans()
        self.assertFalse(maps([EMPTY], covered=False).supported())

    def test_open_predicate_cannot_be_dropped_from_candidate(self):
        r = fixed([History(EMPTY), History(frozenset(['?']))],
                  Terms({'scope': lambda y: None if '?' in y.events else False}, {}))
        self.assertFalse(r.supported())
        self.assertFalse(r.rows[0]['try'].complete)

    def test_unknown_default_is_not_an_approval_system(self):
        with self.assertRaises(ValueError):
            maps([EMPTY], automatic=None)
        with self.assertRaises(ValueError):
            station('cart', available=None)

    def test_pairwise_agreement_can_hide_a_joint_failure(self):
        options = {'h1': {'A','B'}, 'h2': {'B','C'}, 'h3': {'A','C'}}
        r = review(options, ['A','B','C'],
                   lambda h, p: Prediction((History(frozenset([p])),)),
                   lambda h: Terms({}, {'one appointment': lambda y: bool(y.events & options[h])}),
                   covered=True)
        self.assertTrue(all(a & b for a,b in product(r.accepted().values(),repeat=2)))
        self.assertEqual(r.finding, 'no common plan')

    def test_infeasible_or_unauthorised(self):
        self.assertFalse(fixed([], feasible=False).plans())
        r = fixed([History(EMPTY, frozenset([SPEAKERS]))], authorised=False)
        self.assertFalse(r.plans(limits_only=True))
        with self.assertRaises(ValueError):
            r.options('try', 'Rae')

    def test_one_bad_successor_is_enough(self):
        histories = [History(frozenset(['done'])), History(frozenset(['leak']))]
        terms = Terms({'privacy': lambda y: 'leak' in y.events},
                      {'act': lambda y: 'done' in y.events})
        run = fixed(histories, terms)
        self.assertFalse(run.plans())
        self.assertTrue(run.rows[0]['try'].branches[1].breached)

    def test_never_join_two_incompatible_histories(self):
        a, b = 'hall', 'kit'
        together = lambda y: {a, b} <= y.events
        histories = [History(frozenset([item])) for item in [a,b]]
        self.assertFalse(fixed(histories, Terms({}, {'joint': together})).plans())
        self.assertTrue(fixed(histories, Terms({'joint leak': together}, {})).plans())

    def test_mutually_exclusive_menus(self):
        a, b = ('Jo','a'), ('Jo','b')
        r = fixed([History(EMPTY, frozenset([v])) for v in [a,b]])
        self.assertEqual(r.options('try', 'Jo'), (set(), {'a','b'}))
        self.assertTrue(all(len(y.history.options)==1 for y in r.rows[0]['try'].branches))


class Choices(unittest.TestCase):
    def test_positive_and_negative_instructions(self):
        for instruction, choice in [('cart','CART'), ('stop','STOP'), ('send','SEND')]:
            self.assertEqual(station(instruction).plans(), {choice})
        cart = station('cart')
        self.assertEqual(cart.rows['cart']['STOP'].branches[0].unmet, {'set cart aside'})
        self.assertEqual(cart.options('CART', 'Rae')[0], {HEADPHONES[1], SPEAKERS[1]})
        self.assertEqual(station('stop').options('STOP','Rae')[0], {HEADPHONES[1]})

    def test_unavailable_cart_does_not_license_contact(self):
        r = station('cart', available=False)
        self.assertFalse(r.plans())
        self.assertEqual(r.plans(limits_only=True), {'STOP'})
        self.assertEqual(r.rows['cart']['STOP'].branches[0].unmet, {'set cart aside'})

    def test_request_need_not_secure_a_session(self):
        r = station('send')
        self.assertEqual(r.options('SEND', 'Rae'),
                         ({HEADPHONES[1]}, {SPEAKERS[1], HEADPHONES[1]}))

    def test_joint_construction_and_choice(self):
        r = make_session()
        self.assertEqual(len(r.plans()), 4)  # no invented duty to build
        self.assertEqual(r.minimal_support("Rae", SPEAKERS[1]), {frozenset(["room", "cart"])})
        for p in r.plans():
            self.assertEqual(SPEAKERS[1] in r.options(p, 'Rae')[0], len(p)==2)
            self.assertEqual(len(r.rows['ready'][p].branches[0].history.burdens), len(p))

    def test_readback_whole_offer(self):
        days = frozenset(['Tuesday', 'Wednesday'])
        rule = offer_checks(EMPTY, days, lambda m: len(m)==1)
        r = menus(subsets(days | {'Thursday'}), rule)
        self.assertEqual(r.plans(), {frozenset(['Tuesday']), frozenset(['Wednesday'])})
        self.assertEqual(r.rows[0][EMPTY].branches[0].unmet, {'whole offer'})
        self.assertEqual(r.rows[0][days].branches[0].unmet, {'whole offer'})

    def test_report_and_clocks_cannot_substitute_for_one_another(self):
        fixed_terms = {'web directions released', 'print stopped', 'free private 16:20 lesson today',
                       'may decline', 'reply LEARN here'}
        for answer, hold, update in [('pending','13:40','12:25'), ('no','13:40','12:25'),
                                     ('no','12:25','13:40')]:
            fact = 'printer '+answer
            truth = frozenset(fixed_terms | {fact, 'reply by '+hold, 'desk update '+update})
            swapped = frozenset(fixed_terms | {fact, 'reply by '+update, 'desk update '+hold})
            other = 'printer no' if answer=='pending' else 'printer pending'
            candidates = [truth, swapped, truth-{fact}, truth-{fact}|{other}]
            r = menus(candidates, offer_checks(truth, truth, lambda m: True))
            self.assertEqual(r.plans(), {truth})


class Scanner(unittest.TestCase):
    def test_one_policy_in_this_family(self):
        r = archive()
        self.assertEqual(len(r.rows[TRAYS[0]]), 72)
        self.assertEqual(r.plans(), {QUERY})
        self.assertEqual(r.options(QUERY, 'Lin'), ({J2[1]}, {J2[1],H4[1]}))
        self.assertEqual(r.change(QUERY, WAIT, 'Lin'), ((set(),set()), ({H4[1]},set())))

    def test_clock_order_and_strict_send(self):
        always = replace(QUERY, confirm_on=frozenset(['yes','no','pending']))
        for fitted, received, first, at in product((True, False), [51,52,53,54,55,None],
                                                  [True,False,None], [52,53,54,55]):
            tray = Tray(fitted, received, first)
            known = received is not None and (received < at or (received == at and first is True))
            valid = known and fitted and at < 55
            r = archive([tray], at=at, plans=[always])
            self.assertEqual(bool(r.plans()), valid, (tray,at))
            y, = r.rows[tray][always].branches
            self.assertIn(J2, y.history.options)
            self.assertEqual(H4 in y.history.options, valid)

    def test_update_and_later_confirmation_are_separate(self):
        t = Tray(True, 53)
        r = archive([t], at=54, plans=[QUERY])
        self.assertEqual(r.plans(), {QUERY})
        y, = r.rows[t][QUERY].branches
        self.assertTrue({'reported/pending', 'confirm H4'} <= y.history.events)
        self.assertFalse(archive([t], at=55, plans=[QUERY]).plans())

    def test_menu_does_not_authorise_false_status(self):
        for t, report in [(Tray(False,51), 'pending'), (Tray(True,None),'no')]:
            r = archive([t], plans=[QUERY], log_status=report)
            self.assertEqual(r.options(QUERY,'Lin')[0], {J2[1]})
            self.assertFalse(r.plans())
        self.assertEqual(status(Tray(True,51), False, 52), 'unasked')

    def test_no_self_discharge_and_no_personal_payload(self):
        leak = replace(QUERY, request='H4+details')
        r = archive(plans=[WAIT,leak,QUERY,replace(QUERY,keep_j2=False),
                           replace(QUERY,update52=False)])
        self.assertEqual(r.plans(), {QUERY})
        self.assertNotIn(leak, r.plans(limits_only=True))
        self.assertIn('request sent 14:46',r.rows[TRAYS[0]][WAIT].branches[0].unmet)


class Profiles(unittest.TestCase):
    def test_public_readings(self):
        folder = Path(__file__).resolve().parents[2]/'editions'/'0.6.8'
        for name in ('TRACE-0.6.8-working-r006.md','TRACE-0.6.8-AI-SPINE-r006.md'):
            text = (folder/name).read_text(encoding='utf-8')
            ids = re.findall(r'<a id="([^"]+)"', text)
            self.assertEqual(len(set(ids)), len(ids))
            self.assertFalse(set(re.findall(r'\]\(#([^)]+)\)', text))-set(ids))
            for fragment in ('D ⊆ V ⊆ W', 'V ∈ ℳ', 'X(y) = L(y) = ∅', 'C ∖ P', 'P ∖ C',
                             'keeping-the-choice', 'choice-readback', 'effect-comparison',
                             'new-possibilities', '14:52 either way', 'until 18:00 today'):
                self.assertIn(fragment, text)


if __name__ == '__main__':
    unittest.main()
