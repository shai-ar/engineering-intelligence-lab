"""Bounded fault-injection demonstration against a loopback test instance."""
import json
import os
import uuid
import urllib.error
import urllib.request
from local_http import open_local

BASE = os.environ.get("HELIX_BASE", "http://127.0.0.1:8080")


def post(path, payload, key=None):
    headers = {"Content-Type": "application/json"}
    if path == "/admin/fault":
        key = uuid.uuid4().hex
    if key:
        headers["Idempotency-Key"] = key
    request = urllib.request.Request(BASE + path, data=json.dumps(payload).encode(), headers=headers)
    try:
        with open_local(request, timeout=8) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def main():
    try:
        status, _ = post("/admin/fault", {"reject": True, "delay_ms": 0})
        if status != 200:
            raise RuntimeError("start server with HELIX_TEST_MODE=1 on loopback")
        code, result = post("/reservations", {"customer_id": "test", "item_id": "room-101"}, "fault-trial")
        if code != 503:
            raise RuntimeError("fault verification failed")
        print("Fault observed: 503, no booking committed")
    finally:
        status, _ = post("/admin/fault", {"reject": False, "delay_ms": 0})
        if status != 200:
            raise RuntimeError("fault reset failed")
    code, result = post("/reservations", {"customer_id": "test", "item_id": "room-101"}, "fault-trial")
    if code not in (200, 201) or result.get("state") != "confirmed":
        raise RuntimeError("recovery verification failed")
    print("Recovered booking verified")


if __name__ == "__main__":
    main()
