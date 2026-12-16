import json
import unittest
from unittest.mock import patch
from helix.capacity import required_workers, wait_probability
from helix.live_gate import evaluate, prometheus_scalar


class CapacityTests(unittest.TestCase):
    def test_idle_queue(self):
        self.assertEqual(wait_probability(0, 10, 1), 0)

    def test_saturated_queue(self):
        self.assertEqual(wait_probability(20, 10, 2), 1)

    def test_monotonic_staffing(self):
        low = required_workers(15, 10, 100, .95)
        high = required_workers(45, 10, 100, .95)
        self.assertGreater(high["workers"], low["workers"])
        self.assertGreaterEqual(low["predicted_queue_deadline_success"], .95)

    def test_unachievable(self):
        with self.assertRaises(ValueError):
            required_workers(100, 10, 50, .99, max_workers=2)

    def test_release_gate_values(self):
        self.assertTrue(evaluate(10000, 2, 99.9, 3)["allow"])
        self.assertFalse(evaluate(10000, 8, 99.9, 3)["allow"])
        with self.assertRaises(ValueError):
            evaluate(0, 0, 99.9)

    @patch("helix.live_gate.http.client.HTTPConnection")
    def test_prometheus_parser(self, connect):
        response = connect.return_value.getresponse.return_value
        response.status = 200
        response.headers.get_content_type.return_value = "application/json"
        def query():
            return prometheus_scalar("http://localhost:9090", "sum(up)", at=123)
        for sample in ([0, "42"], [123, "NaN"], [123, True], [], [123, "42"]):
            response.read.return_value = json.dumps({"status": "success", "data": {
                "resultType": "vector", "result": [{"value": sample}]}}).encode()
            if sample == [123, "42"]:
                self.assertEqual(query(), 42)
            else:
                with self.assertRaises(ValueError):
                    query()
        response.status = 302
        with self.assertRaises(ValueError):
            query()
        connect.return_value.close.assert_called()

    @patch("helix.live_gate.http.client.HTTPConnection")
    def test_destination(self, connect):
        with self.assertRaises(ValueError):
            prometheus_scalar("https://example.invalid", "sum(up)")
        connect.assert_not_called()

    def test_policy_numbers(self):
        from helix.release_gate import decision
        for bad in (float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                decision(99.9, bad, 0, 0)
            with self.assertRaises(ValueError):
                evaluate(1000, 0, 99.9, bad)
        self.assertTrue(evaluate(1000, 1, 99.9)["allow"])
        self.assertTrue(decision(99.9, 1000, 0, 1)["allow"])


    def test_numeric_limits(self):
        for value in (float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                required_workers(1, 10, value, .95)
            with self.assertRaises(ValueError):
                wait_probability(value, 10, 1)
        with self.assertRaises(ValueError):
            required_workers(1e308, 1e-300, 10, .95)

    def test_minimum_workers_matches_queue_formula(self):
        for load in (1, 2.5, 5, 120.5):
            n = required_workers(load, 1, 0, .95)["workers"]
            self.assertLessEqual(wait_probability(load, 1, n), .05)
            self.assertGreater(wait_probability(load, 1, n - 1), .05)

    def test_live_gate_refuses_stale_or_ambiguous_scrapes(self):
        from helix.live_gate import main
        for values, expected in (([2], 3), ([1, 1, 61], 3), ([1, 1, 3, 1000, 0], 0)):
            with patch("sys.argv", ["gate", "--prometheus-url", "http://127.0.0.1:9090"]), \
                 patch("helix.live_gate.prometheus_scalar", side_effect=values), \
                 patch("builtins.print"), self.assertRaises(SystemExit) as result:
                main()
            self.assertEqual(result.exception.code, expected)


if __name__ == "__main__":
    unittest.main()
