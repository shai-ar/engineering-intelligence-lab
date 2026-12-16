# Copyright © 2026 Shailesh Arora. All rights reserved.
import json
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from helix.telemetry import LIMIT, Rejected, run

NOW = 100000


def event(**changes):
    return dict(dict(service="api", tenant="lab", id="a", region="west", ts=NOW,
                     requests=1000, errors=10, utilization=.75, change=False), **changes)


def batch(*events, graph=None):
    return json.dumps(dict(samples=events, dependencies=graph or {"api": []})).encode()


class Gateway(unittest.TestCase):
    def test_isolation(self):
        for changes in (dict(tenant="other"), dict(role="admin"), dict(service="../api"),
                        dict(change=1), dict(requests=True), dict(errors=-1),
                        dict(errors=1001), dict(ts=NOW+1), dict(ts=0),
                        dict(utilization=float("nan")), dict(region="<script>"),
                        dict(id="execute()"), dict(approval=True)):
            with self.subTest(changes=changes), self.assertRaises(Rejected):
                run(batch(event(**changes)), "lab", NOW)

    def test_limits(self):
        for raw in (b" "*(LIMIT+1), b"["*5000, b'{"a":1,"a":2}', b"\xff", batch(),
                    batch(*[event()]*2049), batch(event(), graph={"api":["unknown"]}),
                    batch(event(), event(errors=1)), batch(event(), event(id="b"))):
            with self.assertRaises(Rejected):
                run(raw, "lab", NOW)

    @patch("helix.telemetry.analyze")
    def test_fail_closed(self, analyze):
        run(batch(event()), "lab", NOW)
        run(batch(event(ts=NOW-301)), "lab", NOW, "recommend")
        run(batch(event(), graph={"api":["db"],"db":[]}), "lab", NOW, "recommend")
        for mode in ("execute", "auto", "approve"):
            with self.assertRaises(Rejected):
                run(batch(event()), "lab", NOW, mode)
        analyze.assert_not_called()

    def test_replay_and_concurrency(self):
        raw = batch(event(), event())
        with ThreadPoolExecutor(8) as pool:
            reports = list(pool.map(lambda _: run(raw, "lab", NOW, "recommend"), range(32)))
        self.assertTrue(all(report == reports[0] for report in reports))
        self.assertEqual(reports[0]["duplicates"], 1)
        self.assertIn("analysis", reports[0])
        self.assertEqual(reports[0]["execution"], "disabled")

    def test_errors_do_not_echo_input(self):
        result = subprocess.run([sys.executable, "-B", "-m", "helix.telemetry", "lab"],
                                input=b"untrusted-payload", capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 1)
        self.assertFalse(result.stdout)
        self.assertNotIn(b"untrusted", result.stderr)

    def test_cli(self):
        import time
        now = int(time.time())
        raw = batch(event(ts=now), event(ts=now, service="web", id="b", errors=0),
                    graph={"web":["api"], "api":[]})
        for mode in ("observe", "recommend"):
            result = subprocess.run([sys.executable, "-B", "-m", "helix.telemetry", "lab", mode],
                                    input=raw, capture_output=True, timeout=5, check=True)
            data = json.loads(result.stdout)
            self.assertEqual(data["mode"], mode)
            if mode == "observe":
                self.assertNotIn("analysis", data)
            else:
                rec, = data["analysis"]["recommendations"]
                self.assertEqual(rec["potential_blast_radius"], ["api", "web"])
