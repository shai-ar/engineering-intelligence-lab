"""Build the scoped CLI in a clean staging directory and verify its contents."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

from scripts.package import MODULES, NOTICES, ROOT, archive, read


def build(dest):
    dest.mkdir(mode=0o700, parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as work:
        stage = Path(work)
        source = ROOT / "packaging/npm"
        files = ["package.json", "README.md", "bin/helix.cjs"]
        for name in files + NOTICES:
            target = stage / name
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile((ROOT if name in NOTICES else source) / name, target)
        (stage / "bin/helix.cjs").chmod(0o755)
        payload = {f"helix/{m}.py": read(f"helix/{m}.py") for m in MODULES}
        payload.update({name: read(name) for name in NOTICES})
        archive(stage / "helix.pyz", payload | {"__main__.py": payload["helix/__main__.py"]})
        subprocess.run(["npm", "pack", "--ignore-scripts", "--pack-destination", str(dest)],
                       cwd=stage, check=True)
        package, = dest.glob("*.tgz")
        with tarfile.open(package) as result:
            allowed = {"package/" + n for n in files + NOTICES + ["helix.pyz"]}
            if set(result.getnames()) != allowed or len(result.getnames()) != len(allowed):
                raise ValueError("unexpected npm content")
            for item in result:
                if not item.isfile() or result.extractfile(item).read() != (stage / item.name[8:]).read_bytes():
                    raise ValueError("package differs from source")


if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
