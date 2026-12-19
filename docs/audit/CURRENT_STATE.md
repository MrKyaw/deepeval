# Current state — DeepEval (2026-12-19, baseline 4.2.6 @ 55ac4392a)

Verified from repo manifests/tree (no runtime service; library + docs site + TS companion).

## System shape
- `deepeval/metrics/` core + `community/` metrics; `test_case/`, `dataset/`, `benchmarks/` evaluation primitives; `models/` provider wrappers; `evaluate/` + `tracing/` execution. `typescript/` companion package; `docs/` Next.js site.
- Tooling: Poetry (`pyproject.toml`, lock committed), pytest (xdist/asyncio; `skip_test` excluded by default), ruff/black via pre-commit, 15+ workflows (core/metrics/integrations/model-registry/templates/typescript/changelog/release).

## Baseline facts
- Main checkout branch `feat/community/agent-as-a-judge` holds large uncommitted community-metric WIP (preserved; pilot work isolated in worktree/branch).
- No root intent/spec/plan/REVIEW/bands/AGENTS/Makefile/SECURITY before this pilot.
