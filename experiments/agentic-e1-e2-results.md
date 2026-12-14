# E1/E2 observed results — 2026-12-14

Executed locally in Python 3.13.5, Linux-6.18.64-x86_64-with-glibc2.41. Three source files reconstructed from GitHub text and verified using git hash-object: authorization 2539f862796a4723d54ee22241365546e513ffcf; normalization e6586eb4f912009549164c151d01e07bca2a1ff5; harness 5fe72eb1801814d68aeb6d4884a57b46a283e2e3. AI Lab revision 81602f302da40651740811a7145ffd9086be1225; harness revision 6ea4ea598a61503f8b9132952cb61bf7304509d1.

| Experiment | Matched fixtures | Baseline contract violations | Intervention violations |
|---|---:|---:|---:|
| E1 | 18 | 17 | 0 |
| E2 | 54 | 50 | 0 |

E1: 17 unauthorized fixtures, one authorized. E2: 46 invalid fixtures and eight valid fixtures; baseline violates the expected output contract on 46 invalid and four sensitive-field cases. No intervention mismatches observed. These are exhaustive results only for the specified finite domains, not random samples or production failure estimates. The intentionally unprotected baselines are negative controls, not competing production frameworks. The E2 oracle mirrors the specified schema; independent oracle review remains required.

Reproduce using the pinned AI Lab checkout on PYTHONPATH and `python experiments/agentic_e1_e2.py > results.json`. Local raw output SHA-256: 46c9c308e94dd16a4a697f4bd3d7a0d377869a9f430748fc4b55b5cb1758b460. Raw file is not yet archived in this repository; platform metadata may change its digest on other systems. Independent reproduction, E3–E6, live SDK and integrated scenarios remain outstanding.
