# HELIX — Enterprise Reliability Intelligence & Control Plane

**Owner and maintainer:** [Shailesh Arora](https://github.com/shai-ar) · [Proprietary rights](NOTICE.md) · [Contribution terms](../../CONTRIBUTING.md) · [Third-party notices](THIRD_PARTY.md)

[Engineering Intelligence Lab](../../README.md) · [Platform and reliability](../README.md) · [Architecture](docs/architecture.md) · [Runbooks](docs/operations.md)

HELIX is a Python reservation service backed by SQLite. Its central invariant is simple. A successful booking consumes one unit of inventory, and replaying the same request consumes none. The tests exercise that rule under contention and after failures.

A second experiment evaluates a proposed release against a service-level objective. The local gate uses a time budget. The live gate reads request metrics from Prometheus.

For a single local verification run, use `make verify` in the service directory. The [OpenAPI contract](openapi.json) describes the authenticated interface. The [telemetry guide](docs/telemetry.md) covers read-only reliability analysis.

See the [packaging guide](docs/packaging.md) for portable builds, OS services, Docker and Kubernetes.

## What to inspect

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

Use Python 3.11 or later with SQLite. From the repository root, enter the service directory first.

```sh
cd 08-platform-reliability/helix-control-plane
```

Run the tests and start a disposable service in **terminal 1** using a POSIX shell. The temporary directory keeps this run separate from any existing database.

```sh
python -m unittest discover -s tests -v
demo_dir=$(mktemp -d)
HELIX_HOST=127.0.0.1 HELIX_PORT=8765 HELIX_DB="$demo_dir/demo.sqlite3" HELIX_TEST_MODE=1 python -m helix.server
```

In **terminal 2**, enter the same service directory and run the following commands. Repeat the reservation request with the same key. On a fresh database the first response creates a booking and the second returns the original booking with `replayed` set to `true`. Inventory stays at 19 after the replay.

```sh
export HELIX_BASE=http://127.0.0.1:8765
curl -fsS "$HELIX_BASE/readyz"
curl -fsS "$HELIX_BASE/reservations" \
  -H 'Content-Type: application/json' -H 'Idempotency-Key: demo-001' \
  -d '{"customer_id":"customer-1","item_id":"room-101"}'
curl -fsS "$HELIX_BASE/inventory/room-101"
```

### Fault and load exercises

Keep the same terminals open. The fault drill temporarily rejects a request with HTTP 503 and then retries it after recovery. The burst deliberately exceeds the initial inventory. Expect HTTP 409 responses once it sells out.

```sh
python scripts/exercise.py
python scripts/load.py --base "$HELIX_BASE" --requests 50 --workers 5
curl -fsS "$HELIX_BASE/metrics"
```

Stop the server with Ctrl+C in terminal 1. Test mode enables the loopback fault endpoint. Keep it confined to an isolated local instance. A new temporary directory resets the inventory for another run.

### Containers and orchestration

```bash
docker compose up --build
kubectl apply -k deploy
```

The Kubernetes manifest is a **single-replica laboratory configuration** with ephemeral storage. It is not a multi-replica database architecture; scaling the API requires changing the persistence layer first. The compose stack includes Prometheus, Grafana and Alertmanager with a local-only notification sink. The Grafana demo permits anonymous read-only access **on loopback only**. Never reuse that authentication setting in public deployments.

## Release control

Calculate the remaining downtime allowance before a release. This example leaves 18.2 of the original 43.2 minutes available.

```bash
python -m helix.release_gate --slo 99.9 --window-minutes 43200 --bad-minutes 10 --release-cost-minutes 15
```

The gate blocks a release when observed and projected downtime together exceed the window budget. This is a deliberately conservative illustrative gate, not a substitute for multiwindow burn-rate alerts or human incident command.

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

## Local verification

Run `python -B -m scripts.verify_lab` from this directory. The exercise creates
a temporary SQLite store and an ephemeral loopback listener. It checks recovery,
then accounts for 50 concurrent requests against the 19 remaining units and
checks the duration histogram. Run `python -I scripts/audit.py` for the
source and workflow pattern audit. These checks do not authorize deployment.

The live gate accepts only local Prometheus on port 9090. It uses one evaluation
timestamp, rejects redirects and requires a healthy recent scrape. Scrape health
cannot establish complete coverage of the requested historical window.
The Kubernetes policy requires a network-policy-capable CNI and restricts
ingress to same-namespace pods labeled `helix-client=true`. The lab lacks
authenticated user and tenant boundaries. Keep it isolated.

### Additional controls

- [Mutual TLS, role permissions, tenant storage and quotas](docs/identity.md)
- [Encrypted offline backup and restore](docs/backup.md)
- [Fault controls, replay behavior and release status](docs/security.md)
- [Declared dependency inventory](sbom.cdx.json) and [third-party notices](THIRD_PARTY.md)

The reservation server uses the standard library. The separate backup command
requires the approved dependencies in requirements-backup.txt. Run
`python -B -m scripts.readiness` for local verification and release blockers.
