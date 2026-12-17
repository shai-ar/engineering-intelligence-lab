# M06 · Distributed systems

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**14 required exercises** · Workshop IDs 035–036, 087–091, 162–168

Run the full module with `python -m lessons.workshop M06` from the Engineering Portfolio root.

## How can a resource reject a stale writer?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 162
```

A write at epoch 3 succeeds. The resource rejects an older epoch and keeps the accepted value. A real system also needs a durable epoch allocator.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/162-replication.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P012 · Reliability models](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/012-reliability-models/README.md). Determine how many slow replicas a majority can tolerate. Run `python -m lessons P012` from the portfolio root.

## Related implementations and reading

- [RabbitMQ relay and consumer](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/worker.py)
- [Saga, outbox and replay primitives](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/transaction-patterns.md)
- [Containerized distributed reference](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/distributed-enterprise.md)

## Further study

Compare relay and consumer behavior across RabbitMQ, Kafka and NATS.
