# Principal reliability engineering interview exercise

**Scenario:** a reservation system has 20 remaining units. A client submits a successful booking but times out before receiving the acknowledgment. It retries from another region while 40 other users compete for the same inventory. During the incident, the primary region becomes unreachable and an operator must decide whether to promote the standby region.

## Candidate prompt (45–60 minutes)

- Define correctness, availability and latency objectives, including which business outcomes must not count as infrastructure errors.
- Design a concurrency-safe idempotency contract, including mismatched duplicate payloads and dedupe retention.
- Explain commit acknowledgment, recovery, region ownership, write fencing and possible split-brain modes.
- Develop an operational plan for traffic surge, high 5xx, elevated p99 and a bad canary release.
- Propose a capacity test with arrival profile, saturation point, resource envelopes and pass/fail criteria.

## Evaluation rubric

| Dimension | Strong evidence |
|---|---|
| Invariants | Explicit transactional boundaries, concurrent last-unit correctness and durable replay |
| Failure reasoning | Identifies ambiguity between timeout and failure; never blindly retries non-idempotent side effects |
| Distributed tradeoffs | Differentiates asynchronous replication from linearizable inventory ownership |
| Operability | Defines measurable SLIs, actionable alerts, rollback path and incident communication |
| Capacity | Separates useful throughput from raw requests, tracks queueing and tail latency |
| Leadership | Teaches rationale, documents decisions, proposes safe adoption milestones and identifies risks |

**Reference solution:** `helix/store.py` demonstrates the local transactional kernel; `docs/architecture.md` documents the network and cross-region decisions that remain to be implemented. Candidate discussions should identify limits in the reference implementation rather than assume it is production-ready.
