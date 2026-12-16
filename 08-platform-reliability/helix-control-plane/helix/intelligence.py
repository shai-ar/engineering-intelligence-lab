"""HELIX — Enterprise Reliability Intelligence & Control Plane.

Copyright © 2026 Shailesh Arora. All rights reserved.

Pure analysis of validated, disjoint measurement intervals for one tenant.
No I/O, authorization, live infrastructure access or execution capabilities.
"""
from collections import defaultdict
from hashlib import sha256
from statistics import median, linear_regression

FRESH_SECONDS = 300
ERROR_TARGET = 0.001  # Lab objective, 99.9% successful requests.


def _downstream(service, consumers):
    seen = {service}
    queue = [service]
    while queue:
        for consumer in consumers.get(queue.pop(), ()):
            if consumer not in seen:
                seen.add(consumer)
                queue.append(consumer)
    return sorted(seen)


def _capacity(rows):
    # A local trend is only meaningful with distinct recent sample times.
    points = rows[-12:]
    if len(points) < 3 or len({p["ts"] for p in points}) != len(points):
        return None
    if any(b["ts"] - a["ts"] > FRESH_SECONDS for a, b in zip(points, points[1:])):
        return None
    slope, _ = linear_regression([p["ts"] for p in points],
                                 [p["utilization"] for p in points])
    if slope > 0:
        remaining = 1 - points[-1]["utilization"]
        if remaining <= slope * 86400:
            return round(remaining / slope, 2)
    return None


def _rate(row):
    return row["errors"] / row["requests"] if row["requests"] else None


def analyze(samples, dependencies, now):
    """Report observed window statistics. Forecasts assume constant recent trends."""
    unique = {}
    groups = defaultdict(list)
    consumers = defaultdict(set)
    for consumer, upstream in dependencies.items():
        for provider in upstream:
            consumers[provider].add(consumer)
    for row in samples:
        if unique.setdefault(row["id"], row) != row:
            raise ValueError("conflicting event")
    if len({r["tenant"] for r in unique.values()}) > 1:
        raise ValueError("tenant mismatch")
    for row in unique.values():
        if row["ts"] > now:
            raise ValueError("future observation")
        groups[row["service"], row["region"]].append(row)

    regions, recommendations = [], []
    for (service, region), rows in sorted(groups.items()):
        rows.sort(key=lambda r: (r["ts"], r["id"]))
        current = rows[-1]
        age = now - current["ts"]
        fresh = age <= FRESH_SECONDS
        rate = _rate(current)
        baseline = [_rate(r) for r in rows[:-1][-30:] if r["requests"]]
        threshold = None
        if len(baseline) >= 5:
            center = median(baseline)
            threshold = max(ERROR_TARGET, center + 4.4478 * median(
                abs(x - center) for x in baseline))
        total = sum(r["requests"] for r in rows)
        errors = sum(r["errors"] for r in rows)
        burn = rate / ERROR_TARGET if rate is not None else None
        # Additional requests to exhaust the observed budget as traffic accrues.
        remaining = total - 1000 * errors  # thousandths of an error
        forecast = None
        if fresh and rate is not None:
            if remaining <= 0:
                forecast = 0
            elif rate > ERROR_TARGET:
                excess = 1000 * current["errors"] - current["requests"]
                forecast = (remaining * current["requests"] + excess - 1) // excess
        capacity = _capacity(rows) if fresh else None
        changes = [r["id"] for r in rows if r["change"] and now - r["ts"] <= 900]
        impacted = _downstream(service, consumers)
        hot = current["utilization"] >= 0.9 or (capacity is not None and capacity <= 900)
        breach = rate is not None and rate > ERROR_TARGET
        unknown = not fresh or rate is None
        health = "unknown" if unknown else "degraded" if breach or hot else "within_target"
        evidence = dict(service=service, region=region, latest_id=current["id"],
                        age_seconds=age, health=health, observations=len(rows),
                        requests=total, errors=errors, latest_error_rate=rate,
                        latest_utilization=current["utilization"], burn_multiple=burn,
                        adaptive_threshold=threshold,
                        anomalous=rate > threshold if rate is not None and threshold is not None else None,
                        observed_budget_used=errors / (total * ERROR_TARGET) if total else None,
                        projected_requests_to_budget_exhaustion=forecast,
                        projected_seconds_to_capacity=capacity,
                        recent_change_ids=changes, historical_breaches=sum(
                            _rate(r) > ERROR_TARGET for r in rows[:-1] if r["requests"]),
                        recovery_observed=all(
                            r["requests"] and _rate(r) <= ERROR_TARGET and r["utilization"] < 0.9
                            and now - r["ts"] <= FRESH_SECONDS for r in rows[-3:])
                        and len({r["ts"] for r in rows[-3:]}) == 3 and not hot,
                        release_risk_score=None if unknown else
                        50 * breach + 30 * hot + 20 * bool(changes))
        regions.append(evidence)
        if health != "degraded":
            continue
        kind = "errors" if breach else "capacity"
        key = repr((current["tenant"], service, region, kind)).encode()
        recommendations.append(dict(
            fingerprint=sha256(key).hexdigest(), evidence=evidence,
            affected_services=[service], potential_blast_radius=impacted,
            criticality="shared" if len(impacted) > 1 else "local",
            confidence="limited" if len(baseline) < 5 else "observational",
            action="Review failing requests" if breach else "Review capacity trend",
            policies=["lab-availability-99.9", "read-only"],
            required_approvals=["Separate authorization required for any change"],
            rollback_conditions="Read-only investigation has no mutation to reverse"))
    recommendations.sort(key=lambda r: (
        -r["evidence"]["release_risk_score"], -len(r["potential_blast_radius"]),
        r["fingerprint"]))
    return dict(regions=regions, recommendations=recommendations,
                duplicates=len(samples) - len(unique),
                limitations="Change proximity does not establish cause. Projections assume "
                "constant error rate and linear utilization growth. Reachability estimates "
                "potential impact only. Recovery observations do not verify a mutation.")
