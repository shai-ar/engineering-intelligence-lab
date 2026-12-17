# M07 · Data engineering

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**12 required exercises** · Workshop IDs 052–056, 067–068, 117–121

Run the full module with `python -m lessons.workshop M07` from the Engineering Portfolio root.

## Which out-of-order events should a pipeline accept?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 119
```

The latest timestamp sets a moving cutoff. With three ticks of tolerance, timestamps 4 and 8 arrive too late. An event on the boundary still qualifies.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/117-pipelines.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P005 · Retrieval primitives](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/005-retrieval-primitives/README.md). Preserve a phrase that crosses a document boundary. Run `python -m lessons P005` from the portfolio root.

## Related implementations and reading

- [Tenant-scoped BM25](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/retrieval.py)
- [Canonical records](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/integration.py)
- [SARIF normalization](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-cases.md#finding-triage-and-remediation)

## Further study

Compare change capture, stream processing and lineage across larger pipelines.
