"""A bounded-request HTTP service with readiness, counters and test-only faults."""
import json
import os
import threading
import time
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import re
import uuid
from .cli import local_database
from .faults import FaultGateway
from .identity import configure, unique_fields
from .store import ReservationStore, Conflict, SoldOut, ValidationError

LOCK = threading.Lock()
FAULTS = {"reject": False, "delay_ms": 0}
STORE = None
BUCKETS = (0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, float("inf"))
class Metrics:
    def __init__(self):
        self.counts = Counter({("/reservations", status): 0 for status in ("200", "201", "503")})
        self.buckets = Counter()
        self.sums = Counter()
        self.durations = Counter()


class LabServer(ThreadingHTTPServer):
    """Bound active workers even when clients stop sending data."""

    def __init__(self, address, handler, gateway=None):
        self.gateway = gateway
        self.faults = FaultGateway()
        self.metrics = {tenant: Metrics() for tenant in gateway.stores} if gateway else {None: Metrics()}
        self.slots = threading.BoundedSemaphore(32)
        super().__init__(address, handler)

    def process_request(self, request, client_address):
        if not self.slots.acquire(blocking=False):
            self.shutdown_request(request)
            return
        try:
            super().process_request(request, client_address)
        except Exception:
            self.slots.release()
            raise

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            self.slots.release()

    def handle_error(self, request, client_address):
        print(json.dumps({"event": "connection_error"}), flush=True)

    def finish_request(self, request, client_address):
        if self.gateway is None:
            return super().finish_request(request, client_address)
        request.settimeout(5)
        with self.gateway.context.wrap_socket(request, server_side=True) as secure:
            super().finish_request(secure, client_address)


