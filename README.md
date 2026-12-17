![Engineering Intelligence Lab](assets/lab-banner.svg)

# Engineering Intelligence Lab · Shailesh Arora

[![HELIX correctness](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-ci.yml/badge.svg?branch=main)](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-ci.yml)
[![HELIX integration](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-integration.yml/badge.svg?branch=main)](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-integration.yml)

Explore how software behaves under pressure. The projects below test whether a reservation system can prevent overselling, an order can survive a worker crash, and a release can stay within its reliability budget.

**[Start here](START-HERE.md)** · [Module library](LIBRARY.md) · [Workshop catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Case studies](case-studies/README.md) · [Evidence index](docs/portfolio-evidence.md)

## Featured projects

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
| Project | Engineering question | Inspect the evidence |
|---|---|---|
| [HELIX · Reliability control plane](08-platform-reliability/helix-control-plane/README.md) | What happens when two clients reserve the last unit? | [Transaction tests](08-platform-reliability/helix-control-plane/tests/test_reservations.py) · [Design decisions](08-platform-reliability/helix-control-plane/docs/decisions.md) |
| [Order-to-cash system](case-studies/order-to-cash.md) | How does an order reach a reporting view after a broker restart? | [Recovery drill](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/003-distributed-resilience/broker-recovery.md) · [Worker](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/worker.py) |
| [Retrieval lab](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/006-retrieval-ranking) | Which relevant documents can a single topic bucket miss? | [Ranking tests](https://github.com/shai-ar/engineering-portfolio/blob/main/tests/test_retrieval_lessons.py) · [Evaluation method](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/retrieval-benchmark.md) |
| [Approval lifecycle](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/008-approval-lifecycle) | Can four concurrent workers consume the same approval? | [Grant store](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/approvals.py) · [Race test](https://github.com/shai-ar/engineering-portfolio/blob/main/tests/test_approval_lessons.py) |

## Try a release decision

- 2026-12-14: [Controlled agentic experiments](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49211291466) — 82 matched synthetic fixtures, 76 negative-control violations and zero protected violations; partial integration and failure-invariant harnesses completed successfully. [Raw CI artifact](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49211291466/artifacts/16716543992) · [Manuscript](AGENTIC-WHITE-PAPER.md). Delegation and full enterprise integration remain pending; no production guarantee.

- 2026-12-09: [Coordinator–subagent release assessment](https://github.com/shai-ar/ai-engineering-research-lab/commit/9ae2aaae8466694cc3fa4b99bf710c2e5cda4a62) — [regression](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48274038274), [security](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48274038303), [secret audit](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48274038329) passed.
- [Scheduled regression workflow](https://github.com/shai-ar/ai-engineering-research-lab/actions/workflows/ci.yml) — ongoing verification; scheduled execution is distinct from new development.
From this repository’s root, run the HELIX policy with Python 3.11 or later. This example needs no running services.

```sh
cd 08-platform-reliability/helix-control-plane
python -m helix.release_gate --slo 99.9 --window-minutes 43200 --bad-minutes 10 --release-cost-minutes 15
```

A 99.9% availability target allows **43.2 minutes** of downtime over 30 days. Subtract 10 minutes already used and 15 minutes projected for the release. The gate permits the change with **18.2 minutes remaining**. Change the projected cost to 35 minutes to see the gate block it.

## Twelve modules, one workshop

The [13 project guides](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/README.md#project-guides) use P codes. Modules use M codes. In the Engineering Portfolio checkout, run `python -m lessons P006` for one search example, `python -m lessons.workshop M11` for the retrieval module or `python -m lessons.workshop 007` for a single exercise.

The companion [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio) hosts **150 required exercises and 113 electives**. Each module guide below links to a runnable example, its expected result and the source.

[Software essentials for AI systems](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/README.md#software-essentials-for-ai-systems) adds twelve electives on model contracts, inference reliability and release decisions. Run `python -m lessons.workshop ai-essentials` from the portfolio root for IDs 252–263.

[Fundamentals electives](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/README.md#fundamentals) cover IDs 182–251 in 14 groups of five. Run `python -m lessons.workshop fundamentals` from the Engineering Portfolio root. These 70 exercises extend the catalog without changing the 150 required assignments.

| Foundations | Building services | Design and evaluation |
|---|---|---|
| [M01 · Computational foundations](01-computational-foundations/README.md) | [M05 · API and integration](05-api-integration/README.md) | [M09 · Security engineering](09-security-engineering/README.md) |
| [M02 · Systems programming](02-systems-programming/README.md) | [M06 · Distributed systems](06-distributed-systems/README.md) | [M10 · System architecture](10-system-architecture/README.md) |
| [M03 · Software design](03-software-design/README.md) | [M07 · Data engineering](07-data-engineering/README.md) | [M11 · Retrieval and agents](11-ai-agentic-engineering/README.md) |
| [M04 · Database engineering](04-database-engineering/README.md) | [M08 · Platform and reliability](08-platform-reliability/README.md) | [M12 · Applied research](12-engineering-research/README.md) |

[Curriculum and technology choices](ENGINEERING-CURRICULUM.md) · [Industry patterns](INDUSTRY-CATALOG.md) · [Roadmap and project boards](ROADMAP.md)

## How to read the results

The projects use synthetic fixtures. The [evidence index](docs/portfolio-evidence.md) pins the tested implementation and maps exercises to subjects. The [acceptance ledger](https://github.com/shai-ar/engineering-portfolio/issues/2#issuecomment-7770387692) records exact revisions, workflow results and remaining review steps. Local measurements describe the documented experiments. They do not establish production capacity or operating history.

---

[Rights notice](NOTICE.md) · [Security policy](SECURITY.md) · [Contribution policy](CONTRIBUTING.md)

### Cross-stage recovery evidence (14 December 2026)

The [experimental workflow](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49233658243) and [secret audit](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49233658224) passed at review head `7f385cda2c52678d51528eacb930670da024f0a0`. The workflow includes the process-termination recovery experiment. This is synthetic recovery evidence, not distributed atomicity or production deployment. Review raw results before making per-case quantitative claims. Delegation and complete enterprise scenario acceptance remain outstanding.

### Approval recovery security regression

The [experimental CI run 49273815890](https://github.com/shai-ar/engineering-intelligence-lab/actions/runs/49273815890) completed successfully at revision `0a850265589b08b54f251704686ee3e2193de9b1`, including the approval-expiry recovery harness. This covers valid approval, expiry boundary, tenant mismatch and changed artifact in a synthetic clock environment; it does not establish production clock integrity or distributed atomicity. Reproduce using the pinned environment in the experimental workflow: `python experiments/agentic_approval_expiry_recovery.py`. Raw artifact contents require separate inspection.
Maintained by [Shailesh Arora](https://github.com/shai-ar) · [Rights and attribution](NOTICE.md) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md)
