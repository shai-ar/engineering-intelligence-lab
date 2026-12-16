# Copyright © 2026 Shailesh Arora. All rights reserved.
PYTHON ?= python3
.PHONY: verify test lab audit inventory compose-config readiness
verify: audit test lab inventory
test:
	$(PYTHON) -B -m unittest discover -s tests
lab:
	$(PYTHON) -B -m scripts.verify_lab
audit:
	$(PYTHON) -I scripts/audit.py
inventory:
	$(PYTHON) -B -m scripts.readiness --sbom | cmp - sbom.cdx.json
compose-config:
	docker compose config -q
readiness:
	$(PYTHON) -B -m scripts.readiness
