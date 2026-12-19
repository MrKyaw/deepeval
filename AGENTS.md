# DeepEval — working agreement

Purpose: LLM evaluation library (metrics, test cases, benchmarks, CLI) — `deepeval/` package, Poetry-managed (`pyproject.toml`, version 4.2.6 at baseline), pytest suite under `tests/`, 15+ GitHub workflows. Read `intent.md` (why), `spec.md` (what/where), `plan.md` (work queue) before changing behaviour.

## Architecture map
- `deepeval/metrics/` — metric implementations (core + `community/`); `deepeval/test_case/`, `deepeval/dataset/`, `deepeval/benchmarks/` — evaluation primitives; `deepeval/models/` — provider wrappers; `deepeval/evaluate/` + `deepeval/tracing/` — execution/tracing.
- Graph navigation lives in `graphify-out/` (generated; query it, never hand-edit).

## Commands (must pass before reporting done)
- `make verify` — ruff check + format check + targeted pytest (mirrors CI core subset).
- `make test` — full core suite: `poetry run pytest tests/test_core -q` (needs `poetry install`; integration suites need provider keys — never print them).
- Lint: `ruff check .` / `ruff format --check .` (config in `pyproject.toml`).
- Release/deploy: no production deployment of this library from this repo; publishing follows `.github/workflows/release.yml` + maintainer process only. Never publish without explicit maintainer approval.

## Conventions (hard-won; do not relitigate per change)
- Evidence or it didn't happen: cite exact commands and counts. Never weaken/delete a failing test, never fabricate pass rates, timings, or benchmark numbers.
- No secrets in repo/logs/chat: API keys come from environment only (`.env.example` documents names); test fixtures use fakes/mocks, never real keys.
- Preserve others' work: check `git status` first (main checkout may hold uncommitted community-metric work); commit only your paths; never force-push shared branches.
- Deterministic metrics stay deterministic: no model call inside a metric that is declared deterministic (see community metric contracts).
- Additive changes first; breaking API changes need explicit maintainer decision + changelog (`.github/workflows/changelog.yml`).

## Definition of done
Tests added/updated and green locally + CI · docs synced (`intent/spec/plan` IDs when behaviour changes) · changelog entry for user-visible changes · rollback stated (revert commit; published versions are immutable).

## Prohibited without explicit maintainer approval in-session
Releasing/publishing packages; relaxing test assertions or markers to pass; changing auth/credential handling; destructive git/data operations; reading or printing secrets.
