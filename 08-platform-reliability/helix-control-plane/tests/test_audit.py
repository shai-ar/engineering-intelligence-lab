# Copyright © 2026 Shailesh Arora. All rights reserved.
import tempfile
import unittest
from pathlib import Path

from scripts.audit import inspect_source


class AuditTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.path = self.root / "private.md"

    def test_findings_are_redacted(self):
        self.path.write_text("AI" + "-generated\n" + "ghp_" + "x" * 24)
        report = inspect_source(self.root)
        self.assertEqual(len(report["findings"]), 2)
        for value in ("private", "xxxx", "ghp_"):
            self.assertNotIn(value, str(report))

    def test_clean_digest_tracks_changes(self):
        self.path.write_text("Operational verification")
        report = inspect_source(self.root)
        self.assertEqual(report["findings"], [])
        self.path.write_text("Updated verification")
        self.assertNotEqual(report["sha256"], inspect_source(self.root)["sha256"])

    def test_incomplete_scan_fails_closed(self):
        for content in (b"\x00", b"\xff", b"x" * (2**20 + 1)):
            self.path.write_bytes(content)
            with self.assertRaises(ValueError):
                inspect_source(self.root)
        (self.root / "link").symlink_to(self.path)
        with self.assertRaises(ValueError):
            inspect_source(self.root)
