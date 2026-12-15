# Security and supply-chain guardrails

## Boundaries

The sample HTTP service uses synthetic identities and has no authentication or authorization. It is intentionally loopback-only by default. The test fault endpoint requires an explicit environment flag and checks the direct peer address. Do not use any forwarded address header as authorization evidence.

## Before production exposure

1. Terminate TLS at a controlled ingress with verified mTLS where appropriate; authenticate clients and authorize tenant-specific resource access.
2. Apply quotas and rate limits on both accepted reservations and rejected attempts. Restrict resource keys and reject untrusted input before storage.
3. Use managed secrets and workload identity; do not commit credentials or tokens. Enforce network policies between application, metrics, and storage.
4. Use signed, scanned container images pinned by digest and review external runner actions and dependency updates.
5. Implement encrypted backup/restore drills with retention and access controls; exercise forensic evidence capture for incident response.
6. Remove test admin routes or enforce independent privileged authentication for any production diagnostic control.

## Current limitations

The current reference has no per-user privacy boundary, production rate limiting, transport encryption, storage encryption, secret rotation, signed release artifacts, or distributed authorization. It is not suitable for real customer data or deployment on the public internet.
