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
        for due, hard in [(None, 30), (29, None)]:
            with self.subTest(due=due, hard=hard):
                result = delivery_route(acknowledgement_time=1, delivery_time=30,
                    backup_available=False, backup_cancelled_before_delivery=False,
                    backup_time=None, due_time=due, hardening_time=hard)
                self.assertEqual(result["status"], "NOT_SUPPORTED_IN_MODEL")

    def test_unknown_second_route_can_still_matter(self):
        result = delivery_route(acknowledgement_time=1, delivery_time=30,
            backup_available=True, backup_cancelled_before_delivery=False,
            backup_time=None, due_time=None, hardening_time=30)
        self.assertEqual(result["status"], "UNKNOWN")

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
