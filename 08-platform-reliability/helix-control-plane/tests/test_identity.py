"""Policy and transport configuration checks without private key material."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import ssl
import tempfile
import unittest
from unittest.mock import patch

from helix.identity import configure, load_policy, TLS_SETTINGS


def mapping(actor, tenant, role):
    return {sha256(actor.encode()).hexdigest(): dict(actor=actor, tenant=tenant, role=role)}


class IdentityTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        policy = root / "policy.json"
        policy.write_text(json.dumps(mapping("alpha", "east", "writer") |
                                     mapping("beta", "west", "writer") |
                                     mapping("gamma", "east", "reader") |
                                     mapping("delta", "ops", "monitor")))
        env = dict.fromkeys(TLS_SETTINGS, "/unused")
        env.update(HELIX_IDENTITIES=str(policy), HELIX_TENANT_DIR=str(root))
        with patch.object(ssl.SSLContext, "load_verify_locations") as ca, \
             patch.object(ssl.SSLContext, "load_cert_chain") as pair:
            self.gateway = configure("0.0.0.0", env)
            ca.assert_called_once()
            pair.assert_called_once()

    def test_listener(self):
        self.assertEqual(self.gateway.context.minimum_version, ssl.TLSVersion.TLSv1_3)
        self.assertEqual(self.gateway.context.verify_mode, ssl.CERT_REQUIRED)
        self.assertEqual(self.gateway.context.num_tickets, 0)
        for env in ({}, {"HELIX_TLS_KEY": ""}, {"HELIX_ISOLATED_LAB": "1", "HELIX_TLS_CERT": "x"}):
            with self.assertRaises(ValueError):
                configure("0.0.0.0", env)
        self.assertIsNone(configure("127.0.0.1", {}))
        self.assertIsNone(configure("0.0.0.0", {"HELIX_ISOLATED_LAB": "1"}))

    def test_schema(self):
        for raw in (b'{"x":1,"x":2}', b'{}', b'[]',
                    json.dumps(mapping("alpha", "../east", "reader")).encode(),
                    json.dumps(mapping("alpha", "east", "admin")).encode()):
            with self.assertRaises(ValueError):
                load_policy(raw)

    def test_permissions(self):
        check = self.gateway.authorize
        for client in (None, b"unknown", b"gamma", b"delta"):
            self.assertEqual(check(client, "POST", "/reservations")[0], 403)
        self.assertEqual(check(b"gamma", "GET", "/inventory/room-101")[0], 200)
        self.assertEqual(check(b"alpha", "GET", "/metrics")[0], 403)
        self.assertEqual(check(b"delta", "GET", "/metrics")[0], 200)
        self.assertEqual(check(b"alpha", "POST", "/admin/fault")[0], 403)

    def test_independent_inventory_and_replay(self):
        ids = set()
        for client in (b"alpha", b"beta"):
            status, entry = self.gateway.authorize(client, "POST", "/reservations")
            self.assertEqual(status, 200)
            store = self.gateway.stores[entry["tenant"]]
            result, replay = store.reserve("same", "local", "room-101")
            self.assertFalse(replay)
            ids.add(result["booking_id"])
            self.assertEqual(store.remaining("room-101"), 19)
        self.assertEqual(len(ids), 2)

    def test_quota_concurrency_and_expiry(self):
        def read(client):
            return self.gateway.authorize(client, "GET", "/inventory/room-101")[0]

        with patch("helix.identity.time.monotonic", return_value=100):
            with ThreadPoolExecutor(max_workers=8) as pool:
                codes = list(pool.map(read, [b"alpha", b"gamma"] * 100))
            self.assertEqual(codes.count(200), 120)
            self.assertEqual(codes.count(429), 80)
            self.assertEqual(read(b"beta"), 200)
        with patch("helix.identity.time.monotonic", return_value=160):
            self.assertEqual(read(b"alpha"), 200)
