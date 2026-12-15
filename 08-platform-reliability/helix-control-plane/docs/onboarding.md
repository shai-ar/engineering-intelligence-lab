# Engineering onboarding and service ownership

A service owner is responsible for a customer-facing invariant, not only a deployment or dashboard. The entry task in this laboratory is to prove that parallel booking requests never consume more capacity than exists, even after retries and transient failures.

## First engineering session

1. Read the [architecture decision records](decisions.md) and identify why SQLite is a reference store rather than the target scale-out database.
2. Run the regression suite. Explain the `BEGIN IMMEDIATE` and conditional-update invariants without referring to in-process locks.
3. Run the fault exercise against an isolated test-mode process. Observe the 503, recovery and idempotent retry.
4. Open the Grafana dashboard and identify the denominator for reservation availability. Explain why expected 409 business conflicts are not infrastructure errors.
5. Run the capacity estimator, then state which assumptions break under bursty arrivals and heterogeneous requests.
6. Write a mini incident report documenting the signal, customer impact, mitigation, rollback, and follow-up preventive test.

## Review expectations

Every operational change includes a reasoned failure hypothesis, a deterministic test, metrics for detection, rollback instructions, an owner, and an acceptance criterion. Avoid unmeasured performance claims and ensure fault injection is never enabled on external public interfaces.

## Future maintainer responsibilities

Review alert noise and SLO quality weekly, maintain disaster-recovery rehearsals, track capacity saturation and error-budget burn, investigate repeated toil, and facilitate incident reviews without blame. These responsibilities are a proposed operating model for the reference system, not a claim of an active on-call team.
