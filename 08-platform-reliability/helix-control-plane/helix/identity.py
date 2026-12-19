"""HELIX — Enterprise Reliability Intelligence & Control Plane.

Copyright © 2026 Shailesh Arora. All rights reserved.
"""
from collections import defaultdict, deque
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import ssl
import threading
import time

from .store import ReservationStore


TLS_SETTINGS = ("HELIX_TLS_CERT", "HELIX_TLS_KEY", "HELIX_CLIENT_CA",
                "HELIX_IDENTITIES", "HELIX_TENANT_DIR")
READ = {("GET", "/inventory/room-101")}
ROUTES = {
    "reader": READ,
    "writer": READ | {("POST", "/reservations")},
    "monitor": {("GET", path) for path in ("/healthz", "/readyz", "/metrics")},
}


def unique_fields(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate field")
    return data


def load_policy(raw):
    if len(raw) > 65536:
        raise ValueError("oversized identity policy")
    entries = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_fields)
    if not isinstance(entries, dict) or not 1 <= len(entries) <= 256:
        raise ValueError("invalid identity count")
    for pin, entry in entries.items():
        if (not re.fullmatch("[0-9a-f]{64}", pin)
                or not isinstance(entry, dict) or set(entry) != {"tenant", "actor", "role"}
                or not all(isinstance(value, str) and re.fullmatch("[a-z][a-z0-9-]{0,47}", value)
                           for value in entry.values())
                or entry["role"] not in ROUTES):
            raise ValueError("invalid identity policy")
    return entries


class Gateway:
    def __init__(self, context, entries, directory):
        self.context = context
        self.entries = entries
        self.lock = threading.Lock()
        self.windows = defaultdict(deque)
        tenants = {entry["tenant"] for entry in entries.values()}
        self.stores = {}
        for tenant in sorted(tenants):
            path = directory / (tenant + ".sqlite3")
            if path.is_symlink() or (path.exists() and path.stat().st_nlink != 1):
                raise ValueError("invalid tenant storage")
            self.stores[tenant] = ReservationStore(str(path))

    def authorize(self, certificate, method, path):
        # Only the verified TLS peer supplies the certificate bytes.
        entry = self.entries.get(sha256(certificate).hexdigest()) if certificate else None
        if entry is None:
            return 403, None
        with self.lock:
            now = time.monotonic()
            window = self.windows[entry["tenant"]]
            while window and window[0] <= now - 60:
                window.popleft()
            if len(window) >= 120:
                return 429, entry
            window.append(now)
        return (200 if (method, path) in ROUTES[entry["role"]] else 403), entry


def configure(host, env):
    if not any(name in env for name in TLS_SETTINGS):
        if host != "127.0.0.1" and env.get("HELIX_ISOLATED_LAB") != "1":
            raise ValueError("non-loopback requires mTLS or explicit isolated lab")
        return None
    if (not all(env.get(name) for name in TLS_SETTINGS)
            or env.get("HELIX_ISOLATED_LAB") == "1" or env.get("HELIX_TEST_MODE") == "1"):
        raise ValueError("incomplete or conflicting TLS configuration")
    if os.name != "posix":
        raise ValueError("secure listener requires POSIX storage permissions")
    root = Path(env["HELIX_TENANT_DIR"])
    info = root.stat()
    if (not root.is_absolute() or not root.is_dir() or root.is_symlink()
            or info.st_uid != os.geteuid() or info.st_mode & 0o077):
        raise ValueError("private tenant directory required")
    with open(env["HELIX_IDENTITIES"], "rb") as policy:
        entries = load_policy(policy.read(65537))
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_3
    context.verify_mode = ssl.CERT_REQUIRED
    context.num_tickets = 0
    context.load_verify_locations(cafile=env["HELIX_CLIENT_CA"])
    context.load_cert_chain(env["HELIX_TLS_CERT"], env["HELIX_TLS_KEY"], password=b"")
    return Gateway(context, entries, root)
