# Engineering library

Independent subject indexes, from foundations to advanced systems. Existing implementations remain canonical in their original repositories.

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

[Applied case studies](case-studies/README.md) · [Industry patterns](INDUSTRY-CATALOG.md) · [Roadmap](ROADMAP.md)

[Engineering workshop](docs/portfolio-evidence.md) · 150 required exercises and 31 electives with runnable examples.

## Independent lesson: concurrent transactions

[Lesson 001 — Concurrent transactions and idempotency](https://github.com/shai-ar/engineering-portfolio/blob/49bb31dc62ea2a9fb887d8b6fedcb01f667370b6/lessons/001-concurrent-transactions/README.md) adds four bounded race and rollback regression cases for roadmap issue #1. Implementation committed; [regression CI passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102864) and [secret audit passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102631). The four new cases cover conservation, duplicate debit prevention, conflict handling and rollback. Other workflows were pending at this update. The issue remains open for maintainer review.
