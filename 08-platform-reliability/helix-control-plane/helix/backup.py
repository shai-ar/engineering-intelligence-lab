"""Authenticated, bounded offline snapshots of one HELIX reservation database."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
import argparse
from contextlib import closing
import json
import os
from pathlib import Path
import re
import sqlite3
import stat
import sys
import tempfile
import time

MAGIC = b"HELIX-SQLITE-1\x00"
LIMIT = 16 * 1024 * 1024


def _check(condition):
    if not condition:
        raise ValueError("invalid backup state")


def _validate(db):
    db.execute("PRAGMA trusted_schema=OFF")
    db.execute("PRAGMA query_only=ON")
    db.execute("PRAGMA temp_store=MEMORY")
    deadline = time.monotonic() + 5
    db.set_progress_handler(lambda: int(time.monotonic() > deadline), 1000)
    schema = db.execute("SELECT type,name FROM sqlite_schema WHERE sql IS NOT NULL")
    _check(sorted(schema) == [("table", "inventory"), ("table", "reservations")])
    _check(db.execute("PRAGMA integrity_check(1)").fetchone() == ("ok",))
    inventory = db.execute("SELECT * FROM inventory LIMIT 2").fetchall()
    _check(len(inventory) == 1 and inventory[0][0] == "room-101")
    count = 0
    for booking, _, customer, item, response in db.execute("SELECT * FROM reservations LIMIT 21"):
        _check(item == "room-101" and json.loads(response) == {
            "booking_id": booking, "customer_id": customer,
            "item_id": item, "state": "confirmed",
        })
        count += 1
    _check(inventory == [("room-101", 20 - count)] and count <= 20)


def _snapshot(path):
    deadline = time.monotonic() + 10

    def progress(status, remaining, total):
        _check(total * page_size <= LIMIT and time.monotonic() < deadline)

    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True, timeout=2)) as source:
        source.execute("PRAGMA trusted_schema=OFF")
        page_size = source.execute("PRAGMA page_size").fetchone()[0]
        _check(source.execute("PRAGMA page_count").fetchone()[0] * page_size <= LIMIT)
        with closing(sqlite3.connect(":memory:")) as snapshot:
            source.backup(snapshot, pages=64, progress=progress)
            _validate(snapshot)
            return snapshot.serialize()


def _publish(target, payload, restore):
    with tempfile.NamedTemporaryFile(dir=target.parent) as stage:
        stage.write(payload)
        stage.flush()
        os.fsync(stage.fileno())
        if restore:
            uri = Path(stage.name).as_uri() + "?mode=ro&immutable=1"
            with closing(sqlite3.connect(uri, uri=True)) as db:
                _validate(db)
            for suffix in ("-wal", "-shm", "-journal"):
                _check(not os.path.lexists(str(target) + suffix))
        # Same-directory hard link atomically refuses existing files, including symlinks.
        os.link(stage.name, target)
    directory = os.open(target.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def transfer(operation, source, target, tenant, key):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    _check(operation in ("backup", "restore") and len(key) == 32)
    _check(re.fullmatch(r"[a-z][a-z0-9_-]{0,47}", tenant))
    source, target = Path(source).absolute(), Path(target).absolute()
    for folder in (source.parent, target.parent):
        info = folder.lstat()
        _check(stat.S_ISDIR(info.st_mode) and info.st_uid == os.geteuid()
               and not info.st_mode & 0o077)
    metadata = source.lstat()
    _check(stat.S_ISREG(metadata.st_mode) and metadata.st_size <= LIMIT + 128)
    cipher = AESGCM(key)
    context = MAGIC + tenant.encode("ascii")
    if operation == "backup":
        nonce = os.urandom(12)
        payload = MAGIC + nonce + cipher.encrypt(nonce, _snapshot(source), context)
    else:
        with source.open("rb") as stream:
            raw = stream.read(LIMIT + 129)
        _check(raw.startswith(MAGIC) and len(raw) <= LIMIT + len(MAGIC) + 28)
        start = len(MAGIC)
        payload = cipher.decrypt(raw[start:start+12], raw[start+12:], context)
    _publish(target, payload, operation == "restore")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("backup", "restore"))
    parser.add_argument("source")
    parser.add_argument("target")
    parser.add_argument("--tenant", required=True)
    args = parser.parse_args()
    try:
        _check(not sys.stdin.isatty())
        transfer(args.operation, args.source, args.target, args.tenant, sys.stdin.buffer.read(33))
    except Exception:
        print("Snapshot operation rejected or unavailable", file=sys.stderr)
        return 1
    print(json.dumps({"operation": args.operation, "verified": True}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
