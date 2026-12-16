"""Erlang-C staffing model for a first-order concurrency capacity estimate."""
import argparse
import json
import math


def wait_probability(arrival_rps, service_rps_per_worker, workers):
    """Probability an arrival waits in a stable M/M/c queue."""
    if (type(workers) is not int or not 1 <= workers <= 100000
            or not math.isfinite(arrival_rps) or not math.isfinite(service_rps_per_worker)
            or arrival_rps < 0 or service_rps_per_worker <= 0):
        raise ValueError("invalid queue parameters")
    offered_load = arrival_rps / service_rps_per_worker
    rho = offered_load / workers
    if rho >= 1:
        return 1.0
    if offered_load == 0:
        return 0.0
    # Stable recurrence for Erlang B, avoids factorial and huge powers.
    blocking = 1.0
    for n in range(1, workers + 1):
        blocking = (offered_load * blocking) / (n + offered_load * blocking)
    return blocking / (1 - rho + rho * blocking)


def required_workers(arrival_rps, service_rps_per_worker, queue_deadline_ms, target_fraction, max_workers=1000):
    """Smallest c meeting P(queue delay <= deadline) >= target under M/M/c assumptions."""
    if (type(max_workers) is not int or not all(map(math.isfinite, (
            arrival_rps, service_rps_per_worker, queue_deadline_ms, target_fraction)))):
        raise ValueError("invalid numeric input")
    if not 0 < target_fraction < 1 or queue_deadline_ms < 0 or not 1 <= max_workers <= 100000:
        raise ValueError("invalid objective")
    if arrival_rps < 0 or service_rps_per_worker <= 0:
        raise ValueError("invalid arrival or service rate")
    load = arrival_rps / service_rps_per_worker
    if load >= max_workers or not math.isfinite(max_workers * service_rps_per_worker):
        raise ValueError("target outside model bounds")
    # Advance Erlang B once per worker, including unstable intermediate sizes.
    blocking = 1.0
    for workers in range(1, max_workers + 1):
        blocking = load * blocking / (workers + load * blocking)
        if workers <= load:
            continue
        rho = load / workers
        waiting = blocking / (1 - rho + rho * blocking)
        spare = workers * service_rps_per_worker - arrival_rps
        if spare <= 0:
            continue
        miss = waiting * math.exp(-spare * queue_deadline_ms / 1000)
        if miss <= 1 - target_fraction:
            return {"workers": workers, "predicted_queue_deadline_success": round(1 - miss, 6),
                    "utilization": round(rho, 6)}
    raise ValueError("target cannot be met within max_workers")



def main():
    parser = argparse.ArgumentParser(description="First-order Erlang-C concurrency planner")
    parser.add_argument("--arrival-rps", type=float, required=True)
    parser.add_argument("--service-rps", type=float, required=True)
    parser.add_argument("--deadline-ms", type=float, default=100)
    parser.add_argument("--target", type=float, default=0.99)
    parser.add_argument("--max-workers", type=int, default=1000)
    args = parser.parse_args()
    try:
        result = required_workers(args.arrival_rps, args.service_rps, args.deadline_ms, args.target, args.max_workers)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
