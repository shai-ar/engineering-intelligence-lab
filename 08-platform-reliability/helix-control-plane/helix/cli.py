"""Portable command entry point for HELIX."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
import argparse
import os
from pathlib import Path
import sys

VERSION = "1.0.0"


def data_directory():
    home = Path.home()
    if sys.platform == "win32":
        root = Path(os.environ.get("LOCALAPPDATA") or home / "AppData" / "Local")
    elif sys.platform == "darwin":
        root = home / "Library" / "Application Support"
    else:
        root = Path(os.environ.get("XDG_DATA_HOME") or home / ".local" / "share")
    if not root.is_absolute():
        raise ValueError("absolute storage directory required")
    return root / "HELIX"


def local_database():
    if "HELIX_DB" in os.environ:
        return os.environ["HELIX_DB"]
    root = data_directory()
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    if root.is_symlink() or (os.name == "posix" and
            (root.stat().st_uid != os.geteuid() or root.stat().st_mode & 0o077)):
        raise ValueError("private storage directory required")
    return str(root / "helix.sqlite3")


def main():
    if sys.version_info < (3, 11):
        raise SystemExit("Python 3.11 or later required")
    parser = argparse.ArgumentParser(prog="helix")
    parser.add_argument("--version", action="version", version="HELIX " + VERSION)
    parser.add_argument("command", choices=["serve", "telemetry", "capacity", "budget", "live", "backup", "restore"])
    parser.add_argument("args", nargs=argparse.REMAINDER)
    options = parser.parse_args()
    if options.command == "serve" and options.args:
        parser.error("configure serve through HELIX environment variables")
    from . import backup, capacity, live_gate, release_gate, server, telemetry
    commands = {"serve": server, "telemetry": telemetry, "capacity": capacity,
                "budget": release_gate, "live": live_gate, "backup": backup, "restore": backup}
    args = options.args
    if options.command in ("backup", "restore"):
        args.insert(0, options.command)
    old = sys.argv
    try:
        sys.argv = ["helix " + options.command, *args]
        return commands[options.command].main()
    finally:
        sys.argv = old
