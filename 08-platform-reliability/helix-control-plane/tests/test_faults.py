import os
import unittest
from unittest.mock import patch

from helix.faults import FaultGateway


class FaultPolicy(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, HELIX_TEST_MODE="1", HELIX_STOP="0",
                                     HELIX_STOP_RESERVATIONS="0"))
        self.enterContext(patch("builtins.print"))
        self.gateway = FaultGateway()
        self.off = dict(reject=False, delay_ms=0)
        self.on = dict(reject=True, delay_ms=0)
        self.state = self.off.copy()

    def apply(self, change, key="a", dry=False):
        return self.gateway.execute(self.state, change, key, "request", dry)

    def test_expiry_and_replay(self):
        with patch("helix.faults.time.monotonic", return_value=100):
            self.assertEqual(self.apply(self.on, dry=True)[1], "dry-run")
            self.assertEqual(self.state, self.off)
            self.assertEqual(self.apply(self.on)[1], "applied")
            self.assertEqual(self.apply(self.off)[0], 409)
        with patch("helix.faults.time.monotonic", return_value=131):
            self.assertEqual(self.apply(self.on)[1], "replayed")
            self.assertEqual(self.state, self.off)

    def test_stop(self):
        self.apply(self.on)
        os.environ["HELIX_STOP"] = "1"
        self.assertEqual(self.apply(self.on, "b")[0], 403)
        self.assertEqual(self.state, self.off)

    def test_audit_failure_rolls_back(self):
        with patch("builtins.print", side_effect=OSError):
            with self.assertRaises(OSError):
                self.apply(self.on)
        self.assertEqual(self.state, self.off)
        self.assertFalse(self.gateway.history)
