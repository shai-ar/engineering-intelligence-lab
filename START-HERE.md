# Start here

Choose a technical question rather than a repository name.

| Question | Reference | Reproduce |
|---|---|---|
| How can a coordinator fail closed? | [Release assessment](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/coordinator-subagent.md) | In AI lab: python -m ai_lab.coordinator |
| How can tool interoperability be tested locally? | [MCP guide](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/docs/mcp-local.md) | Follow dependency setup, then python -m ai_lab.mcp_client |
| How do transactions preserve invariants? | [Ledger](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/ledger.py) | In engineering portfolio: python -m unittest discover -s tests -v |
| How do API-led contracts evolve? | [Integration design](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/enterprise-integration.md) | Same regression suite |
| How can release evidence fail closed? | [Release gate](https://github.com/shai-ar/devsecops-platform) | In release gate repo: python -m unittest discover -v |

Use isolated environments and synthetic data. Review dependencies before installing. No live credentials are needed for these local examples. The release gate does not authenticate evidence yet; the coordinator is deterministic, not a live model team.

## Engineering reading order

1. Read the problem and assumptions.
2. Inspect the implementation and negative tests.
3. Run the documented commands in a disposable environment.
4. Review the CI evidence and limitations.
5. Follow the [roadmap](ROADMAP.md) for open research questions.

## Publication standard

Record actual environment and commands, evidence links, limitations and residual risks. Do not equate passing tests with production readiness. Preserve provenance and rights notices. Personal review is recorded only when performed.
