"""Bounded fault-injection demonstration against a loopback test instance."""
import json
import os
import urllib.error
import urllib.request

BASE = os.environ.get("HELIX_BASE", "http://127.0.0.1:8080")


def post(path, payload, key=None):
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Idempotency-Key"] = key
    request = urllib.request.Request(BASE + path, data=json.dumps(payload).encode(), headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=8) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def main():
    try:
        status, _ = post("/admin/fault", {"reject": True, "delay_ms": 0})
        if status != 200:
            raise RuntimeError("start server with HELIX_TEST_MODE=1 on loopback")
        code, result = post("/reservations", {"customer_id": "test", "item_id": "room-101"}, "fault-trial")
        assert code == 503, (code, result)
        print("Fault observed: 503, no booking committed")
    finally:
        post("/admin/fault", {"reject": False, "delay_ms": 0})
    code, result = post("/reservations", {"customer_id": "test", "item_id": "room-101"}, "fault-trial")
    assert code in (200, 201), (code, result)
    print("Recovered booking:", json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
