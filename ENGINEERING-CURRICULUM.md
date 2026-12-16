# Technology-agnostic engineering curriculum

Progress from computational foundations to architecture and research. Choose languages by constraints, ecosystem, runtime and operational needs; examples below are a roadmap, not claims of completed implementations.

| Level | Topics | Candidate implementations |
|---|---|---|
| 01 Foundations | Complexity, arrays, strings, hashing, recursion, sorting, graphs, dynamic programming | C, C++, Java, Python, Rust |
| 02 Runtime and systems | Memory, pointers, ownership, threads, async I/O, sockets, processes | C, Rust, Go, Java |
| 03 Software design | OOP, functional composition, SOLID, contracts, testing, refactoring | Java, C#, Kotlin, TypeScript, Python |
| 04 Data and persistence | SQL, indexing, isolation, query plans, storage engines, caching | SQL, PostgreSQL, Redis, Go, Rust |
| 05 APIs and integration | HTTP, REST, gRPC, GraphQL, OpenAPI, AsyncAPI, schema evolution, adapters | Java, Go, C#, TypeScript, Python |
| 06 Distributed systems | Consensus, partitioning, replication, queues, outbox, sagas, consistency | Go, Java, Rust, RabbitMQ, Kafka |
| 07 Data engineering | Batch, CDC, streaming, orchestration, quality, lakehouse | SQL, Python, Scala, Spark, Flink, dbt |
| 08 Platform and reliability | Containers, infrastructure as code, SLOs, tracing, chaos, capacity | Bash, Go, Terraform, Kubernetes, OpenTelemetry |
| 09 Security | Threat models, identity, authorization, secure coding, supply chain | OWASP, OIDC, Python, Java, Rust, policy languages |
| 10 Architecture | Modular monolith, microservices, event-driven systems, ADRs, cost and failure analysis | Language-neutral diagrams, contracts and comparative prototypes |
| 11 AI engineering | Retrieval, inference, evaluation, tool contracts, agent orchestration, MCP | Python, TypeScript, Go, local models |
| 12 Research | Reproducible experiments, alternative designs, benchmark methodology | Select tools per hypothesis |

[Runnable curriculum](docs/portfolio-evidence.md) · Subject assignments, reproduction commands and review criteria.

## Implementation standard

Each exercise should define the problem, constraints, baseline and alternatives, complexity where applicable, runnable examples, tests, and measured evidence where relevant. Cross-language examples should share contracts and test vectors. Avoid translating every exercise into every language without a meaningful comparison.

## Domain case studies

Order-to-cash is one generic synthetic distributed-system case study, alongside travel reservation, security automation and other independent examples. It does not implement Oracle Communications BRM, Portal software, proprietary opcodes or proprietary source. No employer or vendor code is included by implication. Domain expertise and general engineering primitives are separate.

## Existing evidence

[Industry catalog](INDUSTRY-CATALOG.md) · [Engineering roadmap](ROADMAP.md) · [Software foundations](https://github.com/shai-ar/engineering-portfolio) · [AI research](https://github.com/shai-ar/ai-engineering-research-lab).
