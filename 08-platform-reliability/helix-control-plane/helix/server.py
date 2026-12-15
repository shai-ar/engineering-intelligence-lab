"""A bounded-request HTTP service with readiness, counters and test-only faults."""
import json
import os
import threading
import time
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from .store import ReservationStore, Conflict, SoldOut, ValidationError

METRICS = Counter()
LOCK = threading.Lock()
FAULTS = {"reject": False, "delay_ms": 0}
STORE = None
BUCKETS = (0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, float("inf"))
DURATION_BUCKETS = Counter()
DURATION_SUM = Counter()
DURATION_COUNT = Counter()


class Handler(BaseHTTPRequestHandler):
    server_version = "HELIX/0.1"

    def log_message(self, fmt, *args):
        print(json.dumps({"event": "http", "message": fmt % args, "time": time.time()}), flush=True)

    def send(self, code, payload, content_type="application/json"):
        body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        start = time.monotonic()
        path = urlparse(self.path).path
        try:
            if path == "/healthz":
                self.send(200, {"status": "alive"})
            elif path == "/readyz":
                STORE.remaining("room-101")
                self.send(200, {"status": "ready"})
            elif path == "/metrics":
                with LOCK:
                    counts = dict(METRICS)
                    duration_buckets = dict(DURATION_BUCKETS)
                    duration_sums = dict(DURATION_SUM)
                    duration_counts = dict(DURATION_COUNT)
                lines = ["# HELP helix_http_requests_total Completed HTTP requests", "# TYPE helix_http_requests_total counter"]
                for (route, status), count in sorted(counts.items()):
                    lines.append(f'helix_http_requests_total{{route="{route}",status="{status}"}} {count}')
                lines.extend(("# HELP helix_http_request_duration_seconds Observed HTTP request duration", "# TYPE helix_http_request_duration_seconds histogram"))
                for route in sorted(duration_counts):
                    for upper in BUCKETS:
                        label = "+Inf" if upper == float("inf") else str(upper)
                        lines.append(f'helix_http_request_duration_seconds_bucket{{route="{route}",le="{label}"}} {duration_buckets.get((route, upper), 0)}')
                    lines.append(f'helix_http_request_duration_seconds_sum{{route="{route}"}} {duration_sums.get(route, 0.0)}')
                    lines.append(f'helix_http_request_duration_seconds_count{{route="{route}"}} {duration_counts[route]}')
                self.send(200, ("\n".join(lines) + "\n").encode(), "text/plain; version=0.0.4")
            elif path == "/inventory/room-101":
                self.send(200, {"item_id": "room-101", "available": STORE.remaining("room-101")})
            else:
                self.send(404, {"error": "not found"})
        except Exception:
            self.send(503, {"error": "dependency unavailable"})
        finally:
            self.observe(path, time.monotonic() - start)

    def do_POST(self):
        start = time.monotonic()
        path = urlparse(self.path).path
        try:
            n = int(self.headers.get("Content-Length", "0"))
            if n < 1 or n > 4096:
                self.send(413, {"error": "request body out of bounds"})
                return
            try:
                data = json.loads(self.rfile.read(n))
                if not isinstance(data, dict):
                    raise ValueError()
            except (ValueError, UnicodeDecodeError):
                self.send(400, {"error": "invalid JSON object"})
                return
            if path == "/reservations":
                with LOCK:
                    reject, delay = FAULTS["reject"], FAULTS["delay_ms"]
                if delay:
                    time.sleep(min(delay, 5000) / 1000)
                if reject:
                    self.send(503, {"error": "injected dependency failure"})
                    return
                key = self.headers.get("Idempotency-Key", "")
                try:
                    result, replay = STORE.reserve(key, data.get("customer_id"), data.get("item_id"))
                    self.send(200 if replay else 201, {**result, "replayed": replay})
                except ValidationError as exc:
                    self.send(400, {"error": str(exc)})
                except Conflict as exc:
                    self.send(409, {"error": str(exc)})
                except SoldOut as exc:
                    self.send(409, {"error": str(exc)})
            elif path == "/admin/fault" and self.test_admin_allowed():
                if type(data.get("reject")) is not bool or type(data.get("delay_ms")) is not int or not 0 <= data["delay_ms"] <= 5000:
                    self.send(400, {"error": "invalid fault configuration"})
                    return
                with LOCK:
                    FAULTS.update(data)
                self.send(200, {"fault": "updated"})
            else:
                self.send(404, {"error": "not found"})
        except (ValueError, TypeError):
            self.send(400, {"error": "invalid request"})
        except Exception:
            self.send(503, {"error": "dependency unavailable"})
        finally:
            self.observe(path, time.monotonic() - start)

    def test_admin_allowed(self):
        return os.environ.get("HELIX_TEST_MODE") == "1" and self.client_address[0] in ("127.0.0.1", "::1")

    def observe(self, route, duration):
        # Avoid unbounded metric label cardinality.
        route = route if route in ("/reservations", "/healthz", "/readyz", "/inventory/room-101", "/metrics", "/admin/fault") else "other"
        status = str(getattr(self, "_last_status", "unknown"))
        with LOCK:
            METRICS[(route, status)] += 1
            DURATION_SUM[route] += duration
            DURATION_COUNT[route] += 1
            for bound in BUCKETS:
                if duration <= bound:
                    DURATION_BUCKETS[(route, bound)] += 1

    def send_response(self, code, message=None):
        self._last_status = code
        super().send_response(code, message)


def main():
    global STORE
    STORE = ReservationStore(os.environ.get("HELIX_DB", "/tmp/helix.sqlite3"))
    host = os.environ.get("HELIX_HOST", "127.0.0.1")
    port = int(os.environ.get("HELIX_PORT", "8080"))
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"HELIX serving at http://{host}:{port}", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
