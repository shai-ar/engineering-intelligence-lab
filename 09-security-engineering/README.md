# M09 · Security engineering

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**12 required exercises** · Workshop IDs 017–020, 102–106, 169–171

Run the full module with `python -m lessons.workshop M09` from the Engineering Portfolio root.

## Can two workers consume the same approval?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 020
```

Four SQLite connections race for one grant. Only one succeeds, and a subsequent attempt fails. External effects need separate idempotency controls.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/approvals/README.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/workshop) · [Check the assignments](../docs/portfolio-evidence.md)

## Related implementations and reading

- [AppSec](https://github.com/shai-ar/appsec-engineering-lab)
- [API security](https://github.com/shai-ar/api-security-engineering)
- [Release policy](https://github.com/shai-ar/devsecops-platform)
- [LLM security](https://github.com/shai-ar/llm-security-platform)
- [Finding lifecycle](https://github.com/shai-ar/vulnerability-management)
- [Threat model](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/appsec-threat-model.md)
- [Verification matrix](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-verification.md)

## Further study

Evaluate federated identity, authenticated evidence and scanner integration.
