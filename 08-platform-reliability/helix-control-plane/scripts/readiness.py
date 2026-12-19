"""Offline release evidence for HELIX. Run only on a trusted laboratory checkout."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
import argparse
import ast
from importlib import metadata
import json
from pathlib import Path
import re
import subprocess
import sys

from scripts.audit import inspect_source

ROOT = Path(__file__).resolve().parents[1]
# Licenses refer to the named projects, not every package in the images.
LICENSES = {
    "python": "PSF-2.0",
    "prom/prometheus": "Apache-2.0",
    "prom/alertmanager": "Apache-2.0",
    "grafana/grafana-oss": "AGPL-3.0-only",
}
BACKUP = {
    "cryptography": ("50.0.0", "Apache-2.0 OR BSD-3-Clause"),
    "cffi": ("2.1.1", "MIT-0"),
    "pycparser": ("3.0", "BSD-3-Clause"),
}
MISSING = (
    "distributed invariants", "tenant isolation", "gateway enforcement",
    "policy enforcement", "safe remediation", "history secret scan",
    "dependency and image vulnerability scans", "static and infrastructure scans",
    "immutable image references", "backup wheel integrity", "artifact SBOM and license review",
    "signature and build provenance", "encrypted backup and restore",
    "deployed observability", "performance acceptance", "privileged audit integrity",
    "ownership and portfolio review", "publication approval",
)


def inventory(root):
    """Support the current simple Dockerfile and Compose declaration forms."""
    docker = (root / "Dockerfile").read_text()
    compose = (root / "compose.yaml").read_text()
    images = re.findall(r"^FROM (\S+)$", docker, re.M)
    images += re.findall(r"^    image: (\S+)$", compose, re.M)
    if (len(images) != len(LICENSES) or
            len(images) != compose.count("image:") + len(re.findall(r"(?im)^\s*FROM\s", docker))):
        raise ValueError
    components = []
    for image in sorted(images):
        reference, _, digest = image.partition("@")
        if digest and not re.fullmatch("sha256:[0-9a-f]{64}", digest):
            raise ValueError
        name, _, tag = reference.partition(":")
        if name not in LICENSES or not re.fullmatch(r"[a-zA-Z0-9._-]{1,128}", tag):
            raise ValueError
        components.append({"type": "container", "name": name, "version": tag,
                           "bom-ref": image, "licenses": [{"license": {"id": LICENSES[name]}}]})
    if {item["name"] for item in components} != set(LICENSES):
        raise ValueError
    for name, (version, license_id) in BACKUP.items():
        components.append({"type": "library", "name": name, "version": version,
                           "scope": "optional", "bom-ref": name,
                           "purl": f"pkg:pypi/{name}@{version}",
                           "licenses": [{"expression": license_id}]})
    return json.dumps({
        "bomFormat": "CycloneDX", "specVersion": "1.5", "version": 1,
        "metadata": {"component": {
            "type": "application", "bom-ref": "helix",
            "name": "HELIX — Enterprise Reliability Intelligence & Control Plane",
            "copyright": "Copyright © 2026 Shailesh Arora. All rights reserved.",
            "licenses": [{"license": {"name": "Proprietary"}}]}},
        "components": components,
        "dependencies": [{"ref": "helix", "dependsOn": sorted(images) + ["cryptography"]},
                         {"ref": "cryptography", "dependsOn": ["cffi"]},
                         {"ref": "cffi", "dependsOn": ["pycparser"]},
                         {"ref": "pycparser", "dependsOn": []}],
    }, indent=2, ensure_ascii=False) + "\n"


def verify_inventory(root):
    if (root / "sbom.cdx.json").read_bytes() != inventory(root).encode():
        return False
    notices = (root / "THIRD_PARTY.md").read_text()
    if any(f"{name} | {license_id}" not in notices for name, license_id in LICENSES.items()):
        return False
    pins = (root / "requirements-backup.txt").read_text().splitlines()
    if pins != [f"{name}=={version}" for name, (version, _) in BACKUP.items()]:
        return False
    for name, (version, license_id) in BACKUP.items():
        if f"{name} | {license_id}" not in notices:
            return False
    modules = sorted((root / "helix").rglob("*.py"))
    for path in modules:
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.Import):
                names = [entry.name for entry in node.names]
            elif isinstance(node, ast.ImportFrom) and not node.level:
                names = [node.module]
            else:
                continue
            if any(name.split(".")[0] not in sys.stdlib_module_names | {"helix", "cryptography"} for name in names):
                return False
    return bool(modules)


def run_check(*args):
    try:
        result = subprocess.run([sys.executable, "-B", "-m", *args], cwd=ROOT,
                                timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return result.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def evidence():
    report = {"release": "blocked", "unverified": MISSING, "checks": {}}
    try:
        report["optional_backup_versions_match"] = all(
            metadata.version(name) == version for name, (version, _) in BACKUP.items())
    except metadata.PackageNotFoundError:
        report["optional_backup_versions_match"] = False
    if not report["optional_backup_versions_match"]:
        report["unverified"] += ("backup dependency versions",)
    checks = report["checks"]
    try:
        workflows = sorted((ROOT.parents[1] / ".github/workflows").glob("helix-*.y*ml"))
        if not {"helix-ci.yml", "helix-integration.yml"} <= {p.name for p in workflows}:
            raise ValueError
        source = inspect_source(ROOT, workflows)
        report["source"] = source
        checks["source_patterns"] = not source["findings"]
        checks["declared_inventory"] = verify_inventory(ROOT)
        if all(checks.values()):
            checks["unit_tests"] = run_check("unittest", "discover", "-s", "tests")
            checks["loopback_lab"] = run_check("scripts.verify_lab")
            checks["unchanged_source"] = inspect_source(ROOT, workflows) == source
    except (OSError, ValueError, SyntaxError, RecursionError):
        checks["complete_scan"] = False
    return report


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--sbom", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.sbom:
        print(inventory(ROOT), end="")
        return 0
    report = evidence()
    print(json.dumps(report, indent=2))
    if not report["checks"] or not all(report["checks"].values()):
        return 1
    # CI verifies available checks only. The default release gate stays closed.
    return 0 if args.check else 2


if __name__ == "__main__":
    sys.exit(main())
