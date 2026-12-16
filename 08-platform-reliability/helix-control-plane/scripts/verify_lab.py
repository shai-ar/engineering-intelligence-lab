"""Run HTTP exercises on an ephemeral loopback port and isolated SQLite store."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
from http.client import HTTPConnection

from helix import server


def main():
    os.environ["HELIX_TEST_MODE"] = "1"
    with tempfile.TemporaryDirectory() as tmp:
        server.STORE = server.ReservationStore(str(Path(tmp) / "lab.db"))
        with server.LabServer(("127.0.0.1", 0), server.Handler) as httpd:
            base = "http://127.0.0.1:%d" % httpd.server_port
            thread = threading.Thread(target=httpd.serve_forever)
            thread.start()
            try:
                def run(*args):
                    return subprocess.run([sys.executable, "-B", *args], check=True,
                                          env=dict(os.environ, HELIX_BASE=base),
                                          capture_output=True, timeout=40).stdout

                run("scripts/exercise.py")
                result = json.loads(run("scripts/load.py", "--base", base, "--requests", "50",
                                        "--workers", "5"))
                if result["codes"] != {"201": 19, "409": 31} or server.STORE.remaining("room-101") != 0:
                    raise RuntimeError("inventory mismatch")
                client = HTTPConnection("127.0.0.1", httpd.server_port, timeout=3)
                try:
                    client.request("GET", "/metrics")
                    metrics = client.getresponse().read(65536)
                    if b"helix_http_request_duration_seconds_bucket" not in metrics:
                        raise RuntimeError("missing metrics")
                finally:
                    client.close()
                print(json.dumps({"burst": result, "inventory": 0, "recovery": True, "metrics": True}))
            finally:
                httpd.shutdown()
                thread.join()


if __name__ == "__main__":
    main()
