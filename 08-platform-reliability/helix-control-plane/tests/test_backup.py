# Copyright © 2026 Shailesh Arora. All rights reserved.
from importlib.util import find_spec
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from helix.backup import transfer
from helix.store import ReservationStore


@unittest.skipUnless(find_spec("cryptography"), "optional encrypted snapshot dependency unavailable")
class Recovery(unittest.TestCase):
    def setUp(self):
        self.home = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.source = self.home / "db"
        self.archive = self.home / "archive"
        self.target = self.home / "restore"
        self.store = ReservationStore(self.source)
        # Public ascending byte sequence for deterministic tests only.
        self.vector = bytes(range(32))

    def test_wal_replay_and_create_only(self):
        with self.store.connect() as connection:
            connection.execute("SELECT count(*) FROM reservations").fetchone()
            expected, replay = self.store.reserve("sample", "customer-record", "room-101")
            self.assertFalse(replay)
            transfer("backup", self.source, self.archive, "lab", self.vector)
        self.assertNotIn(b"customer-record", self.archive.read_bytes())
        transfer("restore", self.archive, self.target, "lab", self.vector)
        self.assertEqual(self.target.stat().st_mode & 0o777, 0o600)
        restored = ReservationStore(self.target)
        self.assertEqual(restored.reserve("sample", "customer-record", "room-101"), (expected, True))
        self.assertEqual(restored.remaining("room-101"), 19)
        with self.assertRaises(FileExistsError):
            transfer("restore", self.archive, self.target, "lab", self.vector)

    def test_authenticated_restore(self):
        from cryptography.exceptions import InvalidTag
        transfer("backup", self.source, self.archive, "lab", self.vector)
        for tenant, vector in (("other", self.vector), ("lab", self.vector[::-1])):
            with self.assertRaises(InvalidTag):
                transfer("restore", self.archive, self.target, tenant, vector)
        data = bytearray(self.archive.read_bytes())
        data[-1] ^= 1
        self.archive.write_bytes(data)
        with self.assertRaises(InvalidTag):
            transfer("restore", self.archive, self.target, "lab", self.vector)
        self.assertFalse(self.target.exists())

    def test_inconsistent_inventory_rejected(self):
        with self.store.connect() as connection:
            connection.execute("UPDATE inventory SET available=0")
        with self.assertRaises(ValueError):
            transfer("backup", self.source, self.archive, "lab", self.vector)
        self.assertFalse(self.archive.exists())

    def test_cli_rejects_invalid_input_privately(self):
        result = subprocess.run([sys.executable, "-B", "-m", "helix.backup", "backup",
                                 str(self.source), str(self.archive), "--tenant", "lab"],
                                input=b"invalid-input", capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr, b"Snapshot operation rejected or unavailable\n")
        self.assertFalse(self.archive.exists())
