# M05 · API and integration

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**14 required exercises** · Workshop IDs 062–066, 082–086, 158–161

Run the full module with `python -m lessons.workshop M05` from the Engineering Portfolio root.

## Can two event versions describe the same payment?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 083
```

The adapter maps a decimal string and an integer amount to one canonical event. An unsupported version fails before processing.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/082-orders.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P002 · Versioned events](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/002-event-contract/README.md). Normalize payments across two event versions before checking replay. Run `python -m lessons P002` from the portfolio root.

## Related implementations and reading

- [Canonical mapping](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/integration.py)
- [MuleSoft/Boomi architecture](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/enterprise-integration.md)
- [FastAPI endpoints](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/app.py)
- [API authorization and rate limits](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-cases.md#api-authorization-and-quotas)

## Further study

Describe these contracts with OpenAPI and AsyncAPI, then compare HTTP and gRPC adapters.