class Handler(BaseHTTPRequestHandler):
    timeout = 5

    def setup(self):
        super().setup()
        self.correlation = uuid.uuid4().hex

    def authorized(self):
        gateway = self.server.gateway
        self.identity = {}
        if gateway is None:
            self.store = STORE
            return True
        status, entry = gateway.authorize(self.connection.getpeercert(binary_form=True),
                                          self.command, self.path)
        self.identity = entry or {}
        if status != 200:
            self.send(status, {"error": "access denied"})
            return False
        self.store = gateway.stores[entry["tenant"]]
        return True

    def version_string(self):
        return "HELIX"

    def log_message(self, fmt, *args):
        # Raw request lines and parser errors can contain private values.
        pass

    def send_error(self, code, message=None, explain=None):
        self.send(code, {"error": "request rejected"})

    def send(self, code, payload, content_type="application/json"):
        body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Request-ID", self.correlation)
        self.send_header("Connection", "close")
        self.close_connection = True
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        start = time.monotonic()
        path = self.path
        try:
            if not self.authorized():
                return
            if path == "/healthz":
                self.send(200, {"status": "alive"})
            elif path == "/readyz":
                self.store.remaining("room-101")
                self.send(200, {"status": "ready"})
            elif path == "/metrics":
                with LOCK:
                    metrics = self.server.metrics[self.identity.get("tenant")]
                    counts = dict(metrics.counts)
                    duration_buckets = dict(metrics.buckets)
                    duration_sums = dict(metrics.sums)
                    duration_counts = dict(metrics.durations)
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
                self.send(200, {"item_id": "room-101", "available": self.store.remaining("room-101")})
            else:
                self.send(404, {"error": "not found"})
        except Exception:
            self.send(503, {"error": "dependency unavailable"})
        finally:
            self.observe(path, time.monotonic() - start)

    def do_POST(self):
        start = time.monotonic()
        path = self.path
        try:
            if not self.authorized():
                return
            lengths = self.headers.get_all("Content-Length", [])
            if ("Transfer-Encoding" in self.headers or "Content-Encoding" in self.headers
                    or len(lengths) != 1 or not re.fullmatch("[0-9]{1,10}", lengths[0])):
                return self.send(400, {"error": "invalid framing"})
            n = int(lengths[0])
            if not 1 <= n <= 4096:
                return self.send(413, {"error": "request body out of bounds"})
            if (len(self.headers.get_all("Content-Type", [])) != 1
                    or self.headers.get_content_type() != "application/json"):
                return self.send(415, {"error": "JSON required"})
            if "Origin" in self.headers or "Sec-Fetch-Site" in self.headers:
                return self.send(403, {"error": "browser requests disabled"})
            raw = self.rfile.read(n)
            if len(raw) != n:
                return self.send(400, {"error": "incomplete body"})
            try:
                data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_fields)
                if type(data) is not dict:
                    raise ValueError()
            except (ValueError, RecursionError):
                return self.send(400, {"error": "invalid JSON object"})
            if path == "/reservations":
                keys = self.headers.get_all("Idempotency-Key", [])
                if (set(data) != {"customer_id", "item_id"} or len(keys) != 1
                        or not all(isinstance(value, str) and
                                   re.fullmatch("[A-Za-z0-9._:-]{1,128}", value)
                                   for value in (keys[0], *data.values()))):
                    return self.send(400, {"error": "invalid reservation"})
                with LOCK:
                    reject, delay = self.server.faults.current(FAULTS)
                if delay:
                    time.sleep(min(delay, 5000) / 1000)
                if reject:
                    self.send(503, {"error": "injected dependency failure"})
                    return
                key = self.headers.get("Idempotency-Key", "")
                try:
                    result, replay = self.store.reserve(key, data.get("customer_id"), data.get("item_id"))
                    self.send(200 if replay else 201, {**result, "replayed": replay})
                except ValidationError as exc:
                    self.send(400, {"error": str(exc)})
                except Conflict as exc:
                    self.send(409, {"error": str(exc)})
                except SoldOut as exc:
                    self.send(409, {"error": str(exc)})
            elif path == "/admin/fault" and self.test_admin_allowed():
                if set(data) != {"reject", "delay_ms"} or type(data.get("reject")) is not bool or type(data.get("delay_ms")) is not int or not 0 <= data["delay_ms"] <= 5000:
                    self.send(400, {"error": "invalid fault configuration"})
                    return
                keys = self.headers.get_all("Idempotency-Key", [])
                dry = self.headers.get_all("X-Dry-Run", ["false"])
                if (len(keys) != 1 or not re.fullmatch("[A-Za-z0-9._:-]{1,128}", keys[0])
                        or dry not in (["true"], ["false"])):
                    return self.send(400, {"error": "invalid control headers"})
                with LOCK:
                    code, outcome = self.server.faults.execute(
                        FAULTS, data, keys[0], self.correlation, dry == ["true"])
                self.send(code, {"fault": outcome})
            else:
                self.send(404, {"error": "not found"})
        except (ValueError, TypeError):
            self.send(400, {"error": "invalid request"})
        except Exception:
            self.send(503, {"error": "dependency unavailable"})
        finally:
            self.observe(path, time.monotonic() - start)

    def test_admin_allowed(self):
        return (os.environ.get("HELIX_TEST_MODE") == "1"
                and self.server.server_address[0] == "127.0.0.1"
                and self.client_address[0] == "127.0.0.1"
                and not any(name.lower().startswith(("forwarded", "x-forwarded-", "via"))
                            for name in self.headers))

    def observe(self, route, duration):
        # Avoid unbounded metric label cardinality.
        route = route if route in ("/reservations", "/healthz", "/readyz", "/inventory/room-101", "/metrics", "/admin/fault") else "other"
        status = str(getattr(self, "_last_status", "unknown"))
        print(json.dumps({"event": "http", "request_id": self.correlation,
                          "route": route, "method": self.command, **self.identity, "status": status, "time": time.time()}), flush=True)
        with LOCK:
            metrics = self.server.metrics.get(self.identity.get("tenant"))
            if metrics is None:
                return
            metrics.counts[(route, status)] += 1
            metrics.sums[route] += duration
            metrics.durations[route] += 1
            for bound in BUCKETS:
                if duration <= bound:
                    metrics.buckets[(route, bound)] += 1

    def send_response(self, code, message=None):
        self._last_status = code
        super().send_response(code, message)


def main():
    global STORE
    host = os.environ.get("HELIX_HOST", "127.0.0.1")
    port = int(os.environ.get("HELIX_PORT", "8080"))
    if os.environ.get("HELIX_TEST_MODE") == "1" and host != "127.0.0.1":
        raise SystemExit("test mode requires explicit loopback binding")
    os.umask(0o077)
    try:
        gateway = configure(host, os.environ)
    except (OSError, ValueError, RecursionError):
        raise SystemExit("invalid listener, storage or identity configuration") from None
    if gateway is None:
        try:
            STORE = ReservationStore(local_database())
        except (ValueError, OSError):
            raise SystemExit("private database directory required") from None
    httpd = LabServer((host, port), Handler, gateway)
    scheme = "https" if gateway else "http"
    print(f"HELIX serving at {scheme}://{host}:{port}", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
