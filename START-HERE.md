# Start here

[Lab home](README.md) · [Subject library](LIBRARY.md) · [Evidence index](docs/portfolio-evidence.md)

Choose a path by the question you want to answer. **HELIX lives in this repository.** The **workshop and order system** live in the companion repository. Both local paths use Python 3.11+ with SQLite.

## 1. Check a reservation system

From the root of `engineering-intelligence-lab`, run the HELIX tests and try a release that exceeds its error budget.

```sh
cd 08-platform-reliability/helix-control-plane
python -m unittest discover -s tests -v
python -m helix.release_gate --slo 99.9 --window-minutes 43200 --bad-minutes 10 --release-cost-minutes 35
```

The last command deliberately returns **exit code 2**. The projected downtime exceeds the 43.2-minute budget by 1.8 minutes. Reduce the projected cost to 15 to permit the release. Inspect the [policy](08-platform-reliability/helix-control-plane/helix/release_gate.py) or follow the [service setup](08-platform-reliability/helix-control-plane/README.md).

## 2. Run an independent exercise

From a directory where you keep projects, clone the [workshop repository](https://github.com/shai-ar/engineering-portfolio). If it is already present, start in its root and skip the first two commands.

```sh
git clone https://github.com/shai-ar/engineering-portfolio.git
cd engineering-portfolio
python -m lessons.workshop list
python -m lessons.workshop 043
```

Exercise 043 detects a circular build dependency. The test passes when the scheduler identifies the cycle. Try one of these next.

| ID | Question | Guide |
|---|---|---|
| `007` | Why can a topic filter lose half the relevant documents? | [Retrieval](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/retrieval) |
| `020` | Which concurrent request consumes a grant? | [Approval lifecycle](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/approvals) |
| `026` | Can a required reservation survive a failed add-on? | [SQLite savepoints](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/persistence) |
| `176` | Can a service keep a majority after losing a zone? | [Architecture boundaries](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/workshop/172-boundaries.md) |

## 3. Trace an order through recovery

Stay in `engineering-portfolio` and run the local transaction and replay examples.

```sh
python -m lab.enterprise
python -m unittest discover -s tests -p 'test_replay*.py' -v
```

The demo should report one order, two postings, zero pending events and a net balance of zero. The tests interrupt a process before and after commit. Compare those results with the [container-based order system](case-studies/order-to-cash.md), which adds PostgreSQL and RabbitMQ.

## Further reading

- [Design decisions and alternatives](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/engineering-approach.md)
- [Coordinator and release assessment](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/coordinator-subagent.md) · [Local tool interoperability](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/mcp-local.md)
- [Security release policy](https://github.com/shai-ar/devsecops-platform) · [Research roadmap](ROADMAP.md)

Use the linked project’s setup guide before running integrations. Keep experiments isolated and use synthetic data.
