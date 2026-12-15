# HELIX | Reliability Control Plane

**An independently authored, executable reliability engineering reference system.**

HELIX demonstrates how an engineering organization can make service reliability measurable, recoverable and a release-time constraint rather than an afterthought. The reference workload is an inventory-backed reservation API: a deliberately small business domain with difficult correctness requirements under concurrency, retries, deployment changes and partial failure.

> Status: reference implementation. The local transaction and recovery paths are executable and covered by tests. Multi-region operation, external paging and cloud-scale deployment are architecture exercises until independently validated in their target environments. No uptime, throughput or latency figures are claimed without test evidence.

## Value proposition

| Operational risk | HELIX control | Inspectable proof |
|---|---|---|
| Duplicate reservations during retries | Idempotency key and atomic inventory decrement | `tests/test_reservations.py` |
| Overselling under contention | Conditional SQL update in one transaction | Concurrent request regression |
| Failure without detection | Prometheus metrics, Grafana dashboard, Alertmanager rules, probes | `/metrics`, `observability/` |
| Changes degrading reliability | Live Prometheus-backed and deterministic release gates | `helix/live_gate.py`, `helix/release_gate.py` |
| Faults escaping preproduction | Chaos and burst load exercises | `scripts/exercise.py`, `scripts/load.py` |
| Unreviewable operational choices | Decision records, runbooks and ownership boundaries | `docs/` |
| Environment drift | Container and Kubernetes declarations | `Dockerfile`, `deploy/` |
| Unjustified scaling guesses | Erlang-C tail-wait capacity model | `helix/capacity.py` and tests |

## Architecture

```mermaid
flowchart LR
  C[Client / synthetic traffic] --> API[Reservation API · Python stdlib HTTP]
  API --> STORE[(SQLite WAL · local reference store)]
  API --> M[Prometheus /metrics]
  P[Prometheus] --> M
  P --> A[Local alert-rule evaluation]
  G[Release budget gate] --> D[Deployment decision]
  T[Regression + chaos + load] --> API
  K[Kubernetes manifests] --> API
```

**Transactional invariant:** a successful booking decrements exactly one available unit, never below zero; repeating the same idempotency key and same request returns the original booking; reusing the key with a different payload yields conflict. The production scaling path replaces the local store with a durable regional SQL cluster and explicitly addresses cross-region consistency.

## Quick start

Python 3.11+; no application dependencies:

```bash
python -m unittest discover -s tests -v
python -m helix.server
# separate terminal
curl -s http://127.0.0.1:8080/healthz
curl -s -X POST http://127.0.0.1:8080/reservations \
  -H 'Content-Type: application/json' -H 'Idempotency-Key: demo-001' \
  -d '{"customer_id":"customer-1","item_id":"room-101"}'
curl -s http://127.0.0.1:8080/metrics
HELIX_TEST_MODE=1 python -m helix.server # use this mode only on loopback for the fault drill
# in another terminal
python scripts/exercise.py
python scripts/load.py --requests 200 --workers 10
```

Use a disposable local database for exercises: `HELIX_DB=/tmp/helix-demo.sqlite3 python -m helix.server`. `/admin/fault` is disabled unless `HELIX_TEST_MODE=1` and bound to loopback. Do not expose test mode on public interfaces.

### Containers and orchestration

```bash
docker compose up --build
kubectl apply -k deploy
```

The Kubernetes manifest is a **single-replica laboratory configuration** with ephemeral storage. It is not a multi-replica database architecture; scaling the API requires changing the persistence layer first. The compose stack includes Prometheus, Grafana and Alertmanager with a local-only notification sink. The Grafana demo permits anonymous read-only access **on loopback only**. Never reuse that authentication setting in public deployments.

## Release control

Error budget is a quantitative production decision, not a dashboard decoration:

```bash
python -m helix.release_gate --slo 99.9 --window-minutes 43200 --bad-minutes 10 --release-cost-minutes 15
```

A release is blocked if the observed plus projected bad minutes exceeds the SLO window budget. This is a deliberately conservative illustrative gate, not a substitute for multiwindow burn-rate alerts or human incident command.

When Prometheus has sufficient request history, use the live request-based gate instead:

```bash
python -m helix.live_gate --prometheus-url http://127.0.0.1:9090 --slo 99.9 --window 30d --projected-bad 3
python -m helix.capacity --arrival-rps 600 --service-rps 35 --deadline-ms 100 --target 0.99
```

The live gate exits nonzero when the budget is exhausted **or telemetry is missing**, making it suitable as a release workflow guard once connected to target-environment metrics. The queueing model assumes Poisson arrivals and exponential service times; validate against workload traces and measured saturation before using it for provisioning decisions. View the local dashboard at `http://127.0.0.1:3000` (Prometheus at `:9090`, Alertmanager at `:9093`).

## Deployment automation and controls

GitHub Actions runs transaction tests, regression policy checks, isolated HTTP fault recovery and bounded load exercises on each push and pull request. Build/run the local stack with `docker compose up --build`; the Kubernetes manifest is a lab-only single-writer configuration. Root-level CI workflows are installed under `.github/workflows` in the host portfolio repository.

## Engineering review

- [System boundaries, failure modes, and multi-region progression](docs/architecture.md)
- [SLOs, alert philosophy, operational runbooks](docs/operations.md)
- [Capacity methodology, chaos, release safety](docs/validation.md)
- [Engineering decisions](docs/decisions.md)
- [Onboarding and mentorship](docs/onboarding.md) · [Reliability interview exercise](docs/interview-exercise.md)
- [Security and deployment boundaries](docs/security.md)
- [Rights, third-party notices and public contribution policy](NOTICE.md)

## Operational safety and ownership

All original HELIX implementation and documents are copyright © 2026 Shailesh Arora. **All rights reserved.** Public visibility does not grant a general redistribution, reuse or commercial license; third-party platform and tool licenses remain their respective owners' property. Do not copy real customer records or secrets into demonstrations. This repository is a reference implementation, not evidence that the author operated Booking.com infrastructure.
