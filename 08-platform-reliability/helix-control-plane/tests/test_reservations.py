import concurrent.futures
import tempfile
import unittest
from pathlib import Path
from helix.store import ReservationStore, Conflict, SoldOut, ValidationError
from helix.release_gate import decision


class ReservationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = ReservationStore(str(Path(self.tmp.name) / "test.db"))

    def test_replay_does_not_consume_inventory(self):
        a, replay = self.store.reserve("key-1", "customer", "room-101")
        b, second_replay = self.store.reserve("key-1", "customer", "room-101")
        self.assertFalse(replay)
        self.assertTrue(second_replay)
        self.assertEqual(a, b)
        self.assertEqual(self.store.remaining("room-101"), 19)

    def test_changed_request_rejected(self):
        self.store.reserve("key-1", "customer", "room-101")
        with self.assertRaises(Conflict):
            self.store.reserve("key-1", "other", "room-101")
        self.assertEqual(self.store.remaining("room-101"), 19)

    def test_parallel_never_oversells(self):
        def reserve(i):
            try:
                self.store.reserve(f"key-{i}", f"customer-{i}", "room-101")
                return True
            except SoldOut:
                return False
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            results = list(pool.map(reserve, range(45)))
        self.assertEqual(sum(results), 20)
        self.assertEqual(self.store.remaining("room-101"), 0)

    def test_missing_inventory_rejected(self):
        with self.assertRaises(SoldOut):
            self.store.reserve("key-1", "customer", "missing")

    def test_invalid_key_rejected(self):
        with self.assertRaises(ValidationError):
            self.store.reserve("", "customer", "room-101")

    def test_release_gate(self):
        self.assertTrue(decision(99.9, 43200, 4, 10)["allow"])
        self.assertFalse(decision(99.9, 43200, 30, 20)["allow"])
        with self.assertRaises(ValueError):
            decision(101, 100, 0, 0)


if __name__ == "__main__":
    unittest.main()
