"""Local source checks. Findings never include matched text or file names."""
# Copyright © 2026 Shailesh Arora. All rights reserved.
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

BOILERPLATE = re.compile(
    r"\b(?:ai[\s-]+(?:generated|assisted)|genai\s+produced|"
    r"(?:generated|written|created)\s+(?:by|with)\s+(?:chatgpt|codex)|"
    r"generated\s+using\s+artificial\s+intelligence)\b", re.I)
SECRET = re.compile(
    r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_|github_pat_)[a-zA-Z0-9_]{20,}|\bAKIA[A-Z0-9]{16}\b|"
    r"""(?i:\b(?:password|token|secret|api[_-]?key)["']?\s*[:=]\s*["'][^"'\n]{8,}["'])""")

def source_paths(root):
    pending = [root]
    paths = []
    remaining = 4000
    while pending:
        for path in pending.pop().iterdir():
            remaining -= 1
            if remaining < 0:
                raise ValueError
            if path.is_symlink():
                raise ValueError
            if path.is_dir():
                if path.name != "__pycache__":
                    pending.append(path)
            else:
                paths.append(path)
    return sorted(paths)


def inspect_source(root, workflows=()):
    """Scan a static source tree. Return indices only to avoid disclosure."""
    paths = source_paths(root)
    paths.extend(workflows)
    digest = hashlib.sha256()
    findings = []
    total = 0
    if not paths:
        raise ValueError
    for index, path in enumerate(paths, 1):
        if path.is_symlink() or not path.is_file():
            raise ValueError
        with path.open("rb") as stream:
            raw = stream.read(2**20 + 1)
        total += len(raw)
        if len(raw) > 2**20 or total > 32 * 2**20 or b"\0" in raw:
            raise ValueError
        name = ".github/workflows/" + path.name if path in workflows else path.relative_to(root).as_posix()
        digest.update(name.encode() + b"\0" + hashlib.sha256(raw).digest())
        normalized = unicodedata.normalize("NFKC", name + "\n" + raw.decode())
        for rule, pattern in (("content", BOILERPLATE), ("possible credential", SECRET)):
            if pattern.search(normalized):
                findings.append({"rule": rule, "file_index": index})
    return {"files": len(paths), "sha256": digest.hexdigest(), "findings": findings}


def main():
    root = Path(__file__).resolve().parents[1]
    directory = root.parents[1] / ".github/workflows"
    try:
        workflows = sorted(directory.glob("helix-*.y*ml"))
        if directory / "helix-ci.yml" not in workflows:
            raise ValueError
        report = inspect_source(root, workflows)
    except (OSError, ValueError):
        report = {"findings": [{"rule": "incomplete source audit"}]}
    print(json.dumps(report, indent=2))
    return int(bool(report["findings"]))


if __name__ == "__main__":
    sys.exit(main())
