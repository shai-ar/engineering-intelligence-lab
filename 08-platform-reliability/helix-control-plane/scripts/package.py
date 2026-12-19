"""Build the portable runtime, service templates and wheel without network access."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
import argparse
from importlib.metadata import version
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MODULES = ("__init__ __main__ backup capacity cli faults identity intelligence live_gate "
           "release_gate server store telemetry").split()
NOTICES = ["NOTICE.md", "THIRD_PARTY.md"]
EPOCH = "1767225600"


def archive(path, files):
    with zipfile.ZipFile(path, "x") as output:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            output.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)


def read(name):
    path = ROOT / name
    if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
        raise ValueError("unexpected source link")
    return path.read_bytes()


def build(out):
    if out.is_relative_to(ROOT):
        raise ValueError("use an output directory outside the source tree")
    out.mkdir(mode=0o700, parents=True, exist_ok=True)
    for name, pin in (("setuptools", "84.2.1"), ("wheel", "0.48.0")):
        if version(name) != pin:
            raise ValueError("check toolchain version for " + name)
    env = dict(os.environ, SOURCE_DATE_EPOCH=EPOCH, PYTHONDONTWRITEBYTECODE="1")
    files = {f"helix/{m}.py": read(f"helix/{m}.py") for m in MODULES}
    files.update({name: read(name) for name in NOTICES})
    with tempfile.TemporaryDirectory() as work:
        stage = Path(work)
        for name, data in (files | {"pyproject.toml": read("pyproject.toml")}).items():
            dest = stage / name
            dest.parent.mkdir(exist_ok=True)
            dest.write_bytes(data)
        subprocess.run([sys.executable, "-I", "-c",
                        "from setuptools.build_meta import build_wheel; build_wheel('wheelhouse')"],
                       cwd=stage, env=env, check=True, stdout=subprocess.DEVNULL)
        wheel, = (stage / "wheelhouse").glob("*.whl")
        with wheel.open("rb") as src, (out / wheel.name).open("xb") as dst:
            shutil.copyfileobj(src, dst)
    app = out / "helix.pyz"
    archive(app, files | {"__main__.py": files["helix/__main__.py"]})
    subprocess.run([sys.executable, "-I", str(app), "--version"], check=True, cwd=out)
    kit = {name: read(name) for name in NOTICES + ["docs/os-services.md", "docs/telemetry.md",
           "docs/identity.md", "docs/packaging.md", "openapi.json"]}
    for name in ("Start-Helix.ps1", "helix.service", "local.helix.control.plist", "helix"):
        key = "packaging/os/" + name
        kit[key] = read(key)
    archive(out / "HELIX-1.0.0-portable.zip", kit | {app.name: app.read_bytes()})
    if sys.platform.startswith("linux") and shutil.which("dpkg-deb"):
        subprocess.run(["sh", str(ROOT / "packaging/linux/build-deb.sh"), str(app),
                        str(out / "helix-reliability_1.0.0-1_all.deb")], check=True, env=env)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output.resolve())
