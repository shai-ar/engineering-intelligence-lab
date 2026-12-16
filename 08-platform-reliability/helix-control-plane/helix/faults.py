"""Reversible, process-local fault control for the isolated loopback exercise."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
import hashlib
import json
import os
import time
from collections import OrderedDict


class FaultGateway:
    """Caller holds the server state lock throughout admission and verification."""

    def __init__(self):
        self.until = 0
        self.history = OrderedDict()

    def current(self, state):
        if self.until <= time.monotonic() or self.stopped():
            state.update(reject=False, delay_ms=0)
        return state["reject"], state["delay_ms"]

    @staticmethod
    def stopped():
        return (os.getenv("HELIX_TEST_MODE") != "1"
                or os.getenv("HELIX_STOP", "0") != "0"
                or os.getenv("HELIX_STOP_RESERVATIONS", "0") != "0")

    def execute(self, state, change, key, request_id, dry_run=False):
        now = time.monotonic()
        before = self.current(state)
        desired = (change["reject"], change["delay_ms"])
        if (type(desired[0]) is not bool or type(desired[1]) is not int
                or not 0 <= desired[1] <= 5000 or set(change) != {"reject", "delay_ms"}):
            raise ValueError("invalid change")
        reset = desired == (False, 0)
        digest = hashlib.sha256(key.encode()).hexdigest()
        prior = self.history.get(digest)
        event = dict(event="lab_fault", actor="loopback-peer", tenant="lab",
                     target="reservations", operation="reset" if reset else "inject",
                     policy="isolated-loopback-v1", approval="test-mode",
                     execution_id=request_id, timestamp=time.time(), verification=False)
        if not reset and self.stopped():
            status, outcome = 403, "stopped"
        elif dry_run:
            status, outcome = 200, "dry-run"
        elif prior is not None:
            status, outcome = (200, "replayed") if prior == desired else (409, "conflict")
        elif not reset and before != (False, 0) and desired != before:
            status, outcome = 409, "active-fault"
        elif not reset and len(self.history) >= 1024:
            status, outcome = 429, "quota"
        else:
            previous_deadline = self.until
            try:
                if desired != before:
                    self.until = 0 if reset else now + 30
                state.update(change)
                if self.current(state) != desired or time.monotonic() - now > 1:
                    raise RuntimeError("verification failed")
                event.update(verification=True, decision="allow", outcome="applied")
                print(json.dumps(event), flush=True)
                if len(self.history) < 1024:
                    self.history[digest] = desired
                return 200, "applied"
            except Exception:
                self.until = previous_deadline
                state.update(reject=before[0], delay_ms=before[1])
                raise
        event.update(decision="allow" if status == 200 else "deny", outcome=outcome)
        print(json.dumps(event), flush=True)
        return status, outcome
