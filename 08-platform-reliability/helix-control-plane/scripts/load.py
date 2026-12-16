"""Bounded burst exercise; prints observed throughput and latency, no promises."""
import argparse
import concurrent.futures
import json
import statistics
import time
import urllib.error
import urllib.request
from local_http import open_local
import uuid


def send(i, base):
    data = json.dumps({"customer_id": f"load-{i}", "item_id": "room-101"}).encode()
    req = urllib.request.Request(base + "/reservations", data=data,
        headers={"Content-Type": "application/json", "Idempotency-Key": f"{uuid.uuid4()}-{i}"})
    start = time.perf_counter()
    try:
        with open_local(req, timeout=10) as res:
            code = res.status
    except urllib.error.HTTPError as err:
        code = err.code
    except Exception:
        code = 0
    return code, (time.perf_counter() - start) * 1000


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--requests", type=int, default=200)
    parser.add_argument("--workers", type=int, default=10)
    parser.add_argument("--base", default="http://127.0.0.1:8080")
    args = parser.parse_args()
    if not args.base.startswith("http://127.0.0.1:"):
        parser.error("loopback lab required")
    if not (1 <= args.requests <= 10000 and 1 <= args.workers <= 100):
        parser.error("requests 1..10000, workers 1..100")
    start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        samples = list(pool.map(lambda i: send(i, args.base), range(args.requests)))
    elapsed = time.perf_counter() - start
    latencies = sorted(duration for _, duration in samples)
    codes = {str(code): sum(c == code for c, _ in samples) for code, _ in samples}
    print(json.dumps({"requests": len(samples), "seconds": round(elapsed, 3),
        "rps": round(len(samples)/elapsed, 2), "p50_ms": round(statistics.median(latencies), 2),
        "p95_ms": round(latencies[max(0, int(len(latencies)*.95)-1)], 2), "codes": codes}, sort_keys=True))
    if any(code not in (200, 201, 409) for code, _ in samples):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
