# AI and agentic engineering

[Curriculum](../ENGINEERING-CURRICULUM.md) · [Library index](../LIBRARY.md)

## Existing reference material

- [AI lab](https://github.com/shai-ar/ai-engineering-research-lab)
- [Claude Code constitution](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/CLAUDE.md)
- [Agents and skills](https://github.com/shai-ar/ai-engineering-research-lab/tree/main/.claude)
- [MCP runtime](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/mcp-local.md)
- [Agent controls](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/industry-controls.md)
- [Session checkpointing](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/checkpoints.md)
- [Coordinator](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/coordinator-subagent.md)
- [Offline orchestration hub](https://github.com/shai-ar/engineering-portfolio/blob/main/ai_lab/README.md)

## Durable human approval — verified draft experiment

AI-assisted synthetic research; evidence checked 2026-12-12. [AI lab PR #10](https://github.com/shai-ar/ai-engineering-research-lab/pull/10) demonstrates context-bound single-use approval with atomic SQLite approval consumption and queue insertion, including a concurrent-consumption regression.

At [tested commit 988ae57](https://github.com/shai-ar/ai-engineering-research-lab/commit/988ae575b8a36860dbde5a5d31ffeb29b669e80c), [specification regression](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48671768023), [security verification](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48671768013) and [secret audit](https://github.com/shai-ar/ai-engineering-research-lab/actions/runs/48671768020) succeeded. Reproduce from that checkout: `python -m pip install -r requirements-ai.txt`, `python -m unittest discover -s tests -v`, and `python -m ai_lab.context_approval`.

Draft, unmerged, not deployed; no live model execution claimed. SQLite atomicity does not establish distributed exactly-once delivery. Related [portfolio PR #7](https://github.com/shai-ar/engineering-portfolio/pull/7) remains draft. Next gate: maintainer review and roadmap/board reconciliation; no broader roadmap issue is closed by this evidence.

## Further study (planned)

Native SDK hooks, durable fork lineage and scoped spawning; live Anthropic and native Claude Code not verified.

Source and tests remain in their original repositories. Consult each linked reference for scope, reproduction and evidence.
