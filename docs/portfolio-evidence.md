# Engineering portfolio evidence index

The [workshop catalog][catalog] on the portfolio review branch groups 150
runnable exercises. The table assigns each ID once by its primary subject.
A candidate is an inventory entry. Acceptance also requires a synthetic
fixture, positive and negative checks, architecture, tradeoffs, limitations,
reproduction instructions and independent verification. Excess examples in
one subject cannot fill another subject's quota.

| Subject | Target | Candidates | Workshop IDs | Minimum gap |
|---|---:|---:|---|---:|
| Computational foundations | 12 | 19 | 021–024, 037–051 | 0 |
| Systems programming | 10 | 10 | 057–061, 097–101 | 0 |
| Software design | 12 | 5 | 142–146 | 7 |
| Databases | 12 | 14 | 025–028, 072–081 | 0 |
| API and integration | 14 | 10 | 062–066, 082–086 | 4 |
| Distributed systems | 14 | 7 | 035–036, 087–091 | 7 |
| Data engineering | 12 | 15 | 052–056, 067–071, 117–121 | 0 |
| Platform and reliability | 12 | 16 | 033–034, 092–096, 112–116, 147–150 | 0 |
| Security | 12 | 9 | 017–020, 102–106 | 3 |
| Architecture | 10 | 0 | — | 10 |
| AI, retrieval and agents | 16 | 31 | 001–016, 107–111, 127–131, 137–141 | 0 |
| Applied research | 14 | 14 | 029–032, 122–126, 132–136 | 0 |
| Total | 150 | 150 | 001–150 | 31 |

The minimum gap assumes every candidate in an undersupplied subject qualifies.
Review existing [architecture experiments][architecture] and the
[HELIX control plane](../08-platform-reliability/helix-control-plane/README.md)
before adding new work. A system or design document alone earns no lesson
credit. Check for duplicate objectives even where IDs differ.

## Reproduction and review

Use the [portfolio revision][catalog] from [review #54][review]. From its
root, run the following with Python 3.11+ and SQLite.

```sh
python -m lessons.workshop list
python -m lessons.workshop 001
python -m unittest discover -s tests -p 'test_retrieval*.py' -v
bash scripts/acceptance.sh
```

[Retrieval contracts][contracts] document the first five candidates. The
[acceptance procedure][procedure] separates local checks from distributed CI.
Use the [acceptance ledger][ledger] for review state and exact workflow runs.
The inventory is a snapshot of review code. Publication on the default branch
requires maintainer integration and a fresh verification of that revision.

[catalog]: https://github.com/shai-ar/engineering-portfolio/blob/7d247cc79904df77e71aa61551e203131624a63f/lessons/workshop/README.md
[contracts]: https://github.com/shai-ar/engineering-portfolio/blob/7d247cc79904df77e71aa61551e203131624a63f/lessons/retrieval/README.md
[architecture]: https://github.com/shai-ar/engineering-portfolio/blob/7d247cc79904df77e71aa61551e203131624a63f/lessons/003-distributed-resilience/architecture.md
[procedure]: https://github.com/shai-ar/engineering-portfolio/blob/7d247cc79904df77e71aa61551e203131624a63f/docs/integrated-acceptance.md
[review]: https://github.com/shai-ar/engineering-portfolio/pull/54
[ledger]: https://github.com/shai-ar/engineering-portfolio/issues/2#issuecomment-7770387692
