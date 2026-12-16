"""Loopback-only HTTP verification with synthetic inventory."""
import http.client
import os
import tempfile
import threading
import unittest
from unittest.mock import patch

from helix import server

BOOK = b'{"customer_id":"lab","item_id":"room-101"}'
FAULT = b'{"delay_ms":0,"reject":true}'


class LocalHTTP(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.dict(os.environ, HELIX_TEST_MODE="0"))
        self.enterContext(patch.object(server, "STORE", server.ReservationStore(directory + "/db")))
        self.enterContext(patch.object(server, "FAULTS", dict(delay_ms=0, reject=False)))
        self.httpd = self.enterContext(server.LabServer(("127.0.0.1", 0), server.Handler))
        thread = threading.Thread(target=self.httpd.serve_forever, args=(0.02,))
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.httpd.shutdown)

    def post(self, payload=BOOK, path="/reservations", **extra):
        client = http.client.HTTPConnection(*self.httpd.server_address, timeout=2)
        try:
            headers = {"Content-Type": "application/json", "Idempotency-Key": "local"}
            client.request("POST", path, payload, headers | extra)
            response = client.getresponse()
            response.read()
            self.assertEqual(response.getheader("X-Content-Type-Options"), "nosniff")
            self.assertEqual(len(response.getheader("X-Request-ID")), 32)
            return response.status
        finally:
            client.close()

    def test_isolation_and_recovery(self):
        self.assertEqual(self.post(FAULT, "/admin/fault"), 404)
        os.environ["HELIX_TEST_MODE"] = "1"
        self.assertEqual(self.post(FAULT, "/admin/fault", Via="gateway"), 404)
        self.assertEqual(self.post(FAULT, "/admin/fault", Origin="null"), 403)
        self.assertEqual(self.post(FAULT[:-1] + b',"extra":1}', "/admin/fault"), 400)
        self.assertEqual(self.post(FAULT, "/admin/fault"), 200)
        self.assertEqual(self.post(), 503)
        self.assertEqual(self.post(FAULT.replace(b"true", b"false"), "/admin/fault", **{"Idempotency-Key": "reset"}), 200)
        self.assertEqual(self.post(), 201)
        self.assertEqual(self.post(), 200)
        self.assertEqual(server.STORE.remaining("room-101"), 19)

    def test_invalid_input_never_reserves(self):
        for body in (b"[]", b"\xff", BOOK[:-1] + b',"customer_id":"test"}',
                     BOOK[:-1] + b',"admin":true}', b"[" * 1500 + b"]" * 1500):
            self.assertEqual(self.post(body), 400)
        self.assertEqual(self.post(b"x" * 4097), 413)
        self.assertEqual(self.post(**{"Content-Type": "text/plain"}), 415)
        self.assertEqual(self.post(**{"Transfer-Encoding": "chunked"}), 400)
        self.assertEqual(self.post(**{"idempotency-key": "duplicate"}), 400)
        self.assertEqual(server.STORE.remaining("room-101"), 20)

    def test_test_mode_requires_loopback(self):
        with patch.dict(os.environ, HELIX_TEST_MODE="1", HELIX_HOST="0.0.0.0"):
            with self.assertRaises(SystemExit):
                server.main()

    def test_control_headers(self):
        os.environ["HELIX_TEST_MODE"] = "1"
        self.assertEqual(self.post(FAULT, "/admin/fault", **{"X-Dry-Run": "true"}), 200)
        self.assertEqual(self.post(), 201)
        self.assertEqual(self.post(FAULT, "/admin/fault"), 200)
        self.assertEqual(self.post(FAULT.replace(b"true", b"false"), "/admin/fault"), 409)
        self.assertEqual(self.post(), 503)

    def test_initial_metrics(self):
        client = http.client.HTTPConnection(*self.httpd.server_address, timeout=2)
        self.addCleanup(client.close)
        client.request("GET", "/metrics")
        self.assertIn(b'helix_http_requests_total{route="/reservations",status="503"} 0',
                      client.getresponse().read())
