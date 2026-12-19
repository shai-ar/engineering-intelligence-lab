# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

## Private Kubernetes deployment

Render the independent secure configuration from the control plane directory with
`kubectl kustomize deploy/secure`. The parent directory contains the separate
plaintext lab. Keep the two configurations in different namespaces. Rendering
requires no credentials. Applying a change requires explicit authorization.

### Operator prerequisites

Use an existing `helix-secure` namespace enforcing the restricted Pod Security
Standard. Require a NetworkPolicy-capable CNI, encrypted Secrets and encrypted
persistent storage. Restrict permission to modify pod labels, mount Secrets,
port-forward, execute commands, edit workloads or create policies. NetworkPolicy
allows are additive. Check for other policies that broaden these permissions.

Preload the verified `helix-reliability:1.0.0` image on eligible nodes. Both containers
use pull policy Never. Verify the signed digest independently and enforce the approved
digest at admission. A version tag alone does not establish image integrity.

Provision the following objects through approved channels. The template creates
neither credentials nor storage. Do not put secret contents into the build context.

| Existing object | Required contents |
| --- | --- |
| Secret `helix-identity` | Server chain `tls.crt`, key `tls.key`, dedicated client trust roots `clients.pem` and [identity mapping](identity.md) in `policy.json` |
| Secret `helix-probe` | Dedicated monitor client chain `tls.crt`, key `tls.key` and server trust roots `server.pem` |
| PVC `helix-storage` | Dedicated ReadWriteOncePod filesystem supporting SQLite WAL, POSIX locks, fsGroup 10001 and owner mode changes |

Require the server certificate DNS SAN to include `helix.helix-secure.svc`.
Map the probe certificate fingerprint to a dedicated monitor tenant with no
application data. Secret files use mode 0440 with pod group access. Restrict both
keys to this workload. The init container mounts only the PVC. It creates or
secures the tenant directory with mode 0700 and refuses links or foreign ownership.
Never share the volume. Recreate strategy and one replica avoid overlapping upgrades.
Expect downtime during replacement. Do not autoscale this SQLite deployment.

### Acceptance and recovery

1. Review the rendered resources and validate admission in an authorized private
   cluster. Confirm one pod, no service account token, a ClusterIP service on 443,
   no external ingress, and no outbound connections.
2. Allow only same-namespace clients labeled `helix-client=true` to reach TCP
   8080. Verify denial for other clients and rejection of missing, expired and
   unmapped certificates. Test each tenant with the same idempotency key.
3. Readiness authenticates over TLS 1.3 on loopback every ten seconds and tests
   only the probe tenant's store. Monitor other tenants separately. A failed
   probe removes the endpoint from service. The template omits automatic
   restarts on dependency failures to avoid restart loops.
4. Stage overlapping pins before rotating client credentials. Replace pods after
   policy or key updates. Check readiness and the certificate presented through
   the service before withdrawing prior trust. Remove compromised pins immediately.
5. For rollback, stop new traffic and confirm the prior signed build can read
   the current schema. Retain the PVC. Validate an encrypted SQLite-consistent
   backup on a separate volume before any authorized restore. Never restore
   revoked identities.

Local validation covered Kustomize rendering, YAML parsing and compilation of both embedded Python
commands. Cluster admission, storage behavior, real mutual
TLS, network enforcement and restore drills require independent execution evidence.
