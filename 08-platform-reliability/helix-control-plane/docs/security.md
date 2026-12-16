# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

## Exposure and trust

The default loopback listener accepts local processes without authentication.
Compose and Kubernetes explicitly select plaintext lab mode. Use only disposable
synthetic data on an externally isolated network. Neither mode provides a user
privacy boundary. Keep both away from shared or public ingress.

The [mutual TLS listener](identity.md) verifies client credentials and maps
certificate pins to a tenant, actor and role. Storage and metrics are scoped
by tenant. A writer represents a trusted service for the entire tenant.
Human customer authorization must be enforced upstream. Restart for pin changes.
The SQLite files require encrypted storage. The [backup tool](backup.md)
encrypts snapshots separately.

## Fault drill

Only an explicitly enabled loopback lab accepts POST /admin/fault.
Every request requires a unique Idempotency-Key for each intended operation.
Reusing the same key and payload returns the previous acceptance without
extending the lease. Send X-Dry-Run with value true for a non-mutating check.
The JSON object must contain exactly a boolean reject and an integer delay_ms
between 0 and 5000. Reset with false and zero using a new key. An active fault
expires after 30 seconds. The next request clears expired state before use.
The lock serializes changes. Failed verification or logging restores prior
state. Restarting clears fault state and the 1024-entry replay cache.
After saturation new injections fail closed and resets remain available.
HELIX_STOP=1 or HELIX_STOP_RESERVATIONS=1 disables injection at startup.
Restart to change the environment. Logs identify a local peer only and require
a trusted external collector for durability. The drill cannot authorize
infrastructure operations.

## Release boundary

Use python -B -m scripts.readiness from a trusted checkout. Exit 1 indicates
a local check failure. Exit 2 indicates outstanding release evidence after
local verification. The separate --check mode validates the local CI subset.
Keep output outside the checkout. The declared inventory covers selected
dependencies and image references. It does not enumerate installed image layers.
Pattern scanning cannot prove credential absence. Independent image, history,
dependency, deployment, identity, recovery and release reviews remain required.
