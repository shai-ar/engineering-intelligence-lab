# Module library

The [13 project guides](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/README.md#project-guides) use P codes. Modules use M codes. In the Engineering Portfolio checkout, run `python -m lessons P006` for one search example, `python -m lessons.workshop M11` for the retrieval module or `python -m lessons.workshop 007` for a single exercise.

Choose a module to see its design question and worked example. From the [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio) root, run `python -m lessons.workshop modules` to list modules or `python -m lessons.workshop M04` to run Database engineering.

- [M01 · Computational foundations](01-computational-foundations/README.md)
- [M02 · Systems programming](02-systems-programming/README.md)
- [M03 · Software design](03-software-design/README.md)
- [M04 · Database engineering](04-database-engineering/README.md)
- [M05 · API and integration](05-api-integration/README.md)
- [M06 · Distributed systems](06-distributed-systems/README.md)
- [M07 · Data engineering](07-data-engineering/README.md)
- [M08 · Platform and reliability](08-platform-reliability/README.md)
- [M09 · Security engineering](09-security-engineering/README.md)
- [M10 · System architecture](10-system-architecture/README.md)
- [M11 · Retrieval and agents](11-ai-agentic-engineering/README.md)
- [M12 · Applied research](12-engineering-research/README.md)

[Applied case studies](case-studies/README.md) · [Industry patterns](INDUSTRY-CATALOG.md) · [Roadmap](ROADMAP.md)

[Engineering workshop](docs/portfolio-evidence.md) · 150 required exercises and 113 electives with runnable examples.

[Software essentials for AI systems](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/README.md#software-essentials-for-ai-systems) adds twelve electives on model contracts, inference reliability and release decisions. Run `python -m lessons.workshop ai-essentials` from the portfolio root for IDs 252–263.

[Fundamentals electives](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/README.md#fundamentals) cover IDs 182–251 in 14 groups of five. Run `python -m lessons.workshop fundamentals` from the Engineering Portfolio root. These 70 exercises extend the catalog without changing the 150 required assignments.

## Independent lesson: concurrent transactions

[Lesson 001 — Concurrent transactions and idempotency](https://github.com/shai-ar/engineering-portfolio/blob/49bb31dc62ea2a9fb887d8b6fedcb01f667370b6/lessons/001-concurrent-transactions/README.md) adds four bounded race and rollback regression cases for roadmap issue #1. Implementation committed; [regression CI passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102864) and [secret audit passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102631). The four new cases cover conservation, duplicate debit prevention, conflict handling and rollback. Other workflows were pending at this update. The issue remains open for maintainer review.
