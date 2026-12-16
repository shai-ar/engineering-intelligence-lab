![Engineering Intelligence Lab](assets/lab-banner.svg)

# Engineering Intelligence Lab · Shailesh Arora

[![HELIX correctness](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-ci.yml/badge.svg?branch=main)](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-ci.yml)
[![HELIX integration](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-integration.yml/badge.svg?branch=main)](https://github.com/shai-ar/engineering-intelligence-lab/actions/workflows/helix-integration.yml)

Explore how software behaves under pressure. The projects below test whether a reservation system can prevent overselling, an order can survive a worker crash, and a release can stay within its reliability budget.

**[Start here](START-HERE.md)** · [Module library](LIBRARY.md) · [Workshop catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/workshop) · [Case studies](case-studies/README.md) · [Evidence index](docs/portfolio-evidence.md)

## Featured projects

| Project | Engineering question | Inspect the evidence |
|---|---|---|
| [HELIX · Reliability control plane](08-platform-reliability/helix-control-plane/README.md) | What happens when two clients reserve the last unit? | [Transaction tests](08-platform-reliability/helix-control-plane/tests/test_reservations.py) · [Design decisions](08-platform-reliability/helix-control-plane/docs/decisions.md) |
| [Order-to-cash system](case-studies/order-to-cash.md) | How does an order reach a reporting view after a broker restart? | [Recovery drill](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/003-distributed-resilience/broker-recovery.md) · [Worker](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/worker.py) |
| [Retrieval lab](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/retrieval) | Which relevant documents can a single topic bucket miss? | [Ranking tests](https://github.com/shai-ar/engineering-portfolio/blob/main/tests/test_retrieval_lessons.py) · [Evaluation method](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/retrieval-benchmark.md) |
| [Approval lifecycle](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/approvals) | Can four concurrent workers consume the same approval? | [Grant store](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/approvals.py) · [Race test](https://github.com/shai-ar/engineering-portfolio/blob/main/tests/test_approval_lessons.py) |

## Try a release decision

From this repository’s root, run the HELIX policy with Python 3.11 or later. This example needs no running services.

```sh
cd 08-platform-reliability/helix-control-plane
python -m helix.release_gate --slo 99.9 --window-minutes 43200 --bad-minutes 10 --release-cost-minutes 15
```

A 99.9% availability target allows **43.2 minutes** of downtime over 30 days. Subtract 10 minutes already used and 15 minutes projected for the release. The gate permits the change with **18.2 minutes remaining**. Change the projected cost to 35 minutes to see the gate block it.

## Twelve modules, one workshop

The companion [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio) hosts **150 required exercises and 101 electives**. Each module guide below links to a runnable example, its expected result and the source.

[Fundamentals electives](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/workshop/README.md#fundamentals) cover IDs 182–251 in 14 groups of five. Run `python -m lessons.workshop fundamentals` from the Engineering Portfolio root. These 70 exercises extend the catalog without changing the 150 required assignments.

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

Maintained by [Shailesh Arora](https://github.com/shai-ar) · [Rights and attribution](NOTICE.md) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md)
