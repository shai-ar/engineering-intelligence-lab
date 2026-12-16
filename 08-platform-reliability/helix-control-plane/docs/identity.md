# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

## Reservation service identity

The default loopback laboratory accepts unauthenticated traffic from local processes.
Use only disposable synthetic data. Binding any other address requires either the
complete mutual TLS configuration below or explicit `HELIX_ISOLATED_LAB=1`.
That switch permits plaintext access to the shared laboratory database. It cannot
provide isolation itself. Restrict its use to a disposable, externally isolated network.
Fault injection requires loopback and test mode and is unavailable with mutual TLS.

### Secure listener

Set these five environment variables to paths. Supply existing approved material via
read-only mounts, except for the writable tenant directory. Remove both laboratory
and test flags. Run as an unprivileged user with a dedicated encrypted volume.

| Variable | Required content |
| --- | --- |
| HELIX_TLS_CERT | PEM server certificate chain matching the service DNS name |
| HELIX_TLS_KEY | Protected PEM key readable only by the service |
| HELIX_CLIENT_CA | Dedicated PEM trust roots for client authentication |
| HELIX_IDENTITIES | Operator-controlled JSON policy file |
| HELIX_TENANT_DIR | Absolute path to a private service-owned directory with mode 0700 |

Start with `python -m helix.server`. Clients must validate the server name and chain
and present an approved short-lived client certificate. Use a TLS passthrough
listener. HTTP probes and the plaintext exercise scripts cannot authenticate here.

The policy is one JSON object with 1 to 256 entries and a 64 KiB limit. Each key
is the lowercase SHA-256 digest of a client leaf certificate in DER form. Each value
has exactly three fields. Use an opaque service identifier for `actor` and a stable
account identifier for `tenant`. Both must match `[a-z][a-z0-9-]{0,47}`.
The third field, `role`, grants the following routes.

| Role | Scope |
| --- | --- |
| reader | GET /inventory/room-101 |
| writer | Reader access and POST /reservations for that tenant |
| monitor | GET /healthz, /readyz and tenant-scoped /metrics |

Reserve monitor access for trusted operators. Readiness checks only the monitor's
own store. A writer can replay its tenant's bookings by idempotency key. There is
no customer-level identity. Each tenant has a separate SQLite file and inventory.
Never reassign a tenant identifier. The service process can access all tenant files.
Protect its filesystem, policy mounts and logs against other workloads.

TLS 1.3 chain verification precedes pin lookup. HTTP headers cannot establish identity.
The service caps active workers at 32 and limits mapped GET and POST requests to
120 per tenant over a rolling minute, including denied routes. Limits reset on restart.
Use upstream connection controls against handshake exhaustion and slow connections.
The socket inactivity timeout is five seconds. Multi-instance quotas are unsupported.

For rotation, stage the replacement pin, restart, migrate clients, remove old pins
and restart again. Revoke compromised access by removing pins and restarting immediately.
No live policy reload or online revocation checks are implemented.

### Verification boundary

Run `python -m unittest discover -s tests -p test_identity.py`. Tests exercise
policy validation, route permissions, concurrent quota enforcement, separate inventory,
replay isolation and TLS settings. Certificate loading is mocked. Live certificate
validation, expiry, untrusted issuers, rotation, durable audit and deployment probes
require separate verification before release.
