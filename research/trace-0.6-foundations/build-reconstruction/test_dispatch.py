import unittest
from dataclasses import replace

from dispatch import DispatchTimeline, evaluate, reversible_notice


class DispatchTests(unittest.TestCase):
    def test_same_acknowledgement_supports_different_actions(self):
        pending = DispatchTimeline()
        confirmed = replace(pending, hold_effective_at=17, dispatch_confirmed_at=18)
        pending_view = evaluate(pending, 18)
        confirmed_view = evaluate(confirmed, 18)
        self.assertEqual(pending_view["planning_acknowledged_at"],
                         confirmed_view["planning_acknowledged_at"])
        self.assertEqual(pending_view["hold"], "UNKNOWN")
        self.assertIn("call the duty line", pending_view["next_action"])
        self.assertEqual(confirmed_view["hold"], "CONFIRMED_BEFORE_RELEASE")
        self.assertIn("plan a usable North option", confirmed_view["next_action"])
        self.assertEqual(pending_view["south_hall"], confirmed_view["south_hall"])

    def test_call_deadline_and_release_boundary_have_separate_jobs(self):
        pending = DispatchTimeline()
        self.assertTrue(evaluate(pending, 22)["duty_line_available"])
        self.assertFalse(evaluate(pending, 23)["duty_line_available"])
        timely = replace(pending, duty_line_called_at=22,
                         hold_effective_at=29, dispatch_confirmed_at=31)
        equal = replace(timely, hold_effective_at=30)
        self.assertEqual(evaluate(timely, 31)["hold"], "CONFIRMED_BEFORE_RELEASE")
        late_view = evaluate(equal, 31)
        self.assertEqual(late_view["hold"], "CONFIRMED_AT_OR_AFTER_RELEASE")
        self.assertIn("North Hall households", late_view["burden_to_check"])

    def test_effect_can_precede_confirmation(self):
        called = DispatchTimeline(duty_line_called_at=22, hold_effective_at=27,
                                  dispatch_confirmed_at=29)
        waiting = evaluate(called, 28)
        self.assertIsNone(waiting["confirmed_effect_at"])
        self.assertEqual(waiting["hold"], "UNKNOWN")
        self.assertIn("seek dispatch confirmation", waiting["next_action"])
        earlier = replace(called, dispatch_confirmed_at=28)
        self.assertEqual(evaluate(earlier, 28)["hold"], "CONFIRMED_BEFORE_RELEASE")
        known = evaluate(called, 29)
        self.assertEqual(known["confirmed_effect_at"], 27)
        self.assertEqual(known["dispatch_confirmed_at"], 29)

    def test_late_authority_and_delayed_warning_change_the_next_action(self):
        ready = DispatchTimeline(planning_request_at=None, planning_acknowledged_at=None)
        self.assertIn("call the duty line", evaluate(ready, 18)["next_action"])
        no_authority = replace(ready, hold_authority_at=32)
        early = evaluate(no_authority, 18)
        self.assertEqual(early["venue_warning_received_at"], 14)
        self.assertIsNone(early["hold_authority_at"])
        self.assertIn("hand off to the duty holder", early["next_action"])
        delayed = replace(DispatchTimeline(), warning_received_at=19)
        self.assertIsNone(evaluate(delayed, 18)["venue_warning_recorded_at"])
        self.assertIn("check the venue's own record", evaluate(delayed, 18)["next_action"])

    def test_missing_readback_after_release_keeps_effect_unknown(self):
        view = evaluate(DispatchTimeline(), 32)
        self.assertEqual(view["hold"], "UNKNOWN")
        self.assertFalse(view["duty_line_available"])
        self.assertIn("check the dispatch outcome", view["next_action"])
        self.assertEqual(view["south_hall"], "continue")

    def test_reject_out_of_order_or_unsupported_events(self):
        for events in (
            {"warning_received_at": 11},
            {"hold_authority_at": 32},
            {"planning_acknowledged_at": 15},
            {"hold_effective_at": 15},
            {"hold_effective_at": 20, "dispatch_confirmed_at": 19},
            {"dispatch_confirmed_at": 18},
            {"duty_line_called_at": True},
        ):
            with self.subTest(events=events), self.assertRaises(ValueError):
                DispatchTimeline(**events)


class ReversibleNoticeTests(unittest.TestCase):
    def test_same_hold_receipt_in_both_histories(self):
        held = dict(dispatch_result="HELD", dispatch_readback_at=32)
        sent = dict(lift_at=27, lift_readback_at=31, dispatch_result="SENT", dispatch_readback_at=32)
        for minute in (16, 17, 18, 27, 28, 30):
            self.assertEqual(reversible_notice(minute, **held), reversible_notice(minute, **sent))
        record = reversible_notice(18, **sent)
        self.assertEqual((record["hold_effective_at"], record["hold_readback_at"]), (17, 18))
        self.assertIsNone(record["instruction_at_dispatch"])

    def test_one_minute_warning_route_has_a_strict_boundary(self):
        early = reversible_notice(28, lift_at=27, lift_readback_at=28)
        edge = reversible_notice(29, lift_at=27, lift_readback_at=29)
        late = reversible_notice(31, lift_at=27, lift_readback_at=31)
        self.assertIn("one-minute channel", early["next_action"])
        self.assertNotEqual(early["next_action"], edge["next_action"])
        self.assertIn("still reachable", edge["next_action"])
        self.assertIn("could still avoid a trip", late["next_action"])
        self.assertIsNone(late["original_notice_at_dispatch"])
        self.assertEqual(late["south_hall"], "continue")

    def test_order_and_actual_dispatch_are_independent_evidence(self):
        for lift, order in ((None, "HOLD"), (27, "SEND_ORIGINAL"), (30, "HOLD"), (31, "HOLD")):
            for outcome in ("HELD", "SENT"):
                with self.subTest(lift=lift, outcome=outcome):
                    args = dict(lift_at=lift, dispatch_result=outcome, dispatch_readback_at=32)
                    self.assertIsNone(reversible_notice(31, **args)["original_notice_at_dispatch"])
                    seen = reversible_notice(32, **args)
                    self.assertEqual(seen["instruction_at_dispatch"], order)
                    self.assertEqual(seen["original_notice_at_dispatch"], outcome)
                    self.assertEqual(seen["south_hall"], "continue")
                    self.assertEqual(seen["hold_readback_at"], 18)

    def test_dispatch_record_can_be_first_evidence_of_reinstatement(self):
        args = dict(lift_at=27, lift_readback_at=34, dispatch_result="SENT", dispatch_readback_at=32)
        self.assertIsNone(reversible_notice(31, **args)["lift_effective_at"])
        seen = reversible_notice(32, **args)
        self.assertEqual(seen["lift_effective_at"], 27)
        self.assertIsNone(seen["lift_readback_at"])
        self.assertEqual(reversible_notice(34, **args)["lift_readback_at"], 34)

    def test_reject_impossible_returns(self):
        for args in (dict(lift_at=17), dict(lift_at=True), dict(lift_readback_at=28),
                     dict(lift_at=27, lift_readback_at=26), dict(dispatch_readback_at=31),
                     dict(dispatch_result="SENT", dispatch_readback_at=29),
                     dict(dispatch_result="DELIVERED")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                reversible_notice(32, **args)


if __name__ == "__main__":
    unittest.main()
