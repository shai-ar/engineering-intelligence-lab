"""Deterministic error-budget policy; nonzero exit blocks deployment."""
import argparse
import json
import math
from decimal import Decimal


def decision(slo, window_minutes, bad_minutes, release_cost_minutes):
    if not all(map(math.isfinite, (slo, window_minutes, bad_minutes, release_cost_minutes))):
        raise ValueError("nonfinite policy input")
    if not 0 < slo < 100 or window_minutes <= 0 or min(bad_minutes, release_cost_minutes) < 0:
        raise ValueError("invalid budget inputs")
    budget = float(Decimal(str(window_minutes)) * (100 - Decimal(str(slo))) / 100)
    remaining = budget - bad_minutes - release_cost_minutes
    return {"allow": remaining >= 0, "budget_minutes": round(budget, 4), "remaining_after_release_minutes": round(remaining, 4)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--slo", type=float, required=True)
    parser.add_argument("--window-minutes", type=float, required=True)
    parser.add_argument("--bad-minutes", type=float, required=True)
    parser.add_argument("--release-cost-minutes", type=float, required=True)
    args = parser.parse_args()
    try:
        result = decision(args.slo, args.window_minutes, args.bad_minutes, args.release_cost_minutes)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if result["allow"] else 2)


if __name__ == "__main__":
    main()
