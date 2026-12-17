# Engineering portfolio evidence index

The [current workshop catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) contains 150 required exercises and 113 electives.
The [assignment file][manifest] gives each required exercise one primary module.
The first 150 IDs remain available. New exercises 151–181 address gaps in software
design, integration, distributed systems, security and architecture. Independent
review of learning objectives and evidence remains open.

| Module | Required exercises | Workshop IDs |
|---|---:|---|
| M01 · Computational foundations | 12 | 021-024, 037-044 |
| M02 · Systems programming | 10 | 057-061, 097-101 |
| M03 · Software design | 12 | 142-146, 151-157 |
| M04 · Database engineering | 12 | 025-028, 072-079 |
| M05 · API and integration | 14 | 062-066, 082-086, 158-161 |
| M06 · Distributed systems | 14 | 035-036, 087-091, 162-168 |
| M07 · Data engineering | 12 | 052-056, 067-068, 117-121 |
| M08 · Platform and reliability | 12 | 033-034, 092-096, 112-116 |
| M09 · Security engineering | 12 | 017-020, 102-106, 169-171 |
| M10 · System architecture | 10 | 172-181 |
| M11 · Retrieval and agents | 16 | 001-016 |
| M12 · Applied research | 14 | 029-032, 122-126, 132-136 |
| Total | 150 | 150 unique assignments |

Electives 045–051, 069–071, 080–081, 107–111, 127–131, 137–141 and 147–150
remain available through the full catalog. They do not count toward another quota.

[Software essentials for AI systems](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/README.md#software-essentials-for-ai-systems) adds twelve electives on model contracts, inference reliability and release decisions. Run `python -m lessons.workshop ai-essentials` from the portfolio root for IDs 252–263.

[Fundamentals electives](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/013-engineering-workshop/README.md#fundamentals) cover IDs 182–251 in 14 groups of five. Run `python -m lessons.workshop fundamentals` from the Engineering Portfolio root. These 70 exercises extend the catalog without changing the 150 required assignments.

## Review boundaries

For each ID compare the executable fixture with its expected result and adverse
case. Inspect the design tradeoff and stated limitation before accepting coverage.
The inventory test validates quotas, unique identifiers and source mappings.
It cannot establish that two learning objectives differ sufficiently.

See [distributed architecture][architecture] for the boundaries between the
order flow and isolated recovery experiments. The independent
[HELIX control plane](../08-platform-reliability/helix-control-plane/README.md)
is outside the workshop count.

## Reproduction and review

[PR #56][review] integrated the [portfolio revision][catalog] into main.
To reproduce the published workshop from a fresh checkout, use Python 3.11+
and SQLite. Run these commands from the engineering-portfolio root.

```sh
python -m lessons.workshop list
python -m lessons.workshop 001
python -m lessons.workshop core
python -m lessons.workshop all
python -m unittest discover -s tests -p 'test_retrieval*.py' -v
bash scripts/acceptance.sh
```

[Retrieval contracts][contracts] cover all 16 retrieval exercises. The
[acceptance procedure][procedure] separates local checks from distributed CI.
Use the [acceptance ledger][ledger] for review state and exact workflow runs.
This index is pinned to the merge commit. Changes made later on main need
their own validation before updating the evidence links.

[catalog]: https://github.com/shai-ar/engineering-portfolio/blob/da66914ff085c219dba0e3d614ac50ff0bfa1473/lessons/workshop/README.md
[contracts]: https://github.com/shai-ar/engineering-portfolio/blob/da66914ff085c219dba0e3d614ac50ff0bfa1473/lessons/retrieval/README.md
[architecture]: https://github.com/shai-ar/engineering-portfolio/blob/da66914ff085c219dba0e3d614ac50ff0bfa1473/lessons/003-distributed-resilience/architecture.md
[procedure]: https://github.com/shai-ar/engineering-portfolio/blob/da66914ff085c219dba0e3d614ac50ff0bfa1473/docs/integrated-acceptance.md
[review]: https://github.com/shai-ar/engineering-portfolio/pull/56
[ledger]: https://github.com/shai-ar/engineering-portfolio/issues/2#issuecomment-7770387692
[manifest]: https://github.com/shai-ar/engineering-portfolio/blob/da66914ff085c219dba0e3d614ac50ff0bfa1473/lessons/workshop/core.tsv
