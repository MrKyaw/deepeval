# Requirements traceability (2026-12-19)

| ID | Design | Implementation | Evidence |
|---|---|---|---|
| FR-001..003 | spec §11 | deepeval/metrics, test_case, models | upstream CI suites (maintainer-owned) |
| FR-004 | spec §2 | pilot artifacts (this change) | evals/check_config_evals.py 2/2 |
| FR-005 | spec §7 | evals/ + agent-evals.yml (deterministic v1) | CI on PR; model-based = planned |
| SEC-001/002 | spec §9 | hooks + env-only keys | hook tests executed |
| SEC-004 | spec §10 | production-gate hook | block/allow cases executed |
| AI-001/002 | spec §7 | deterministic detector + config evals | unit tests 4 passed (bands) |
