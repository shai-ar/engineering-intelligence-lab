# M10 · System architecture

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**10 required exercises** · Workshop IDs 172–181

Run the full module with `python -m lessons.workshop M10` from the Engineering Portfolio root.

## Will losing one zone leave enough replicas for a majority?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 176
```

Three replicas spread across three zones survive any single-zone loss. Placing two in one zone creates a failure that breaks quorum.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/172-boundaries.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P012 · Reliability models](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/012-reliability-models/README.md). Compare majority and unanimous responses under the same latency distribution. Run `python -m lessons P012` from the portfolio root.

## Related implementations and reading

- [Enterprise resource allocation architecture](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/resource-allocation.md)
- [Architecture and tradeoffs](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/architecture.md)
- [Product and cloud design](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/product-engineering.md)
- [System design playbook](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/product-system-design.md)
- [Coordinator ADR](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/coordinator-architecture.md)

## Further study

Model correlated failures, regional capacity limits and recovery costs.
