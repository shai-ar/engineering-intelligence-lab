# Copyright © 2026 Shailesh Arora. All rights reserved.
import json
import unittest

from helix.intelligence import analyze


def sample(i, **kwargs):
    row = dict(id=str(i), tenant="lab", service="db", region="west", ts=i * 60,
               requests=10000, errors=0, utilization=0.25, change=False)
    return row | kwargs


class IntelligenceTests(unittest.TestCase):
    def test_graph_and_window(self):
        rows = [sample(i) for i in range(5)] + [sample(5, errors=20, change=True)]
        graph = {"api": ["db"], "web": ["api"], "db": ["web"]}
        result = analyze(rows + rows, graph, 300)
        self.assertEqual(result["duplicates"], 6)
        self.assertEqual(result, analyze(rows[::-1] * 2, graph, 300))
        rec, = result["recommendations"]
        self.assertEqual(rec["potential_blast_radius"], ["api", "db", "web"])
        self.assertTrue(rec["evidence"]["anomalous"])
        self.assertEqual(rec["evidence"]["projected_requests_to_budget_exhaustion"], 40000)
        json.dumps(result, allow_nan=False)

    def test_stale_and_idle(self):
        for rows, now in [([sample(0, errors=50)], 301), ([sample(0, requests=0)], 0)]:
            result = analyze(rows, {}, now)
            self.assertEqual(result["regions"][0]["health"], "unknown")
            self.assertFalse(result["recommendations"])

    def test_boundaries(self):
        for rows in [[sample(0), sample(0, errors=4)], [sample(0), sample(1, tenant="other")],
                     [sample(2)]]:
            with self.assertRaises(ValueError):
                analyze(rows, {}, 60)

    def test_capacity_and_recovery(self):
        rows = [sample(i, utilization=i / 4) for i in range(3)]
        region = analyze(rows, {}, 120)["regions"][0]
        self.assertEqual(region["projected_seconds_to_capacity"], 120)
        self.assertFalse(region["recovery_observed"])
        self.assertTrue(analyze([sample(i) for i in range(3)], {}, 120)
                        ["regions"][0]["recovery_observed"])
