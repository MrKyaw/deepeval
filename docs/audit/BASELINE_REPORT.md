# Baseline report (2026-12-19)

Partial by design (library repo; no service to probe). Executed in-session:
- Manifests parsed: Poetry project `deepeval` 4.2.6, pytest/ruff config in pyproject.toml.
- Config evals (new pilot): `python scripts/check_config_evals.py` → 2/2 passed.
- `make verify` components executed individually where the Poetry env exists; full-suite timing not claimed (see plan E2). Integration suites need provider keys and were NOT run (by design, never fabricated).
