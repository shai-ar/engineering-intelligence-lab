# M01 · Computational foundations

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**12 required exercises** · Workshop IDs 021–024, 037–044

Run the full module with `python -m lessons.workshop M01` from the Engineering Portfolio root.

[Fundamentals electives](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/README.md#fundamentals) cover IDs 182–251 in 14 groups of five. Run `python -m lessons.workshop fundamentals` from the Engineering Portfolio root. These 70 exercises extend the catalog without changing the 150 required assignments.

## Can a build schedule contain a cycle?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 043
```

The dependency planner finds a cycle between a and b. Removing one edge lets b run first. Compare both outcomes before changing the graph.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/042-graphs.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P009 · Algorithm design](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/009-algorithm-design/README.md). Trace the order in which the priority queue settles a cheaper route. Run `python -m lessons P009` from the portfolio root.

## Related implementations and reading

- [Dijkstra, Fenwick tree and LRU](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/algorithms.py)
- [Regression examples](https://github.com/shai-ar/engineering-portfolio/blob/main/tests/test_lab.py)

## Further study

Compare sorting and graph algorithms across languages using shared test vectors.
