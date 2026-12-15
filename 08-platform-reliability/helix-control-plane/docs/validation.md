# Verification and engineering acceptance

## Deterministic checks

`python -m unittest discover -s tests -v` exercises idempotent replay, mismatch rejection, last-unit contention, absent inventory, malformed identities and both release gate paths.

## Fault drill

Start the server with `HELIX_TEST_MODE=1` and an isolated `HELIX_DB` path; run `python scripts/exercise.py`. The script causes a controlled 503, removes the injected fault and confirms a follow-on reservation. It restores the fault setting in a `finally` block. Failure on a shared database is not a safe acceptance test.

## Capacity experiment

Use `python scripts/load.py --requests 200 --workers 10` on a disposable environment. The script emits observed p50, p95, completion rate and response status distribution; the seed store has only 20 units, so 409 after 20 successful bookings reflects business inventory constraints, not infrastructure errors. Reset the database between runs, specify CPU/memory, load profile and error acceptance thresholds, and report repeated measurements with confidence intervals before making capacity claims.

## Promotion stages

1. Static security review and unit correctness.
2. Ephemeral integration tests with database fault injection.
3. Soak and ramp workload with deterministic inventory snapshots.
4. Canary with release and rollback thresholds on affected traffic cohorts.
5. Regional game day simulating partition and fencing.
6. Disaster-recovery restore test with timed RTO/RPO.

Stages 2–6 are **future acceptance controls** unless separately evidenced. Do not label the local container as multi-region or enterprise-ready.

## Local orchestration reproducibility

For a local kind cluster, build and load the repository image before applying the Kustomize overlay:

```bash
kind create cluster --name helix
docker build -t helix-reliability:local .
kind load docker-image helix-reliability:local --name helix
kubectl apply -k deploy
kubectl rollout status deployment/helix-lab
kubectl port-forward service/helix-lab 8080:8080
```

The application uses `emptyDir` inside the pod. A pod replacement erases reservations, so this is strictly an ephemeral deployment exercise. Replace storage with a regional transaction service and add workload identity before considering production deployment.
