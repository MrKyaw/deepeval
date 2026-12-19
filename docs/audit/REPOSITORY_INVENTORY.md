# Repository inventory (2026-12-19)

Entry points: `deepeval/` package (`__init__`, CLI via Poetry scripts), `typescript/` (package.json), `docs/` (Next.js). Manifests: `pyproject.toml` + `poetry.lock`, `.pre-commit-config.yaml`. CI: `.github/workflows/` (core, metrics, integrations, model-registry, templates, typescript x5, changelog, release, pr-title, agent_skills_check, black). Tests: `tests/test_core`, `tests/test_integrations`, metric suites.

Exclusions: `.venv/`, `node_modules/`, `__pycache__/`, `graphify-out/` (generated graph), `build/`, caches, third-party sources in venvs.
