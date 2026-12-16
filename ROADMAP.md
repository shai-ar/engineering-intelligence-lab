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
| Enterprise Software & Architecture | [Concurrent ledger integrity](https://github.com/shai-ar/engineering-portfolio/issues/1), [Resource allocation architecture](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/resource-allocation.md), [Unified reservation lifecycle](https://github.com/shai-ar/enterprise-resource-allocation-architecture/issues/8) |
| Data Engineering & Enterprise Integration | [Versioned event contracts and replay](https://github.com/shai-ar/engineering-portfolio/issues/2) |
| Cloud, Performance & Reliability | [Load and fault injection](https://github.com/shai-ar/engineering-portfolio/issues/3) |
| Application Security & DevSecOps | [Release evidence](https://github.com/shai-ar/devsecops-platform/issues/3), [HTTP authorization](https://github.com/shai-ar/api-security-engineering/issues/3), [Threat-driven regression](https://github.com/shai-ar/appsec-engineering-lab/issues/3), [SARIF lifecycle](https://github.com/shai-ar/vulnerability-management/issues/3) |
| AI & Agentic Engineering | [SDK hooks](https://github.com/shai-ar/ai-engineering-research-lab/issues/6), [Session lifecycle](https://github.com/shai-ar/ai-engineering-research-lab/issues/7), [Handoffs and spawning](https://github.com/shai-ar/ai-engineering-research-lab/issues/8), [LLM security](https://github.com/shai-ar/llm-security-platform/issues/3) |

## Cross-program reference architecture

The synthetic order-to-cash system now has a [runnable distributed reference implementation](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/distributed-enterprise.md) with scoped HTTP endpoints, PostgreSQL transactional outbox, RabbitMQ message delivery, idempotent worker projections, local model-assisted read-only investigations, a TLS self-hosted overlay and automated backup/restore verification. [Latest five workflows passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48289957390), including separate [hardened deployment CI](https://github.com/shai-ar/engineering-portfolio/actions/runs/48289957529). The running service has not been deployed to a personal or production host. OIDC, separation of runtime database identities, broker ACLs, observability and sustained load remain open.

Read the [profile](https://github.com/shai-ar) for the capability map and existing implementation evidence. Review issue acceptance criteria before implementation; update status only from actual evidence.

[Portfolio integration evidence](docs/portfolio-evidence.md) · The workshop is integrated. Individual issue acceptance and independent review remain separate gates.

## Verified cross-program implementation milestones

- **Integrated application:** [single-process transactional workflow](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/enterprise-reference.md), then [PostgreSQL/RabbitMQ distributed deployment](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/distributed-enterprise.md).
- **AI:** [live local Ollama integration check](https://github.com/shai-ar/engineering-portfolio/actions/runs/48289957390), advisory only with no autonomous mutation.
- **Security and operations:** [self-hosted TLS and restore checks](https://github.com/shai-ar/engineering-portfolio/actions/runs/48289957529) and [role/recovery templates](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/operational-controls.md). Role templates are not wired into runtime identities.
- **Industry patterns:** [twenty implementation additions](INDUSTRY-CATALOG.md), distributed across five technical repositories with separate tested examples.

These milestones provide evidence for specific reference capabilities; they do not automatically satisfy the broader acceptance criteria of the twelve original roadmap issues. Keep those issues open until individually verified.

## Independent lesson: concurrent transactions

[Lesson 001 — Concurrent transactions and idempotency](https://github.com/shai-ar/engineering-portfolio/blob/49bb31dc62ea2a9fb887d8b6fedcb01f667370b6/lessons/001-concurrent-transactions/README.md) adds four bounded race and rollback regression cases for roadmap issue #1. Implementation committed; [regression CI passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102864) and [secret audit passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102631). The four new cases cover conservation, duplicate debit prevention, conflict handling and rollback. Other workflows were pending at this update. The issue remains open for maintainer review.
