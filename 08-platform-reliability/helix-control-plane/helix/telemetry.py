# Copyright © 2026 Shailesh Arora. All rights reserved.
"""Single-tenant offline telemetry gateway. The local operator owns the scope."""
import json
import math
import re
import sys
import time

from helix.intelligence import analyze

LIMIT = 1 << 20
FIELDS = set("tenant service region id ts requests errors utilization change".split())


class Rejected(ValueError):
    pass


def require(condition):
    if not condition:
        raise Rejected("invalid or unauthorized batch")


def identifier(value):
    require(type(value) is str and re.fullmatch("[a-z][a-z0-9_-]{0,47}", value))
    return value


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result)
        result[key] = value
    return result


def decode(raw):
    require(0 < len(raw) <= LIMIT)
    try:
        return json.loads(raw.decode("utf8"), object_pairs_hook=unique)
    except (ValueError, RecursionError):
        raise Rejected("invalid encoding or structure") from None


def normalize(raw, tenant, now):
    identifier(tenant)
    batch = decode(raw)
    require(type(batch) is dict and batch.keys() == {"dependencies", "samples"})
    graph = batch["dependencies"]
    require(type(graph) is dict and 1 <= len(graph) <= 64)
    for service, upstream in graph.items():
        identifier(service)
        require(type(upstream) is list and len(upstream) <= 16)
        for node in upstream:
            require(identifier(node) in graph and node != service)
        require(len(set(upstream)) == len(upstream))

    samples = batch["samples"]
    require(type(samples) is list and 1 <= len(samples) <= 2048)
    seen = {}
    slots = set()
    streams = set()
    for item in samples:
        require(type(item) is dict and item.keys() == FIELDS)
        require(item["tenant"] == tenant)
        require(identifier(item["service"]) in graph)
        identifier(item["region"])
        key = identifier(item["id"])
        for field in ("ts", "requests", "errors"):
            require(type(item[field]) is int)
        require(now - 86400 <= item["ts"] <= now)
        require(0 <= item["errors"] <= item["requests"] <= 10**9 and item["requests"] > 0)
        value = item["utilization"]
        require(type(value) in (float, int) and 0 <= value <= 1 and math.isfinite(value))
        require(type(item["change"]) is bool)
        if key in seen:
            require(seen[key] == item)
            continue
        stream = (item["service"], item["region"])
        streams.add(stream)
        require(len(streams) <= 128)
        slot = (*stream, item["ts"])
        require(slot not in slots)
        slots.add(slot)
        seen[key] = item
    return sorted(seen.values(), key=lambda s: (s["ts"], s["id"])), graph, len(samples)-len(seen)


def run(raw, tenant, now, mode="observe"):
    require(mode in ("observe", "recommend"))
    samples, graph, duplicates = normalize(raw, tenant, now)
    latest = {(s["service"], s["region"]): s["ts"] for s in samples}
    fresh = all(now - ts <= 300 for ts in latest.values())
    complete = {service for service, _ in latest} == graph.keys()
    report = dict(tenant=tenant, mode=mode, evaluated_at=now, events=len(samples),
                  duplicates=duplicates, fresh=fresh, graph_covered=complete,
                  execution="disabled", streams=len(latest))
    if mode == "recommend" and fresh and complete:
        report["analysis"] = analyze(samples, graph, now)
        report["analysis"].pop("duplicates", None)
    return report


def main():
    try:
        require(len(sys.argv) in (2, 3))
        data = run(sys.stdin.buffer.read(LIMIT+1), sys.argv[1], int(time.time()), *sys.argv[2:])
        output = json.dumps(data, sort_keys=True, allow_nan=False)
        require(len(output) <= 4 * LIMIT)
        print(output)
    except Exception:
        print("Batch rejected or analysis unavailable", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
