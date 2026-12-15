# HELIX | Reliability Control Plane

**An independently authored, executable reliability engineering reference system.**

HELIX demonstrates how an engineering organization can make service reliability measurable, recoverable and a release-time constraint rather than an afterthought. The reference workload is an inventory-backed reservation API: a deliberately small business domain with difficult correctness requirements under concurrency, retries, deployment changes and partial failure.

> Status: reference implementation. The local transaction and recovery paths are executable and covered by tests. Multi-region operation, external paging and cloud-scale deployment are architecture exercises until independently validated in their target environments. No uptime, throughput or latency figures are claimed without test evidence.

## Value proposition

| Operational risk | HELIX control | Inspectable proof |
|---|---|---|
| Duplicate reservations during retries | Idempotency key and atomic inventory decrement | `tests/test_reservations.py` |
| Overselling under contention | Conditional SQL update in one transaction | Concurrent request regression |
| Failure without detection | Prometheus metrics, probes, SLO alert rules | `/metrics`, `observability/alerts.yml` |
| Changes degrading reliability | Deterministic error-budget release gate | `helix/release_gate.py` and tests |
| Faults escaping preproduction | Chaos and burst load exercises | `scripts/exercise.py`, `scripts/load.py` |
| Unreviewable operational choices | Decision records, runbooks and ownership boundaries | `docs/` |
| Environment drift | Container and Kubernetes declarations | `Dockerfile`, `deploy/` |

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
 # For a separate, disposable fault drill, stop the first server, then start:
HELIX_TEST_MODE=1 HELIX_DB=/tmp/helix-fault.sqlite3 python -m helix.server
# from another terminal:
python scripts/exercise.py
python scripts/load.py --requests 200 --workers 10
```

Use a disposable local database for exercises: `HELIX_DB=/tmp/helix-demo.sqlite3 python -m helix.server`. `/admin/fault` is disabled unless `HELIX_TEST_MODE=1` and bound to loopback. Do not expose test mode on public interfaces.

### Containers and orchestration

```bash
docker compose up --build
kubectl apply -f deploy/kubernetes.yaml
```

The Kubernetes manifest is a **single-replica laboratory configuration** with ephemeral storage. It is not a multi-replica database architecture; scaling the API requires changing the persistence layer first. The compose overlay adds Prometheus for a local metrics loop.

## Release control

Error budget is a quantitative production decision, not a dashboard decoration:

```bash
python -m helix.release_gate --slo 99.9 --window-minutes 43200 --bad-minutes 10 --release-cost-minutes 15
```

A release is blocked if the observed plus projected bad minutes exceeds the SLO window budget. This is a deliberately conservative illustrative gate, not a substitute for multiwindow burn-rate alerts or human incident command.

## Engineering review

- [System boundaries, failure modes, and multi-region progression](docs/architecture.md)
- [SLOs, alert philosophy, operational runbooks](docs/operations.md)
- [Capacity methodology, chaos, release safety](docs/validation.md)
- [Engineering decisions](docs/decisions.md)
- [Rights, third-party notices and public contribution policy](NOTICE.md)

## Operational safety and ownership

All original HELIX implementation and documents are copyright © 2026 Shailesh Arora. **All rights reserved.** Public visibility does not grant a general redistribution, reuse or commercial license; third-party platform and tool licenses remain their respective owners' property. Do not copy real customer records or secrets into demonstrations. This repository is a reference implementation, not evidence that the author operated Booking.com infrastructure.
