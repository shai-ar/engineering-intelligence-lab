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

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/008-approval-lifecycle/README.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P008 · Approval lifecycle](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/008-approval-lifecycle/README.md). Change one tenant binding and check whether the original grant survives. Run `python -m lessons P008` from the portfolio root.

## Security case studies

[Run the three cases](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-cases.md) from the Engineering Portfolio root. They share the portfolio controls and complement the twelve required exercises.

| Case | Decision | Also covered in |
|---|---|---|
| [Document security](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/document-security.md) | Does the record belong to this caller, and where can its title be rendered? | [M09 verification matrix](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-verification.md) |
| [API policy](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-cases.md#api-authorization-and-quotas) | Is this operation permitted, and can the local quota admit it? | [M05 · API and integration](../05-api-integration/README.md) |
| [Vulnerability management](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-cases.md#finding-triage-and-remediation) | Which duplicates collapse, and what permits closure? | [M07 · Data engineering](../07-data-engineering/README.md) |

## Related implementations and reading

- [Allocation controls and finding verification](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/resource-allocation.md#reproduce-the-checks)
- [Release policy](https://github.com/shai-ar/devsecops-platform)
- [LLM security](https://github.com/shai-ar/llm-security-platform)
- [Threat model](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/appsec-threat-model.md)
- [Verification matrix](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-verification.md)

## Further study

Evaluate federated identity, authenticated evidence and scanner integration.
