# Engineering trustworthy enterprise agentic AI systems

Reference architecture, security, governance, resilience and reproducible engineering patterns

Research draft — 2026-12-14. Not peer reviewed. No production deployment claimed.

## Abstract
Agentic systems combine uncertain model outputs with deterministic software that may exercise consequential capabilities. This paper proposes a reference architecture that separates authorization, untrusted output normalization, durable state and human approval from model reasoning. Offline experiments provide initial evidence for individual controls; integrated enterprise behavior and live SDK compatibility remain research questions.

## Research question and method
Can explicit trust boundaries and transactional state reduce unauthorized execution and inconsistent recovery without relying on model compliance? Evaluate each control with deterministic synthetic fixtures, positive and negative tests, commit-specific CI and documented limitations. Compare component behavior against its acceptance contract, not against an unmeasured baseline. No causal performance improvement is claimed.

## Reference architecture
Authenticate tenant and actor at ingress; authorize each tool invocation before dispatch; normalize untrusted results against an allowlist; checkpoint state with optimistic version checks; bind consequential actions to explicit human approval. Proposed scoped handoffs derive child capabilities from parent and policy intersection and enforce depth, concurrency, cancellation and trace correlation. The latter remains an integration requirement, not a verified implementation.

## Related work and comparative architecture

Saltzer and Schroeder (1975) establish foundational protection principles [1]. Applying them to agentic workflows suggests denying actions absent explicit authorization, checking authority at each consequential operation, and limiting delegated capabilities. These are architectural applications of established principles, not novel security primitives. NIST's generative AI risk profile [2] supplies a broader lifecycle risk-management context; the experiments here do not establish conformity.

### SDK enforcement boundaries

This preliminary documentation comparison (accessed 2026-12-14) is not a runtime benchmark. The OpenAI migration guide [3] distinguishes Claude Agent SDK pre/post-tool callbacks from OpenAI observational lifecycle hooks. OpenAI's guardrail documentation [4] describes validation and its coverage limitations.

| Concern | Claude Agent SDK pattern (as described in [3]) | OpenAI Agents SDK pattern [3–4] | Portable acceptance test |
|---|---|---|---|
| Before dispatch | Pre-tool callback / permission check | Tool guardrail or approval | Denied request produces zero side effects |
| After dispatch | Post-tool callback | Tool output validation | Invalid or sensitive output cannot reach consumer |
| Delegation | Subagent | Agent-as-tool or handoff, depending on ownership | Child cannot exceed parent authority |
| Continuation | Session continuity | Session or resumable run state | Stale or cross-tenant resume denied |
| Observability | Lifecycle callbacks | RunHooks / AgentHooks | Correlate events without exposing secrets |

Do not assume function-tool guardrails cover hosted tools, handoffs or every execution surface. Enforce policy at the trusted application/service boundary, and test each adapter independently. Conversation continuation is not equivalent to transactional recovery. Claude-side descriptions above rely on a migration guide rather than direct SDK source inspection; direct vendor verification and version-pinned execution remain required.

### References

1. Saltzer, J. H., and Schroeder, M. D. (1975). The Protection of Information in Computer Systems. Proceedings of the IEEE, 63(9), 1278–1308. https://doi.org/10.1109/PROC.1975.9939
2. Autio, C., et al. (2024). Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. NIST AI 600-1. https://doi.org/10.6028/NIST.AI.600-1
3. OpenAI. Migrate from the Claude Agent SDK to the OpenAI Agents SDK. https://developers.openai.com/cookbook/examples/agents_sdk/migrate-from-claude-agent-sdk/readme
4. OpenAI. Agents SDK guardrails. https://openai.github.io/openai-agents-python/guardrails/

