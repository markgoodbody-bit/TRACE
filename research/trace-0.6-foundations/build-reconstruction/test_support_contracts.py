"""Regression cases for action availability, partial timing evidence and shared inputs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from simulator import delivery_route, simulate_scenario, support


class SupportContracts(unittest.TestCase):
    def test_unavailable_fallback_is_never_a_policy(self):
        scenario = json.loads(Path(__file__).with_name("scenario.example.json").read_text())
        scenario["capacity"] = 1
        self.assertEqual(simulate_scenario(scenario)["result"]["policies"], [["direct", "direct"]])
        one_world = [{"direct": False, "f1": True, "f2": True, "prob": "1"}]
        self.assertEqual(support(one_world, "late", 1)["policies"], [["direct"]])
        self.assertEqual(support(one_world, "late", 1)["success"], "0")

    def test_each_known_deadline_can_rule_out_delivery(self):
        for due, hard, cause in [
            (None, 30, "at or after the strict hardening boundary 30"),
            (29, None, "later than the inclusive due time 29"),
        ]:
            with self.subTest(due=due, hard=hard):
                result = delivery_route(acknowledgement_time=1, delivery_time=30,
                    backup_available=False, backup_cancelled_before_delivery=False,
                    backup_time=None, due_time=due, hardening_time=hard)
                self.assertEqual(result["status"], "NOT_SUPPORTED_IN_MODEL")
                self.assertEqual(result["reason"], f"Primary delivery at 30 is {cause}.")

    def test_each_available_delivery_has_its_own_failure_reason(self):
        sample = dict(acknowledgement_time=None, delivery_time=31, backup_available=True,
                      backup_cancelled_before_delivery=False, backup_time=30,
                      due_time=30, hardening_time=30)
        primary = ("Primary delivery at 31 is later than the inclusive due time 30 "
                   "and at or after the strict hardening boundary 30.")
        backup = "Backup delivery at 30 is at or after the strict hardening boundary 30."
        result = delivery_route(**sample)
        self.assertEqual(result["status"], "NOT_SUPPORTED_IN_MODEL")
        self.assertEqual(result["reason"], f"{primary} {backup}")
        sample["backup_cancelled_before_delivery"] = True
        self.assertEqual(delivery_route(**sample)["reason"], primary)

    def test_unknown_second_route_can_still_matter(self):
        result = delivery_route(acknowledgement_time=1, delivery_time=30,
            backup_available=True, backup_cancelled_before_delivery=False,
            backup_time=None, due_time=None, hardening_time=30)
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertEqual(result["reason"], "due or hardening time unavailable")

    def test_conflicting_capacity_entries_have_no_numerical_result(self):
        fixture = Path(__file__).with_name("scenario.example.json").read_text()
        for a, b in [(1, 2), (2, 1)]:
            with self.subTest(first=a), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "inputs.json"
                path.write_text(fixture.replace('"capacity": 2', f'"capacity": {a}, "capacity": {b}'))
                result = subprocess.run([sys.executable, str(Path(__file__).with_name("simulator.py")),
                                         "--input", str(path)], text=True, capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("duplicate JSON field: capacity", result.stderr)
                self.assertEqual(result.stdout, "")

    def test_numeric_and_quoted_probabilities_agree_exactly(self):
        cli = str(Path(__file__).with_name("simulator.py"))
        worlds = [
            ("0.49999999999999999", "0.50000000000000001",
             "50000000000000001/100000000000000000"),
            ("0.12345678901234567", "0.87654321098765433",
             "87654321098765433/100000000000000000"),
        ]
        for direct, fallback, expected in worlds:
            for quoted in (False, True):
                with self.subTest(direct=direct, quoted=quoted), tempfile.TemporaryDirectory() as folder:
                    def token(value):
                        return json.dumps(value) if quoted else value

                    scenario = (
                        '{"worlds":[{"direct":true,"f1":false,"f2":false,"prob":'
                        + token(direct)
                        + '},{"direct":false,"f1":true,"f2":true,"prob":'
                        + token(fallback)
                        + '}],"observation_time":2,"action_deadline":1,"capacity":2,"fallback_units":2}'
                    )
                    path = Path(folder) / "scenario.json"
                    path.write_text(scenario, encoding="utf-8")
                    raw = subprocess.check_output([sys.executable, cli, "--input", str(path)], text=True)
                    result = json.loads(raw)["result"]
                    self.assertEqual(result["policies"], [["fallback"]])
                    self.assertEqual(result["success"], expected)
