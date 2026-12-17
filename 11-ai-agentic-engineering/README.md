# M11 · Retrieval and agents

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**16 required exercises** · Workshop IDs 001–016

Run the full module with `python -m lessons.workshop M11` from the Engineering Portfolio root.

[Software essentials for AI systems](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/README.md#software-essentials-for-ai-systems) adds twelve electives on model contracts, inference reliability and release decisions. Run `python -m lessons.workshop ai-essentials` from the portfolio root for IDs 252–263.

## Which documents disappear when a search probes only one topic?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 007
```

The exhaustive scan returns two documents. Single-bucket selection returns one, giving 50% recall on this fixture. Compare the candidate sets before changing the query.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/006-retrieval-ranking/README.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/013-engineering-workshop) · [Check the assignments](../docs/portfolio-evidence.md)

**Project example** · [P006 · Retrieval ranking](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/006-retrieval-ranking/README.md). Identify the missing document before comparing ranking metrics. Run `python -m lessons P006` from the portfolio root.

## Related implementations and reading

- [AI lab](https://github.com/shai-ar/ai-engineering-research-lab)
- [Research guidelines](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/CLAUDE.md)
- [Agents and skills](https://github.com/shai-ar/ai-engineering-research-lab/tree/main/.claude)
- [MCP runtime](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/mcp-local.md)
- [Agent controls](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/industry-controls.md)
- [Session checkpointing](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/checkpoints.md)
- [Coordinator](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/coordinator-subagent.md)
- [Offline orchestration hub](https://github.com/shai-ar/engineering-portfolio/blob/main/ai_lab/README.md)

## Further study

Compare learned representations, durable session recovery and scoped agent delegation.