## Observed findings
Authorization and normalization: [revision 81602f3](https://github.com/shai-ar/ai-engineering-research-lab/commit/81602f302da40651740811a7145ffd9086be1225), [CI job](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/49158062966/job/151220159350), 34 tests in 0.776s, including eight authorization and normalization tests. Authorization merged; normalization unmerged at observation.

Session lineage: [revision 4575efa](https://github.com/shai-ar/ai-engineering-research-lab/commit/4575eface8e75e7145f1a653bec80fea4e2a6a50), [CI job](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/49205971946/job/151374301419), 38 tests in 0.950s, including nine session tests. Tests cover tenant-scoped access, stale writes, concurrent checkpoints, fork isolation, malformed inputs, restart and storage contention. Review-ready, unmerged at observation.

These counts describe distinct revisions and must not be added. Suite durations are not latency or throughput benchmarks. Passing tests demonstrate only exercised contracts.

## Controlled comparative experiments

GitHub Actions run [49207449913](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49207449913), [job 151379057184](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49207449913/job/151379057184), executed on Python 3.14.4 using PR merge revision aacd7e2ed8c66fe9cef781f05884b1b5d863200b (head 7016c0a84eea864983785279003aab177fe79cfc). Authorization and normalization were sourced from 81602f302da40651740811a7145ffd9086be1225; session and approval from 4575eface8e75e7145f1a653bec80fea4e2a6a50.

| Group | Matched fixtures | Baseline violations | Intervention violations |
|---|---:|---:|---:|
| E1/E2 | 72 | 67 | 0 |
| E3/E4 | 10 | 9 | 0 |

Partial E6 passed its five composed-control assertions (successful job and harness exit status). It has no matched baseline and is not included in the 82 matched fixtures. E5 remains unexecuted. E3 simulates volatile state loss and reopens a store, not process termination; E4 is sequential replay, not concurrency. Separate stores do not prove cross-stage atomicity. The baselines are deliberately unprotected negative controls. No population inference or production safety claim is warranted.

Raw results: [three-file CI artifact](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49207449913/artifacts/16714589397), ZIP SHA-256 73a00de89fdee12e510ecfad69bae6a890ea2d7c78267378a3910ba95a47ca32 as reported by upload logs. Artifact contents have not been independently downloaded or inspected; permanent archival remains required. Reproduction workflow: [.github/workflows/agentic-experiments.yml](.github/workflows/agentic-experiments.yml). Protocol: [AGENTIC-EXPERIMENT-PROTOCOL.md](AGENTIC-EXPERIMENT-PROTOCOL.md).

### Expanded recovery evaluation (14 December 2026)

At head `69f99338eb8c4460dd15863b72c828894762a7a9`, [experimental job 151495734244](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49243565083/job/151495734244) completed successfully under Python 3.14.4, including the failure-invariant and process-termination harnesses. The original 82 matched fixtures again produced 76 negative-control violations and zero intervention violations. These additional harnesses are not included in that denominator. The process-termination experiment exercises explicit recovery between a persisted checkpoint and approval consumption; it does not demonstrate automatic reconciliation or distributed exactly-once execution. The initial E3/E4 fixtures above remain distinct from these extensions.

[Expanded raw archive](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49243565083/artifacts/16730806059), upload-reported SHA-256 `dbef4422207a7bc6b6a0173dc40802ecd2734b3c2064e3d4a119453424992285`. [Secret audit](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49243565126) passed. Archive contents have not been independently inspected. Reproduce with the pinned composition in the workflow above and run `python experiments/agentic_crash_recovery.py` and `python experiments/agentic_failure_invariants.py`. E5 and full scenario acceptance remain outstanding.

## Evaluation plan
Use the [six-scenario evidence matrix](AGENTIC-RESEARCH-EVIDENCE.md) to record integrated happy paths, unauthorized actions, malformed inputs, timeout, retry, partial failure, redaction and human override. Pin code and dependencies; record environment and exact commands. Report failures as well as successes. Compare alternatives including in-memory state, transactional snapshots and event sourcing; evaluate distributed consistency separately.

## Limitations and future work
Synthetic fixtures do not establish production safety, real model behavior, external authentication, distributed consistency, complete audit history or end-to-end cancellation. Broader related-work review, direct vendor SDK verification, integrated experiments, independent review and publication licensing remain outstanding. No claims of novelty or superiority are made.

## Reproduction
See the [evidence matrix](AGENTIC-RESEARCH-EVIDENCE.md) for immutable revisions, commands and CI logs. Publication should retain source links and explicit maturity labels.
