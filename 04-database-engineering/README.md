# M04 · Database engineering

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**12 required exercises** · Workshop IDs 025–028, 072–079

Run the full module with `python -m lessons.workshop M04` from the Engineering Portfolio root.

## Can a failed add-on leave the main reservation intact?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 026
```

A savepoint isolates the optional bundle. The failed bundle rolls back, and the outer transaction commits only the original reservation.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/010-sqlite-isolation/README.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P010 · SQLite isolation](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/010-sqlite-isolation/README.md). Compare a stale write with exhausted stock. Run `python -m lessons P010` from the portfolio root.

## Related implementations and reading

- [Idempotent allocation and concurrency](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/resource-allocation.md)
- [Atomic ledger](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/ledger.py)
- [Outbox, optimistic concurrency and idempotency](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/transaction_patterns.py)
- [PostgreSQL schema](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/schema.sql)

## Further study

Compare query plans, isolation guarantees and index maintenance across storage engines.
