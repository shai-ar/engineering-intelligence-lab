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

    def test_prometheus_parser(self):
        class FakeResponse:
            def __enter__(self): return self
            def __exit__(self, *args): return None
            def read(self, n): return json.dumps({"status": "success", "data": {"resultType": "vector", "result": [{"value": [0, "42"]}]}}).encode()
        with patch("urllib.request.urlopen", return_value=FakeResponse()):
            self.assertEqual(prometheus_scalar("http://localhost:9090", "sum(up)"), 42)


if __name__ == "__main__":
    unittest.main()
