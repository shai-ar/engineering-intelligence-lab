"""Fail-closed live Prometheus release gate using request-based SLI counters."""
import argparse
import json
import math
from decimal import Decimal
import re
import urllib.parse
import http.client
import time


def _unique(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("ambiguous response")
    return result


def prometheus_scalar(base_url, query, timeout=5, *, at=None):
    if base_url not in ("http://127.0.0.1:9090", "http://localhost:9090"):
        raise ValueError("unapproved telemetry destination")
    at = int(time.time()) if at is None else at
    params = urllib.parse.urlencode({"query": query, "time": at})
    connection = http.client.HTTPConnection("127.0.0.1", 9090, timeout=timeout)
    try:
        connection.request("GET", "/api/v1/query?" + params)
        response = connection.getresponse()
        if response.status != 200 or response.headers.get_content_type() != "application/json":
            raise ValueError("unexpected telemetry response")
        raw = response.read(1048577)
        if len(raw) > 1048576:
            raise ValueError("oversized response")
    finally:
        connection.close()
    data = json.loads(raw.decode("utf8"), object_pairs_hook=_unique)
    if (not isinstance(data, dict) or data.get("status") != "success"
            or data.get("warnings") or not isinstance(data.get("data"), dict)
            or data["data"].get("resultType") != "vector"):
        raise ValueError("invalid Prometheus response")
    results = data["data"]["result"]
    if not isinstance(results, list) or len(results) != 1 or not isinstance(results[0], dict):
        raise ValueError("missing or ambiguous SLI data")
    pair = results[0]["value"]
    if (not isinstance(pair, list) or len(pair) != 2 or type(pair[0]) not in (float, int)
            or pair[0] != at or not isinstance(pair[1], str)):
        raise ValueError("invalid sample")
    value = float(pair[1])
    if not math.isfinite(value) or value < 0:
        raise ValueError("invalid SLI")
    return value


def evaluate(total, bad, slo, projected_bad=0):
    if not math.isfinite(projected_bad) or not math.isfinite(total) or not math.isfinite(bad) or total <= 0 or bad < 0 or bad > total or not 0 < slo < 100 or projected_bad < 0:
        raise ValueError("invalid SLI inputs")
    budget = float(Decimal(str(total)) * (100 - Decimal(str(slo))) / 100)
    remaining = budget - bad - projected_bad
    return {"allow": remaining >= 0, "eligible_requests": round(total, 2), "failed_requests": round(bad, 2),
            "budget_requests": round(budget, 3), "remaining_after_release": round(remaining, 3)}


def main():
    parser = argparse.ArgumentParser(description="Gate a release against observed eligible requests")
    parser.add_argument("--prometheus-url", required=True)
    parser.add_argument("--slo", type=float, default=99.9)
    parser.add_argument("--window", default="30d")
    parser.add_argument("--projected-bad", type=float, default=0)
    args = parser.parse_args()
    if not re.fullmatch(r"[1-9][0-9]{0,7}[smhdw]", args.window):
        parser.error("window must be a positive Prometheus duration")
    selector = 'helix_http_requests_total{job="helix",route="/reservations"'
    total_query = 'sum(increase(' + selector + ',status=~"2..|5.."}[' + args.window + ']))'
    bad_query = 'sum(increase(' + selector + ',status=~"5.."}[' + args.window + ']))'
    try:
        at = int(time.time())
        def scalar(query):
            return prometheus_scalar(args.prometheus_url, query, at=at)

        if scalar('count(up{job="helix"})') != 1:
            raise ValueError("ambiguous target")
        if scalar('sum(up{job="helix"})') != 1 or not 0 <= scalar(
                'time() - min(timestamp(up{job="helix"}))') <= 60:
            raise ValueError("unhealthy scrape")
        total = scalar(total_query)
        bad = scalar(bad_query)
        if not 0 <= time.time() - at <= 15:
            raise ValueError("expired evaluation")
        result = evaluate(total, bad, args.slo, args.projected_bad)
    except (ValueError, KeyError, TypeError, OSError, http.client.HTTPException, RecursionError, OverflowError):
        print(json.dumps({"allow": False, "reason": "telemetry unavailable or invalid"}))
        raise SystemExit(3)
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if result["allow"] else 2)


if __name__ == "__main__":
    main()
