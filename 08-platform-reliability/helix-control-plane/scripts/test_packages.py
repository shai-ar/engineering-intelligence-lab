"""Exercise the distribution in an isolated directory without installing globally."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
import argparse
from http.client import HTTPConnection
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from zipfile import ZipFile


def smoke(label, command, folder):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("HELIX_", "PYTHON"))}
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    env.update(HELIX_PORT=str(port), HELIX_DB=str(folder / (label + ".sqlite3")))
    def run(*args):
        return subprocess.check_output([*command, *args], env=env, cwd=folder, timeout=15)
    if run("--version").strip() != b"HELIX 1.0.0":
        raise RuntimeError("version mismatch")
    budget = run("budget", "--slo", "99.9", "--window-minutes", "1000",
                 "--bad-minutes", "0", "--release-cost-minutes", "0")
    if json.loads(budget)["allow"] is not True:
        raise RuntimeError("budget evaluation failed")
    proc = subprocess.Popen([*command, "serve"], env=env, cwd=folder, stdout=subprocess.DEVNULL)
    try:
        for _ in range(60):
            if proc.poll() is not None:
                raise RuntimeError("server exited")
            conn = HTTPConnection("127.0.0.1", port, timeout=2)
            try:
                conn.request("GET", "/readyz")
                response = conn.getresponse()
                if response.status != 200 or json.loads(response.read()) != {"status":"ready"}:
                    raise RuntimeError("unexpected readiness response")
                if not Path(env["HELIX_DB"]).is_file():
                    raise RuntimeError("database missing")
                print(label, "version, budget and readiness passed")
                return
            except ConnectionRefusedError:
                time.sleep(.1)
            finally:
                conn.close()
        raise TimeoutError("readiness timeout")
    finally:
        proc.terminate()
        proc.wait(timeout=10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dist", type=Path)
    dist = parser.parse_args().dist.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        with ZipFile(dist / "HELIX-1.0.0-portable.zip") as z:
            if z.testzip() or z.read("helix.pyz") != (dist / "helix.pyz").read_bytes():
                raise RuntimeError("invalid bundle")
            z.extract("helix.pyz", folder)
        smoke("portable", [sys.executable, "-I", "helix.pyz"], folder)
        subprocess.run([sys.executable, "-m", "venv", str(folder / "venv")], check=True)
        bin_dir = folder / "venv" / ("Scripts" if os.name == "nt" else "bin")
        wheel, = dist.glob("helix_reliability-*.whl")
        subprocess.run([str(bin_dir / "python"), "-I", "-m", "pip", "install", "--no-index",
                        "--no-deps", str(wheel)], cwd=folder, check=True)
        smoke("wheel", [str(bin_dir / ("helix.exe" if os.name == "nt" else "helix"))], folder)
        if shutil.which("dpkg-deb") and list(dist.glob("*.deb")):
            deb, = dist.glob("*.deb")
            subprocess.run(["dpkg-deb", "-x", str(deb), str(folder / "deb")], check=True)
            smoke("debian", ["/usr/bin/python3", "-I", "deb/usr/lib/helix/helix.pyz"], folder)


if __name__ == "__main__":
    main()
