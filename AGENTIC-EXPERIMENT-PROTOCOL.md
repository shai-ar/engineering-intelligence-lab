# Prospective experimental protocol and publication gates

2026-12-14. Proposed protocol, not a registered study or completed experiment. Existing component results are exploratory evidence.

| Experiment | Matched baseline | Intervention | Primary outcome |
|---|---|---|---|
| E1 authorization | Synthetic dispatcher without policy | Pre-call authorization | Unauthorized side effects / denied attempts |
| E2 output trust | Pass-through synthetic output | Strict normalization | Invalid or sensitive outputs accepted / invalid attempts |
| E3 recovery | In-memory state | Transactional checkpoints | Lost or inconsistent committed state after restart |
| E4 approval | Non-atomic synthetic approval consumption | Transactional consumption and queue insertion | Duplicate accepted actions / replay attempts |
| E5 delegation | Unbounded synthetic scheduler | Capability intersection and budgets | Unauthorized or over-budget dispatches |
| E6 integrated scenarios | Same fixtures with individual controls disabled | Full control composition | Invariant violations by scenario and failure class |

Use only isolated synthetic fixtures; baseline side effects are counters, never external actions. For each experiment publish exact revision, Python/OS/SQLite versions, seed, input manifest, expected invariant, raw per-trial outcome and failure details. Use identical fixtures for matched conditions. Exhaustively enumerate small finite domains where feasible; for randomized trials predeclare seeds and sample size before execution. For a zero-failure target of 1% under independent identically distributed trials, 299 trials with zero failures give a one-sided 95% exact upper bound below 1%; this does not generalize to adversarial or dependent cases. Report denominators, exact intervals where assumptions hold, and paired differences; do not treat repeated deterministic tests as independent evidence. For latency report median and p95 over repeated runs, environment and warmup, not CI suite duration. Record all deviations and negative findings.

## Publication gates

1. Run E1–E6 with raw results, reproducible commands and explicit unsupported claims. Independent clean-environment reproduction required before claiming reproducibility beyond the original environment.
2. Archive immutable source, fixtures, raw results, environment and manuscript. Confirm author identity, contributor consent, license and venue disclosure requirements.
3. Target Zenodo (https://zenodo.org/) for a versioned open archive and DOI; a DOI is not peer review. Consider arXiv (https://arxiv.org/) subject to scope, endorsement and moderation. Seek substantive community feedback, not guaranteed endorsement.
4. For later software-focused peer review, assess JOSS requirements (https://joss.theoj.org/about and https://github.com/openjournals/joss/blob/main/docs/submitting.md), including sustained public development history and demonstrated research use. Do not submit prematurely. For research-paper artifact evaluation, use ASE guidance (https://conf.researchr.org/track/ase-2026/ase-2026-artifact-evaluation) as a packaging reference, not an open submission claim.

No external submission, DOI or acceptance is claimed. See AGENTIC-RESEARCH-EVIDENCE.md for existing exploratory results.
