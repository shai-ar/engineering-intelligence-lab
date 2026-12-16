# Copyright © 2026 Shailesh Arora. All rights reserved.
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import readiness


class ReadinessTests(unittest.TestCase):
    def test_inventory(self):
        self.assertTrue(readiness.verify_inventory(readiness.ROOT))

    def test_reject_undeclared_image(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "Dockerfile").write_text((readiness.ROOT / "Dockerfile").read_text())
            (root / "compose.yaml").write_text(
                (readiness.ROOT / "compose.yaml").read_text() + "\n    image: extra:1\n")
            with self.assertRaises(ValueError):
                readiness.inventory(root)

    @patch("scripts.readiness.run_check", return_value=True)
    def test_local_checks_cannot_authorize_release(self, _run):
        report = readiness.evidence()
        self.assertTrue(report["unverified"])
        self.assertEqual(report["release"], "blocked")

    @patch("scripts.readiness.inspect_source", side_effect=ValueError)
    def test_incomplete_audit_denies_release(self, _scan):
        report = readiness.evidence()
        self.assertFalse(report["checks"]["complete_scan"])
        self.assertEqual(report["release"], "blocked")
