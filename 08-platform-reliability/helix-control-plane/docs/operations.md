# Service ownership, objectives and incident response

**Owner:** repository maintainer; production on-call assignment is intentionally unspecified. **Critical path:** HTTP reservation > inventory transaction > durable acknowledgment.

## Proposed service objectives (not measured production SLOs)

- Availability: 99.9% successful eligible reservation operations over rolling 30 days, excluding expected business conflicts (409).
- Latency: 99% of eligible operations under 250 ms at a documented target load in the target environment.
- Integrity: zero successful duplicate consumption for a matching idempotency key and zero negative inventory counts; test every change.

The availability denominator includes accepted, authenticated, valid, service-side requests. Define client cancellation, overload admission, maintenance and regional routing carefully before adoption. 99.9% in 30 days yields approximately 43.2 minutes of allowable bad time. Operations need request-based SLIs for real traffic, plus synthetics that detect total outage when traffic is zero.

## Runbook: elevated 5xx

1. Declare incident and capture scope, recent deployment IDs, request rate and failing regions. Freeze progressive releases.
2. Compare server error ratio, dependency latency, saturation, disk space and DB lock wait. Is the fault local, regional or global?
3. If correlated with deployment, roll back to last known good artifact using deployment controller. Do not blindly replay a non-idempotent booking.
4. Apply rate limits or shed noncritical traffic before overwhelming stores; verify customer impact and SLO recovery.
5. Preserve timestamps, trace IDs, decisions, mitigation and a follow-up issue. Run a blameless review and add a regression test.

## Runbook: WAL or storage failure

Stop writers; preserve evidence; validate restore source and consistency; restore to an isolated instance; run integrity checks and reconcile booking IDs before routing traffic. Never reinitialize an active store as a recovery tactic.

## Runbook: region failure (target design)

Verify fencing and that the previous writer can no longer accept writes. Promote verified replica within declared RPO, shift edge traffic gradually, perform inventory reconciliation, then restore redundancy. Without fencing, prefer short unavailability to overselling.

## Alert design

Page on actionable user-impacting symptoms and missing endpoints, not each pod restart. Route degradation tickets separately. For production, add 1h/5m and 6h/30m multiwindow burn-rate alerts using request counters and enough sustained traffic; tune after observing alert noise and actual customer impact.

## Local observability loop

The compose stack collects request status counters and bounded-cardinality duration histograms every 15 seconds. The Grafana dashboard displays throughput, 5xx fraction, p99 latency and target health. Prometheus evaluates availability, elevated error ratio and tail-latency rules. Alertmanager runs with a no-op receiver for development; wire a secured receiver and escalation routing before any on-call use.

The live release policy queries eligible 2xx/5xx operations from Prometheus over a configured rolling window. It fails closed for absent or invalid data; business inventory conflicts are intentionally excluded. Prometheus data retention must cover the selected window, or shorten the window for lab exercises while retaining an explicit production policy.
