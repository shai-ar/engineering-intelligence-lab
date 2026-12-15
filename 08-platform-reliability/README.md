# Platform and reliability

[Curriculum](../ENGINEERING-CURRICULUM.md) · [Library index](../LIBRARY.md)

## Existing reference material

- [Retries, bulkhead and error budget](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/industry-patterns.md)
- [TLS deployment and backup](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/local-deployment.md)
- [Concurrent workload](https://github.com/shai-ar/engineering-portfolio/blob/main/distributed/smoke.py)
- [Recovery and role templates](https://github.com/shai-ar/engineering-portfolio/blob/main/docs/operational-controls.md)

## Applied reference system

**[HELIX — Reliability Control Plane](helix-control-plane/README.md)**: runnable transaction-safe reservation API, concurrent correctness regression, SLO release gate, Prometheus instrumentation, fault drills, capacity exercise, and Kubernetes laboratory deployment. The local capabilities are implemented and tested; multi-region delivery is documented as a future production architecture.

## Further study (planned)

Sustained load at scale, multi-region failover validation, Kubernetes persistence modernization, full infrastructure as code and real-user SLI ingestion.

Source and tests remain in their original repositories. Consult each linked reference for scope, reproduction and evidence.
