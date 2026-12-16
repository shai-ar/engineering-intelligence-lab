"""Transactional local reference store: one writer, atomic inventory and replay."""
import json
import sqlite3
import uuid
from contextlib import contextmanager


class Conflict(Exception):
    pass


class SoldOut(Exception):
    pass


class ValidationError(Exception):
    pass


class ReservationStore:
    def __init__(self, path):
        self.path = path
        self.initialize()

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=15, isolation_level=None)
        db.execute("PRAGMA busy_timeout=15000")
        db.execute("PRAGMA journal_mode=WAL")
        try:
            yield db
        finally:
            db.close()

    def initialize(self):
        with self.connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS inventory (
                  item_id TEXT PRIMARY KEY, available INTEGER NOT NULL CHECK(available >= 0)
                );
                CREATE TABLE IF NOT EXISTS reservations (
                  booking_id TEXT PRIMARY KEY, idem_key TEXT NOT NULL UNIQUE,
                  customer_id TEXT NOT NULL, item_id TEXT NOT NULL,
                  response TEXT NOT NULL
                );
            """)
            db.execute("INSERT OR IGNORE INTO inventory(item_id,available) VALUES ('room-101',20)")

    def reserve(self, idem_key, customer_id, item_id):
        if not all(isinstance(s, str) and 1 <= len(s) <= 128 for s in (idem_key, customer_id, item_id)):
            raise ValidationError("key, customer and item must be nonempty strings <= 128 characters")
        with self.connect() as db:
            try:
                db.execute("BEGIN IMMEDIATE")
                prior = db.execute("SELECT customer_id,item_id,response FROM reservations WHERE idem_key=?", (idem_key,)).fetchone()
                if prior:
                    if (prior[0], prior[1]) != (customer_id, item_id):
                        raise Conflict("idempotency key already bound to another request")
                    db.execute("COMMIT")
                    return json.loads(prior[2]), True
                updated = db.execute("UPDATE inventory SET available=available-1 WHERE item_id=? AND available>0", (item_id,))
                if updated.rowcount != 1:
                    raise SoldOut("inventory unavailable")
                result = {"booking_id": str(uuid.uuid4()), "customer_id": customer_id, "item_id": item_id, "state": "confirmed"}
                db.execute("INSERT INTO reservations VALUES (?,?,?,?,?)", (result["booking_id"], idem_key, customer_id, item_id, json.dumps(result)))
                db.execute("COMMIT")
                return result, False
            except Exception:
                if db.in_transaction:
                    db.execute("ROLLBACK")
                raise

    def remaining(self, item_id):
        with self.connect() as db:
            row = db.execute("SELECT available FROM inventory WHERE item_id=?", (item_id,)).fetchone()
            return row[0] if row else None
