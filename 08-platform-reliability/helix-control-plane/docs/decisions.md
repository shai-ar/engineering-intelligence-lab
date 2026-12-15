# Architecture decision records

## ADR-001: Begin with a correct transactional kernel

**Decision:** Python standard library HTTP and SQLite WAL for an inspectable, dependency-light proof of correctness. **Alternative:** Kubernetes microservices with distributed cache. **Rationale:** An inventory system that oversells under retries is not made reliable by adding orchestration. **Consequence:** Single-node writes are the bottleneck and no horizontal write scale is claimed.

## ADR-002: At-least-once delivery requires idempotency

**Decision:** stable client-provided idempotency key with durable uniqueness and response replay. **Trade-off:** long-term retention/expiry and request fingerprinting must be designed for production; the reference retains records indefinitely.

## ADR-003: Release based on error budget

**Decision:** fail-closed CLI gate with budget projected from observed bad minutes and release cost. **Alternative:** blanket freeze windows and subjective sign-off. **Consequence:** data quality and selection of the projected cost matter; no real SLI feed is wired in this phase.

## ADR-004: Prefer fencing over ambiguous active-active writes

**Decision:** the multi-region design document favors single-writer inventory ownership per shard and explicitly controlled failover. **Rejected:** unconstrained eventually consistent active-active writes for finite inventory. **Consequence:** cross-region write routing and ownership transfers trade latency for correctness.

## ADR-005: Keep experiments non-public

**Decision:** injected faults require explicit test mode and loopback origin. **Consequence:** production-grade authentication and network policy remain prerequisites for any external exposure.
