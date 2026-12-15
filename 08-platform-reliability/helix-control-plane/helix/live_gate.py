"""Fail-closed live Prometheus release gate using request-based SLI counters."""
import argparse
import json
import math
import re
import urllib.parse
import urllib.request


def prometheus_scalar(base_url, query, timeout=5):
    url = base_url.rstrip("/") + "/api/v1/query?" + urllib.parse.urlencode({"query": query})
    with urllib.request.urlopen(url, timeout=timeout) as response:
        data = json.loads(response.read(1024 * 1024))
    if data.get("status") != "success" or data.get("data", {}).get("resultType") != "vector":
        raise ValueError("invalid Prometheus response")
    results = data["data"]["result"]
    if len(results) != 1:
        raise ValueError("missing or ambiguous SLI data")
    value = float(results[0]["value"][1])
    if not math.isfinite(value) or value < 0:
        raise ValueError("nonfinite or negative SLI")
    return value


def evaluate(total, bad, slo, projected_bad=0):
    if not math.isfinite(total) or not math.isfinite(bad) or total <= 0 or bad < 0 or bad > total or not 0 < slo < 100 or projected_bad < 0:
        raise ValueError("invalid SLI inputs")
    budget = total * (1 - slo / 100)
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
    if not re.fullmatch(r"[1-9][0-9]*[smhdw]", args.window):
        parser.error("window must be a positive Prometheus duration")
    selector = 'helix_http_requests_total{route="/reservations"'
    total_query = 'sum(increase(' + selector + ',status=~"2..|5.."}[' + args.window + ']))'
    bad_query = 'sum(increase(' + selector + ',status=~"5.."}[' + args.window + ']))'
    try:
        total = prometheus_scalar(args.prometheus_url, total_query)
        bad = prometheus_scalar(args.prometheus_url, bad_query)
        result = evaluate(total, bad, args.slo, args.projected_bad)
    except (ValueError, KeyError, TypeError, OSError, urllib.error.URLError, json.JSONDecodeError) as exc:
        print(json.dumps({"allow": False, "error": str(exc), "reason": "telemetry unavailable or invalid"}))
        raise SystemExit(3)
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if result["allow"] else 2)


if __name__ == "__main__":
    main()
