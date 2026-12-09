# Engineering program roadmap

Planning baseline: 2026-12-09. The five native public projects listed here were created by the account owner. The linked backlog issues exist in their repositories, but the account owner has confirmed addition to the native project boards; independent inspection is unavailable. No historical completion dates are inferred.

- [Enterprise Software & Architecture — Project #3](https://github.com/users/shai-ar/projects/3)
- [Data Engineering & Enterprise Integration — Project #4](https://github.com/users/shai-ar/projects/4)
- [Cloud, Performance & Reliability — Project #5](https://github.com/users/shai-ar/projects/5)
- [Application Security & DevSecOps — Project #6](https://github.com/users/shai-ar/projects/6)
- [AI & Agentic Engineering — Project #7](https://github.com/users/shai-ar/projects/7)

| Board | Initial backlog | Acceptance evidence |
|---|---|---|
| Enterprise Software & Architecture | Concurrent ledger transfers; architecture decision records | Race and invariant tests; documented alternatives |
| Data Engineering & Enterprise Integration | Versioned event schema; idempotent replay | Contract and duplicate-delivery tests |
| Cloud, Performance & Reliability | Load harness; bounded fault injection | Reproducible measurements and recovery assertions |
| Application Security & DevSecOps | Artifact-bound evidence; API authorization integration | Negative tests, scan evidence and explicit trust boundaries |
| AI & Agentic Engineering | Tool interception; normalization; session resume/fork; scoped handoff and spawning | Offline SDK contract tests, isolation tests, failure recovery |

Suggested board fields: Status (Backlog, Ready, In progress, Review, Verified), Priority, Evidence, Risk, Target date. Move items to Verified only with actual test evidence; human review is recorded only when performed. Link public issues and pull requests only. Keep private and employer work outside this program.

## Active engineering backlog

These issues were published on 2026-12-09 as planned work. The account owner has confirmed adding these items to the corresponding boards. Status changes require actual implementation evidence.

| Program | Work items |
|---|---|
| Enterprise Software & Architecture | [Concurrent ledger integrity](https://github.com/shai-ar/engineering-portfolio/issues/1), [Concurrent travel booking](https://github.com/shai-ar/secure-travel-architecture/issues/3) |
| Data Engineering & Enterprise Integration | [Versioned event contracts and replay](https://github.com/shai-ar/engineering-portfolio/issues/2) |
| Cloud, Performance & Reliability | [Load and fault injection](https://github.com/shai-ar/engineering-portfolio/issues/3) |
| Application Security & DevSecOps | [Release evidence](https://github.com/shai-ar/devsecops-platform/issues/3), [HTTP authorization](https://github.com/shai-ar/api-security-engineering/issues/3), [Threat-driven regression](https://github.com/shai-ar/appsec-engineering-lab/issues/3), [SARIF lifecycle](https://github.com/shai-ar/vulnerability-management/issues/3) |
| AI & Agentic Engineering | [SDK hooks](https://github.com/shai-ar/ai-engineering-research-lab/issues/6), [Session lifecycle](https://github.com/shai-ar/ai-engineering-research-lab/issues/7), [Handoffs and spawning](https://github.com/shai-ar/ai-engineering-research-lab/issues/8), [LLM security](https://github.com/shai-ar/llm-security-platform/issues/3) |

## Cross-program reference architecture

A synthetic order-to-cash system provides a common scenario: canonical events enter through a scoped API, transaction processing preserves invariants, reliability experiments measure recovery, security gates evaluate release evidence, and bounded agents investigate anomalies without autonomous mutations. This is a proposed integration direction, not an already deployed system.

Read the [profile](https://github.com/shai-ar) for the capability map and existing implementation evidence. Review issue acceptance criteria before implementation; update status only from actual evidence.
