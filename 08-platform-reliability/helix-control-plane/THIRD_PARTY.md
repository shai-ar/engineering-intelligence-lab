# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

Original materials remain proprietary under NOTICE.md. The core service uses
the Python standard library. The following separately obtained images provide
the runtime and optional local monitoring services.

Image | Main project license | Upstream
--- | --- | ---
python | PSF-2.0 | [Python Software Foundation and contributors](https://docs.python.org/3.12/license.html)
prom/prometheus | Apache-2.0 | [Prometheus authors](https://github.com/prometheus/prometheus)
prom/alertmanager | Apache-2.0 | [Prometheus authors](https://github.com/prometheus/alertmanager)
grafana/grafana-oss | AGPL-3.0-only | [Grafana Labs and contributors](https://github.com/grafana/grafana)

Optional offline backup dependencies for CPython 3.11 through 3.13

Package | License | Upstream
--- | --- | ---
cryptography | Apache-2.0 OR BSD-3-Clause | [Python Cryptographic Authority](https://github.com/pyca/cryptography)
cffi | MIT-0 | [CFFI authors](https://github.com/python-cffi/cffi)
pycparser | BSD-3-Clause | [Eli Bendersky](https://github.com/eliben/pycparser)

The CycloneDX inventory covers declared tags and principal project licenses.
It excludes bundled native libraries, transitive image contents, CI tooling and host packages. Preserve
upstream notices and review source availability and redistribution obligations
before distributing images or exposing modified services.

From the HELIX directory, regenerate with
`python -B -m scripts.readiness --sbom > sbom.cdx.json`.
Run `python -B -m scripts.readiness` in a trusted, isolated lab checkout.
Keep report output outside the scanned directory. Exit 1 indicates failed
local verification. Exit 2 indicates outstanding release controls.
Only `--check` can return success for local verification alone.
The audit reads the project tree excluding Python cache directories and
includes HELIX workflows. Pattern matching and static import checks cannot
establish credential absence or resolve dynamic dependencies.
