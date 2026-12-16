# Technology-agnostic engineering curriculum

Progress from computational foundations to architecture and research. Choose languages by constraints, ecosystem, runtime and operational needs; examples below are a roadmap, not claims of completed implementations.

| Module | Topics | Candidate implementations |
|---|---|---|
| [M01 · Computational foundations](01-computational-foundations/README.md) | Complexity, arrays, strings, hashing, recursion, sorting, graphs, dynamic programming | C, C++, Java, Python, Rust |
| [M02 · Systems programming](02-systems-programming/README.md) | Memory, pointers, ownership, threads, async I/O, sockets, processes | C, Rust, Go, Java |
| [M03 · Software design](03-software-design/README.md) | OOP, functional composition, SOLID, contracts, testing, refactoring | Java, C#, Kotlin, TypeScript, Python |
| [M04 · Database engineering](04-database-engineering/README.md) | SQL, indexing, isolation, query plans, storage engines, caching | SQL, PostgreSQL, Redis, Go, Rust |
| [M05 · API and integration](05-api-integration/README.md) | HTTP, REST, gRPC, GraphQL, OpenAPI, AsyncAPI, schema evolution, adapters | Java, Go, C#, TypeScript, Python |
| [M06 · Distributed systems](06-distributed-systems/README.md) | Consensus, partitioning, replication, queues, outbox, sagas, consistency | Go, Java, Rust, RabbitMQ, Kafka |
| [M07 · Data engineering](07-data-engineering/README.md) | Batch, CDC, streaming, orchestration, quality, lakehouse | SQL, Python, Scala, Spark, Flink, dbt |
| [M08 · Platform and reliability](08-platform-reliability/README.md) | Containers, infrastructure as code, SLOs, tracing, chaos, capacity | Bash, Go, Terraform, Kubernetes, OpenTelemetry |
| [M09 · Security engineering](09-security-engineering/README.md) | Threat models, identity, authorization, secure coding, supply chain | OWASP, OIDC, Python, Java, Rust, policy languages |
| [M10 · System architecture](10-system-architecture/README.md) | Modular monolith, microservices, event-driven systems, ADRs, cost and failure analysis | Language-neutral diagrams, contracts and comparative prototypes |
| [M11 · Retrieval and agents](11-ai-agentic-engineering/README.md) | Retrieval, inference, evaluation, tool contracts, agent orchestration, MCP | Python, TypeScript, Go, local models |
| [M12 · Applied research](12-engineering-research/README.md) | Reproducible experiments, alternative designs, benchmark methodology | Select tools per hypothesis |

[Runnable curriculum](docs/portfolio-evidence.md) · Subject assignments, reproduction commands and review criteria.

## Implementation standard

Each exercise should define the problem, constraints, baseline and alternatives, complexity where applicable, runnable examples, tests, and measured evidence where relevant. Cross-language examples should share contracts and test vectors. Avoid translating every exercise into every language without a meaningful comparison.

## Domain case studies

Order-to-cash is one generic synthetic distributed-system case study, alongside resource allocation, security automation and other independent examples. It does not implement Oracle Communications BRM, Portal software, proprietary opcodes or proprietary source. No employer or vendor code is included by implication. Domain expertise and general engineering primitives are separate.

## Existing evidence

[Industry catalog](INDUSTRY-CATALOG.md) · [Engineering roadmap](ROADMAP.md) · [Software foundations](https://github.com/shai-ar/engineering-portfolio) · [AI research](https://github.com/shai-ar/ai-engineering-research-lab).
