# M03 · Software design

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**12 required exercises** · Workshop IDs 142–146, 151–157

Run the full module with `python -m lessons.workshop M03` from the Engineering Portfolio root.

## How can checkout pricing change without rewriting checkout?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 153
```

The caller supplies a fee function. A 10% fee raises 100 to 110, while a negative fee fails validation.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/151-design.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P011 · Usage pricing](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/011-usage-pricing/README.md). Check how changing a pricing rule affects corrections. Run `python -m lessons P011` from the portfolio root.

## Spec-driven software delivery

[P004 · Shared research budget](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/004-spec-driven-delivery/README.md) follows a requirement through concurrent acceptance tests, a failing policy change and a rollback rehearsal. Run `python -m scripts.deliver_budget` in the Engineering Portfolio checkout.

[Eight-module SDD field guide](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/004-spec-driven-delivery/field-guide.md) · [GitHub Spec Kit, OpenSpec, MySpec and Kiro compared](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/004-spec-driven-delivery/tooling.md)

## Related implementations and reading

- [Decision matrix](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/engineering-approach.md)
- [20 engineering patterns](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/patterns.md)
- [40-pattern design playbook](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/product-system-design.md)

## Further study

Compare interchangeable pricing contracts in Java, C#, Kotlin and TypeScript.
