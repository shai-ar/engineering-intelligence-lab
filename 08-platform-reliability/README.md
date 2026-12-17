# M08 · Platform and reliability

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**12 required exercises** · Workshop IDs 033–034, 092–096, 112–116

Run the full module with `python -m lessons.workshop M08` from the Engineering Portfolio root.

## What limits a burst of requests after an idle period?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 094
```

A token bucket admits two requests at tick 7. A third has to wait because idle time cannot refill the bucket beyond capacity.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/092-flow.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P003 · Distributed resilience](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/003-distributed-resilience/README.md). Measure the recovery delay introduced by a cooldown. Run `python -m lessons P003` from the portfolio root.

## Related implementations and reading

- [Retries, bulkhead and error budget](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/industry-patterns.md)
- [TLS deployment and backup](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/local-deployment.md)
- [Concurrent workload](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/smoke.py)
- [Recovery and role templates](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/operational-controls.md)
- [HELIX reservation service and release policy](helix-control-plane/README.md)

## Further study

Test sustained load, multi-region failover and release gates using real-user service indicators.
