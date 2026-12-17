# Applied case studies

[Lab home](../README.md) · [Subject library](../LIBRARY.md) · [Industry patterns](../INDUSTRY-CATALOG.md)

Each study follows a decision through an implementation or design. Start with the question, inspect the evidence, then identify the assumptions that would change in a deployed system.

| Case | Question | Where to start |
|---|---|---|
| Spec-driven software delivery | Can a policy change be reversed without losing prior agent spending? | [P004 · Executable specification and release rehearsal](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/004-spec-driven-delivery/README.md) · [Compare specification formats](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/004-spec-driven-delivery/tooling.md) |
| Order-to-cash | How does the reporting view recover from duplicate delivery? | [System architecture and evidence](order-to-cash.md) |
| Inventory reservation | Can simultaneous requests oversell the last unit? | [HELIX service](../08-platform-reliability/helix-control-plane/README.md) |
| Enterprise resource allocation | How do retries and expiring holds affect capacity under contention? | [Transaction boundaries](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/resource-allocation.md) |
| Vulnerability management | Which duplicate takes priority and what permits closure? | [Finding triage and verification](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/security-cases.md#finding-triage-and-remediation) |
| Revenue assurance | What evidence should a coordinator collect before escalating? | [Investigation specification](https://github.com/shai-ar/ai-engineering-research-lab/blob/main/specs/revenue-assurance.md) |
| Release security | What should happen when required evidence is missing? | [Release policy](https://github.com/shai-ar/devsecops-platform) |

The studies use synthetic data. Specifications describe design choices. For execution results, follow the linked project’s tests and workflow records.
