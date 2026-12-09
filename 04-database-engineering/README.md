# Database engineering

[Curriculum](../ENGINEERING-CURRICULUM.md) · [Library index](../LIBRARY.md)

## Existing reference material

- [Atomic ledger](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/ledger.py)
- [Outbox, optimistic concurrency and idempotency](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/transaction_patterns.py)
- [PostgreSQL schema](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/schema.sql)

## Further study (planned)

Indexing, query plans, isolation and storage engine comparisons.

Source and tests remain in their original repositories. Consult each linked reference for scope, reproduction and evidence.

## Independent lesson: concurrent transactions

[Lesson 001 — Concurrent transactions and idempotency](https://github.com/shai-ar/engineering-portfolio/blob/49bb31dc62ea2a9fb887d8b6fedcb01f667370b6/lessons/001-concurrent-transactions/README.md) adds four bounded race and rollback regression cases for roadmap issue #1. Implementation committed; [regression CI passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102864) and [secret audit passed](https://github.com/shai-ar/engineering-portfolio/actions/runs/48368102631). The four new cases cover conservation, duplicate debit prevention, conflict handling and rollback. Other workflows were pending at this update. The issue remains open for maintainer review.
