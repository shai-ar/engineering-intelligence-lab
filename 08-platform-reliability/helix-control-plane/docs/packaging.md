# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

## Pick an installation

Use one format per environment. Version 1.0.0 labels this reference build.
The portable bundle contains the application and service templates. The source
kit adds the build scripts, deployment files, tests and operational guides.
Use disposable synthetic data on an isolated machine. The loopback listener
allows all local processes. Do not bind it publicly.

| Target | Format | Start |
|---|---|---|
| Windows 10/11 and Server | ZIP, CPython 3.11+ | `py -3 -I helix.pyz serve` |
| macOS, Linux and FreeBSD | ZIP, CPython 3.11+ | `python3 -I helix.pyz serve` |
| Python virtual environment | py3-none-any wheel | `helix serve` |
| Debian and Ubuntu with Python 3.11+ | architecture-independent DEB | `helix-reliability serve` |
| Fedora and compatible RPM systems | RPM spec | Build on the target distribution |
| Alpine | APKBUILD template | Build with approved checksums and signing setup |
| Linux containers including Docker Desktop Linux mode | Docker archive | Load the matching architecture |
| Kubernetes | Kustomize or rendered YAML | Use one isolated configuration |

The zipapp and wheel require a Python runtime with sqlite3, ssl and zlib.
No interpreter is bundled. Use a user-private directory. By default the database
is under LOCALAPPDATA on Windows, ~/Library/Application Support on macOS and
XDG_DATA_HOME or ~/.local/share on other Unix systems, in a HELIX subdirectory.
For upgrades set HELIX_DB to the existing trusted database path before starting.
The old /tmp default is never imported automatically. Only one process should own
a database. On Windows use the local lab or a Linux container. The secure
listener and snapshot utility require POSIX permissions. Optional encrypted
snapshots also require the separately pinned cryptography dependencies.

Extract the portable ZIP, enter its directory and use the command above.
Check http://127.0.0.1:8080/readyz for a ready response. Stop with Ctrl+C.
Use [service templates](os-services.md) for background operation. The Windows
script requires preparing ACLs first. For a wheel, activate a fresh virtual
environment and run the following command from the artifact directory.

```sh
python -m pip install --no-index --no-deps helix_reliability-1.0.0-py3-none-any.whl
helix --version
helix serve
```

## Source kit


Enter 08-platform-reliability/helix-control-plane. Use a trusted build
environment with setuptools 84.2.1 and wheel 0.48.0. The packager reads a fixed
list of runtime files. Build to a fresh directory outside the checkout.

```sh
python3 -B scripts/package.py ../../../output
python3 -I ../../../output/helix.pyz --version
```

Verify built packages with `python3 -B scripts/test_packages.py ../../../output`. The smoke test needs local sockets, venv and pip.

On Linux the builder also produces a DEB when dpkg-deb is available.
See docs/linux-packages.md for RPM and Alpine staging. Verify checksums
against a trusted delivery channel. Checksums do not authenticate the publisher.

## Containers and Kubernetes

```sh
docker load -i helix-linux-amd64.tar.gz
docker run --rm --read-only --cap-drop ALL --security-opt no-new-privileges \
  --tmpfs /data:rw,noexec,nosuid,uid=10001,mode=0700 --memory 256m --pids-limit 64 \
  -e HELIX_ISOLATED_LAB=1 -e HELIX_HOST=0.0.0.0 \
  -p 127.0.0.1:8080:8080 helix-reliability:1.0.0
```

This example discards lab state on exit. Use an isolated container network.
From the source directory, build for the current host with
`docker buildx bake -f docker-bake.hcl local`. For an OCI archive covering
Linux amd64 and arm64 use the portable target with an OCI-capable builder
configured for both platforms. No target pushes images. Compose adds monitoring
for disposable labs. Validate with `docker compose config -q`.

Preload the versioned image on the target nodes. Render the lab using
`kubectl kustomize deploy` or the secure template using
`kubectl kustomize deploy/secure`. The latter requires existing secrets,
a dedicated namespace and a PVC. Follow docs/kubernetes.md before deployment.
Neither configuration creates a public ingress. The storage design requires a
single replica. Roll back by restoring the previous verified image and manifests
with the service stopped and the database backed up. Retain the data directory.

## GitHub Packages

For accounts with registry access, the reference package names are
`ghcr.io/shai-ar/helix:1.0.0` and `@shai-ar/helix@1.0.0`. Use existing
GitHub Packages credentials with read access. Never put tokens in the repository.

```sh
docker pull ghcr.io/shai-ar/helix:1.0.0
docker run --rm --network none ghcr.io/shai-ar/helix:1.0.0 python -B -m helix --version
npm install --ignore-scripts --registry=https://npm.pkg.github.com @shai-ar/helix@1.0.0
npx --no-install helix --version
```

The npm CLI requires Node.js 20+ and CPython 3.11+. The image supplies
its own Python runtime. A reviewed package manifest change on main runs
publication. Pull requests verify builds without registry write access.
A failed publication may leave one registry updated. Check both versions
before retrying on the same commit. Production readiness is evaluated separately.
