# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

## Offline backup and restore

Run from the control plane directory as the authorized local database owner.
The offline utility requires Python 3.11 or later with SQLite serialization and
the optional approved cryptography 50.0.0 package. No runtime package download
occurs. Tests skip when this dependency is absent. Treat skips as missing
recovery evidence.

Use encrypted local storage with operator-owned private directories (mode
0700), trusted ancestors and no other writers to the restore directory. Use
a separate directory and independently provisioned key for each tenant. Feed a
secret manager's read-only reference containing exactly 32 raw bytes on standard
input. Never supply the value as an argument or place it in the source tree.

```sh
python -B -m helix.backup backup /data/lab/db /archives/lab/snapshot-001 --tenant lab < /run/secrets/lab-backup
python -B -m helix.backup restore /archives/lab/snapshot-001 /recovery/lab/db --tenant lab < /run/secrets/lab-backup
python -B -m unittest discover -s tests -p test_backup.py -v
```

The SQLite backup API copies committed pages, including WAL changes, to
memory. The tool checks structural integrity, booking responses and conservation
of the 20 units of room-101. The format uses AES-256-GCM, a fresh random
96-bit nonce and authenticated version and tenant fields. Each database is
limited to 16 MiB. The restore path authenticates the entire archive before
staging plaintext in the private destination directory. It verifies the staged
database and publishes it using a create-only hard link. Existing targets and
restore paths with existing SQLite sidecars are rejected. The utility never
switches the live database. After a crash, inspect private staging files and
verify the destination independently before use.

The operator selects the tenant, source, key version and recovery point.
The database has no embedded tenant identity. Protect those mappings separately.
Authentication does not prevent rollback to an older valid snapshot. Keep an
independent restricted recovery catalog, rotate keys through the secret manager
and retain old keys only for the corresponding authorized recovery window.
The operator must verify application replay and reconcile any writes after the
snapshot before requesting cutover. Cross-region replication, remote key
retrieval, retention automation and privileged cutover are outside this utility.
