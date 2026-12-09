# Engineering program roadmap

Planning baseline: 2026-12-09. These are proposed workstreams for public GitHub Projects, not existing native boards. No historical completion dates are inferred.

| Board | Initial backlog | Acceptance evidence |
|---|---|---|
| Enterprise Software & Architecture | Concurrent ledger transfers; architecture decision records | Race and invariant tests; documented alternatives |
| Data Engineering & Enterprise Integration | Versioned event schema; idempotent replay | Contract and duplicate-delivery tests |
| Cloud, Performance & Reliability | Load harness; bounded fault injection | Reproducible measurements and recovery assertions |
| Application Security & DevSecOps | Artifact-bound evidence; API authorization integration | Negative tests, scan evidence and explicit trust boundaries |
| AI & Agentic Engineering | Tool interception; normalization; session resume/fork; scoped handoff and spawning | Offline SDK contract tests, isolation tests, failure recovery |

Suggested board fields: Status (Backlog, Ready, In progress, Review, Verified), Priority, Evidence, Risk, Target date. Move items to Verified only with actual test evidence; human review is recorded only when performed. Link public issues and pull requests only. Keep private and employer work outside this program.
