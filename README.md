# Engineering Intelligence Lab

![Engineering Intelligence Lab — software architecture, AI systems, enterprise integration, data engineering, security and reliability](assets/lab-banner.svg)

**Software Engineering · AI Engineering · Data Engineering · Enterprise Integration · Application Security · Cloud Architecture**

An independent, technology-agnostic engineering laboratory spanning computational foundations, software design, systems architecture, data, integration, security and AI. Languages and tools are selected according to problem constraints, not treated as the organizing identity.

**[Engineering curriculum: foundations to advanced systems](ENGINEERING-CURRICULUM.md)** — capability roadmap with cross-language implementation directions.

**[Start here: runnable examples and technical reading paths](START-HERE.md)** · [Research roadmap](ROADMAP.md)

## Engineering program boards

Five public GitHub Projects organize research, implementation and verified engineering evidence. The account owner has confirmed the initial twelve roadmap issues were added to the boards; membership has not been independently inspected.

| Engineering program | Public board | Research and source |
|---|---|---|
| Enterprise Software & Architecture | [Project #3](https://github.com/users/shai-ar/projects/3) | [Engineering backlog](ROADMAP.md) |
| Data Engineering & Enterprise Integration | [Project #4](https://github.com/users/shai-ar/projects/4) | [Engineering backlog](ROADMAP.md) |
| Cloud, Performance & Reliability | [Project #5](https://github.com/users/shai-ar/projects/5) | [Engineering backlog](ROADMAP.md) |
| Application Security & DevSecOps | [Project #6](https://github.com/users/shai-ar/projects/6) | [Engineering backlog](ROADMAP.md) |
| AI & Agentic Engineering | [Project #7](https://github.com/users/shai-ar/projects/7) | [Engineering backlog](ROADMAP.md) |

[Trustworthy agentic systems: scenario evidence and reproduction matrix](AGENTIC-RESEARCH-EVIDENCE.md) — component results, integration gaps and research limitations.

[Research manuscript: Engineering Trustworthy Enterprise Agentic AI Systems](AGENTIC-WHITE-PAPER.md) — draft architecture, methodology and observed findings.

## Engineering library

- [01 · Computational foundations](01-computational-foundations/README.md)
- [02 · Systems programming](02-systems-programming/README.md)
- [03 · Software design](03-software-design/README.md)
- [04 · Database engineering](04-database-engineering/README.md)
- [05 · API and integration](05-api-integration/README.md)
- [06 · Distributed systems](06-distributed-systems/README.md)
- [07 · Data engineering](07-data-engineering/README.md)
- [08 · Platform and reliability](08-platform-reliability/README.md)
- [09 · Security engineering](09-security-engineering/README.md)
- [10 · System architecture](10-system-architecture/README.md)
- [11 · AI and agentic engineering](11-ai-agentic-engineering/README.md)
- [12 · Engineering research](12-engineering-research/README.md)

[Independent applied case studies](case-studies/README.md) · [Twenty industry patterns](INDUSTRY-CATALOG.md)

## Repositories and technical resources

| Area | Technical resources |
|---|---|
| Software engineering | [Algorithms, storage, financial integrity and resilience](https://github.com/shai-ar/engineering-portfolio) |
| AI engineering | [Agent orchestration, specification-driven development and research patterns](https://github.com/shai-ar/ai-engineering-research-lab) |
| Application security | [Authorization, threat modelling and remediation](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/appsec-threat-model.md) |
| Enterprise integration | [API-led integration, canonical contracts, MuleSoft and Boomi patterns](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/enterprise-integration.md) |
| Data engineering | [Retrieval and tenant-scoped search](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/retrieval.py) |
| Cloud and product engineering | [Usage billing, Azure and OCI design alternatives, resilience and delivery](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/product-engineering.md) |

## Engineering progression and delivery roadmap

The sequence below is a capability map, not a historical claim about repository creation or employer projects. Public experiments are dated by their actual commits and CI evidence.

| Track | Implemented reference work | Next engineering milestone |
|---|---|---|
| 01 · Software foundations and architecture | [Algorithms, ledger, resilience](https://github.com/shai-ar/engineering-portfolio) | Concurrent transaction and recovery tests |
| 02 · Enterprise integration and data | [Canonical contracts and API-led integration](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/enterprise-integration.md) | Schema evolution and replay-safe event pipeline |
| 03 · Cloud, performance and reliability | [Product engineering and cloud alternatives](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/product-engineering.md) | Reproducible load and fault-injection experiments |
| 04 · Application security and DevSecOps | [AppSec](https://github.com/shai-ar/appsec-engineering-lab) · [API security](https://github.com/shai-ar/api-security-engineering) · [DevSecOps](https://github.com/shai-ar/devsecops-platform) · [Vulnerability management](https://github.com/shai-ar/vulnerability-management) · [Secure travel](https://github.com/shai-ar/secure-travel-architecture) | Authenticated release evidence and security integration tests |
| 05 · AI and agentic engineering | [Agent research](https://github.com/shai-ar/ai-engineering-research-lab) · [LLM security](https://github.com/shai-ar/llm-security-platform) | Tool hooks, session persistence, resumption, forking and scoped handoffs |

### Delivery evidence

- 2026-12-14: [Controlled agentic experiments](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49211291466) — 82 matched synthetic fixtures, 76 negative-control violations and zero protected violations; partial integration and failure-invariant harnesses completed successfully. [Raw CI artifact](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49211291466/artifacts/16716543992) · [Manuscript](AGENTIC-WHITE-PAPER.md). Delegation and full enterprise integration remain pending; no production guarantee.

- 2026-12-09: [Coordinator–subagent release assessment](https://github.com/shai-ar/ai-engineering-research-lab/commit/9ae2aaae8466694cc3fa4b99bf710c2e5cda4a62) — [regression](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48274038274), [security](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48274038303), [secret audit](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48274038329) passed.
- [Scheduled regression workflow](https://github.com/shai-ar/ai-engineering-research-lab/actions/workflows/ci.yml) — ongoing verification; scheduled execution is distinct from new development.

### Delivery governance

Track work from research through specification, implementation, testing and maintainer review. Keep planned work distinct from verified experiments. Publish synthetic examples only; no employer systems, personal records or credentials. See [portfolio roadmap](ROADMAP.md) for board-ready workstreams.

## Engineering principles

- Specification-driven development, explicit contracts and acceptance tests.
- Secure by design: least privilege, threat modelling and defense in depth.
- Reliability: bounded retries, idempotency, recovery and observability.
- Performance: measure before optimizing; publish reproducible evidence.
- Research: distinguish hypotheses, implemented prototypes and verified results.

## Research directions

Distributed systems, streaming data, lakehouse architectures, agent teams, MCP, RAG, model serving, enterprise APIs, cloud infrastructure and security automation.

Projects use synthetic data and educational reference implementations. See individual repositories for execution evidence, limitations and planned work.

## AI-native product and system design

- [Claude Code engineering constitution](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/CLAUDE.md)
- [Specialist agents and reusable skills](https://github.com/shai-ar/ai-engineering-research-lab/tree/main/.claude)
- [Product and system design playbook: 40 patterns](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/product-system-design.md)

Configuration and architecture examples; live Claude Code execution not verified.

## Portfolio stewardship

Engineering Intelligence Lab is the personal engineering portfolio of Shailesh Arora (@shai-ar), organized around independent technical research, architecture exploration and reproducible reference implementations. Research direction and publication are under the portfolio owner's stewardship. Development uses modern engineering tools, including AI-assisted workflows. Implementation evidence, design assumptions and limitations are documented in the corresponding repositories.

[Rights notice](NOTICE.md) · [Security policy](SECURITY.md) · [Contribution policy](CONTRIBUTING.md)

### Cross-stage recovery evidence (14 December 2026)

The [experimental workflow](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49233658243) and [secret audit](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49233658224) passed at review head `7f385cda2c52678d51528eacb930670da024f0a0`. The workflow includes the process-termination recovery experiment. This is synthetic recovery evidence, not distributed atomicity or production deployment. Review raw results before making per-case quantitative claims. Delegation and complete enterprise scenario acceptance remain outstanding.

### Approval recovery security regression

The [experimental CI run 49273815890](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49273815890) completed successfully at revision `0a850265589b08b54f251704686ee3e2193de9b1`, including the approval-expiry recovery harness. This covers valid approval, expiry boundary, tenant mismatch and changed artifact in a synthetic clock environment; it does not establish production clock integrity or distributed atomicity. Reproduce using the pinned environment in the experimental workflow: `python experiments/agentic_approval_expiry_recovery.py`. Raw artifact contents require separate inspection.
