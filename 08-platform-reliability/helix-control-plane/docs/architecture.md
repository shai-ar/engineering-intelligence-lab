# Architecture, invariants and failure domains

## Scope and trust boundaries

The HTTP process is stateless except for a synchronized metrics counter and optional test fault state. Booking correctness lives in SQLite transactions, not in-process locks. `BEGIN IMMEDIATE` serializes writers in the single SQLite database; the conditional update prevents inventory going negative, and the unique idempotency key prevents duplicate bookings. WAL allows concurrent readers. This is a robust **local reference**, not a distributed-consensus protocol.

The HTTP layer has an explicit body-size limit, conservative request validation and no dynamic metric labels; it is not publicly authenticated. Front it with TLS, authentication, rate limiting, edge protection and request deadlines before deployment. Tests intentionally avoid real reservation providers and private user data.

## Multi-region target (not implemented)

1. A globally routed edge selects the closest healthy region using steering and controlled failover.
2. Each region operates a stateless reservation fleet behind an ingress controller and regional load balancer.
3. Inventory writes are pinned to a single authoritative shard/region or coordinated using a transactional database offering the required consistency guarantees. Do not use asynchronous bidirectional replication for last-unit inventory.
4. A durable transactional outbox publishes booking events; consumers use idempotent handlers, backoff, dead-letter queues and replay cursors.
5. Cross-region failover requires fencing/leader leases and a documented RPO/RTO. The control plane must reject dual writers even during network partitions.
6. Production telemetry routes traces via OpenTelemetry Collector, metrics to Prometheus/Thanos, logs to Loki/OpenSearch, and pages via Alertmanager. Regional alerts roll up to end-to-end availability and customer impact.

## Core failure-mode analysis

| Failure | Local behavior | Production design requirement |
|---|---|---|
| Duplicate client retry | Original response returned | Persistent dedupe retention and request fingerprint |
| Parallel last-unit bookings | Exactly one succeeds | Serializability across all writers |
| DB locked | Request may time out with 503 | Pool sizing, admission limits, burn-rate alert |
| Process crash | Committed WAL survives if volume survives | Backups, restore drills, durable volume |
| Region partition | Not exercised | Writer fencing, controlled promotion, no split brain |
| Deployment regression | Gate available as CLI | Progressive rollout controller, per-cohort SLO comparison |
| Traffic surge | Bounded local load script | Multi-dimensional capacity model and load-shedding |

## Quantitative models

* Availability budget in minutes: `window_minutes × (1 − SLO/100)`.
* Little's law: average concurrent work `L = arrival_rate × mean_latency` in a steady state; apply separate queueing, peak and tail factors.
* Sustainable throughput must be measured at an acceptable p95/p99 latency, saturation and error threshold. No benchmark performed on a single laptop proves production capacity.

## Security review

Do not enable test fault routes in externally reachable environments. The localhost check is a defense-in-depth restriction, not a complete authentication mechanism. Avoid exposing Prometheus directly, protect management endpoints, rotate credentials, sign container images, pin runtime dependencies by digest in production, run vulnerability scans, enforce network policies and restore encrypted backups regularly.

## Concurrency planning

`helix.capacity` uses an iterative Erlang-B recurrence to derive Erlang-C queue-wait probability without large factorials. It then searches for the smallest worker count meeting a queueing deadline target. Inputs are arrival rate, observed per-worker service rate, queue deadline and objective percentile. The model assumes stationary Poisson arrivals, independent exponential service times and homogeneous workers. Real workloads typically violate those assumptions; treat the result as a starting hypothesis for ramp testing, not an autoscaling policy.
