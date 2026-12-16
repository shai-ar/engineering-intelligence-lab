# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

Offline laboratory implementation. Original code is proprietary.
Run from the control plane directory with CPython 3.12.14 and no installed packages required.

```sh
umask 077
python3 -B -S -m helix.telemetry lab observe < batch.json
python3 -B -S -m helix.telemetry lab recommend < batch.json
```

Keep inputs and reports outside the source directory. Use a protected local file for
stdin and redirect sensitive output to private storage. Use only synthetic or
approved de-identified data. The following example uses a synthetic timestamp.
Replace it with the current epoch second when exercising the freshness gate.

```json
{"dependencies":{"api":[]},"samples":[{"tenant":"lab","service":"api","region":"west","id":"a","ts":1700000000,"requests":1000,"errors":3,"utilization":0.8,"change":false}]}
```

Each sample ends a disjoint interval. Dependencies map consumers to providers.
Use lowercase ASCII identifiers beginning with a letter, up to 48 characters,
with digits, underscores and hyphens allowed after the first letter. Identifiers
are echoed in recommendations. Never put sensitive information in them.

## Trust boundaries and limitations

Only the local OS account controls access to the code, tenant argument and files.
The tenant argument checks consistency within a batch. It cannot authenticate
a producer or enforce authorization between users. Never expose this CLI as
a shared service. Run unprivileged with no network or infrastructure credentials.
Telemetry can misrepresent system health. Its values cannot grant permissions,
select executable code or trigger changes. No persistent state, outbound calls,
privileged actions, rollback or execution audit exist.

The parser rejects the entire batch on invalid data. Limits include 1 MiB,
2,048 samples over 24 hours, 128 service-region pairs and 64 services.
Replays collapse within each batch only. Observe mode returns counts and coverage.
Recommendations require all graph services and a latest sample within five
minutes for each supplied pair. Missing regions cannot be detected without an
independent inventory. Cycles are traversed once per reachable node.

The experimental 99.9% success target applies to the submitted window.
Risk points sum 50 for an error breach, 30 for capacity pressure and 20 for
a change within 15 minutes. These weights are uncalibrated. Budget projections
hold the current error rate constant. Capacity extrapolates up to 12 recent
measurements linearly for at most a day. Associations do not establish cause.
