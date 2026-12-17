# M12 · Applied research

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**14 required exercises** · Workshop IDs 029–032, 122–126, 132–136

Run the full module with `python -m lessons.workshop M12` from the Engineering Portfolio root.

## When should a classifier send an item for review?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 132
```

A missed positive costs five times as much as an unnecessary review. Lowering the threshold from 0.7 to 0.5 reduces the fixture cost from five to one.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/132-evaluation.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P007 · Retrieval evaluation](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/007-retrieval-evaluation/README.md). Vary a display cutoff and compare the sensitivity of three metrics. Run `python -m lessons P007` from the portfolio root.

## Related implementations and reading

- [Theoretical capacity study](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/capacity-study.md)
- [Research methodology](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/engineering-approach.md)
- [Release gates](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/release-runbook.md)
- [Measured smoke benchmark](https://github.com/shai-ar/engineering-portfolio/actions/runs/48288149597)

## Further study

Repeat the evaluation on held-out cohorts and measure sensitivity to the cost assumptions.
