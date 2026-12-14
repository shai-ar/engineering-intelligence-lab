# Engineering trustworthy enterprise agentic AI systems

Reference architecture, security, governance, resilience and reproducible engineering patterns

Research draft — 2026-12-14. Not peer reviewed. No production deployment claimed.

## Abstract
Agentic systems combine uncertain model outputs with deterministic software that may exercise consequential capabilities. This paper proposes a reference architecture that separates authorization, untrusted output normalization, durable state and human approval from model reasoning. Offline experiments provide initial evidence for individual controls; integrated enterprise behavior and live SDK compatibility remain research questions.

## Research question and method
Can explicit trust boundaries and transactional state reduce unauthorized execution and inconsistent recovery without relying on model compliance? Evaluate each control with deterministic synthetic fixtures, positive and negative tests, commit-specific CI and documented limitations. Compare component behavior against its acceptance contract, not against an unmeasured baseline. No causal performance improvement is claimed.

## Reference architecture
Authenticate tenant and actor at ingress; authorize each tool invocation before dispatch; normalize untrusted results against an allowlist; checkpoint state with optimistic version checks; bind consequential actions to explicit human approval. Proposed scoped handoffs derive child capabilities from parent and policy intersection and enforce depth, concurrency, cancellation and trace correlation. The latter remains an integration requirement, not a verified implementation.

## Observed findings
Authorization and normalization: [revision 81602f3](https://github.com/shai-ar/ai-engineering-research-lab/commit/81602f302da40651740811a7145ffd9086be1225), [CI job](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/49158062966/job/151220159350), 34 tests in 0.776s, including eight authorization and normalization tests. Authorization merged; normalization unmerged at observation.

Session lineage: [revision 4575efa](https://github.com/shai-ar/ai-engineering-research-lab/commit/4575eface8e75e7145f1a653bec80fea4e2a6a50), [CI job](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/49205971946/job/151374301419), 38 tests in 0.950s, including nine session tests. Tests cover tenant-scoped access, stale writes, concurrent checkpoints, fork isolation, malformed inputs, restart and storage contention. Review-ready, unmerged at observation.

These counts describe distinct revisions and must not be added. Suite durations are not latency or throughput benchmarks. Passing tests demonstrate only exercised contracts.

## Evaluation plan
Use the [six-scenario evidence matrix](AGENTIC-RESEARCH-EVIDENCE.md) to record integrated happy paths, unauthorized actions, malformed inputs, timeout, retry, partial failure, redaction and human override. Pin code and dependencies; record environment and exact commands. Report failures as well as successes. Compare alternatives including in-memory state, transactional snapshots and event sourcing; evaluate distributed consistency separately.

## Limitations and future work
Synthetic fixtures do not establish production safety, real model behavior, external authentication, distributed consistency, complete audit history or end-to-end cancellation. Related-work review, vendor SDK comparison, integrated experiments, independent review and publication licensing remain outstanding. No claims of novelty or superiority are made.

## Reproduction
See the [evidence matrix](AGENTIC-RESEARCH-EVIDENCE.md) for immutable revisions, commands and CI logs. Publication should retain source links and explicit maturity labels.
