# Trustworthy enterprise agentic systems: evidence matrix

Research draft, 2026-12-14. This matrix distinguishes component evidence from end-to-end scenario validation. No production deployment or independent review is claimed.

| Scenario | Candidate reference | Observed evidence | Remaining acceptance |
|---|---|---|---|
| Revenue assurance and reconciliation | [AI Lab specification](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/specs/revenue-assurance.md) | Scenario-specific results not established here | Reconciliation correctness, malformed records, retry and audit |
| Service desk triage and human escalation | AI Lab coordinator | Scenario-specific results not established here | Escalation, timeout, human override, redaction |
| Secure delivery and vulnerability remediation | [Durable approval PR #10](https://github.com/shai-ar/ai-engineering-research-lab/pull/10) | Merged component, not integrated scenario | Remediation evidence, approval binding, partial failure |
| Governed retrieval and prompt injection resistance | [Authorization PR #12](https://github.com/shai-ar/ai-engineering-research-lab/pull/12), [normalization PR #11](https://github.com/shai-ar/ai-engineering-research-lab/pull/11) | 34 total tests at normalization head, including eight authorization/normalization tests | Retrieval injection, source trust, tenant boundary, live adapters |
| Multi-agent investigation and tenant isolation | [Session PR #15](https://github.com/shai-ar/ai-engineering-research-lab/pull/15) | Nine session tests; storage boundary only | Scoped handoffs, cycle/depth/concurrency budgets, cancellation, trace correlation |
| Durable approval, retry and recovery | PR #10 and PR #15 | Session contention, restart, stale version and fork tests passed | Integrated approval/recovery, crash during commit, external idempotency |

## Reproduction and immutable evidence

- Authorization and normalization: head `81602f302da40651740811a7145ffd9086be1225`, [CI job](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/49158062966/job/151220159350), 34 tests in 0.776s. Run `python -m unittest discover -s tests -p test_output_normalization.py -v` and `python -m unittest discover -s tests -p test_precall_authorization.py -v` from that revision. Normalization remains unmerged.
- Session lineage: head `4575eface8e75e7145f1a653bec80fea4e2a6a50`, [CI job](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/49205971946/job/151374301419), 38 tests in 0.950s, nine session tests. Run `python -m unittest discover -s tests -p test_session_lineage.py -v`. [ADR](https://github.com/shai-ar/ai-engineering-research-lab/blob/4575eface8e75e7145f1a653bec80fea4e2a6a50/docs/session-lineage.md). Review-ready, unmerged.

Counts are separate revision-specific observations, not additive. Durations are suite execution times, not throughput benchmarks.

## Integration contract and next experiment

[Issue #8](https://github.com/shai-ar/ai-engineering-research-lab/issues/8) owns typed handoffs, capability intersection, bounded spawning and cancellation. The integration experiment should bind authenticated tenant, trace and session identity at the trusted orchestration boundary; derive child capabilities from parent and policy intersection; reject cycles and exhausted budgets before dispatch; release reservations on failure; propagate cancellation and correlate redacted audit events. These are proposed acceptance criteria, not implemented behavior. Keep the handoff implementation independent until its owner delivers a reviewable revision.

Each scenario must report happy path, unauthorized action, malformed/untrusted input, timeout, retry/idempotency, partial failure, audit/redaction and human override where applicable. Record exact code revision, test command, CI job, observed result and limitations. Do not infer scenario success from component tests.

## Controlled composition evidence — 2026-12-14

The [expanded experiment job](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49218294682/job/151413762753) passed on review head `2584b6c14746e49d54b14b436d89d7b05537a6c3`, including pinned source assembly, experiment execution and artifact upload. The preceding [measured run](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49207449913/job/151379057184) recorded 82 matched fixtures, 76 negative-control violations and zero protected violations; five partial E6 assertions passed. Reproduce using the [workflow](.github/workflows/agentic-experiments.yml). These are component and partial composition results, not six accepted enterprise scenarios. The latest job summary confirms execution success but its raw result contents have not been independently inspected. E5 remains dependent on issue #8; full E6 requires delegation and cross-stage crash/reconciliation evidence.
