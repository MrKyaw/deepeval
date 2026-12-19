# Specification — DeepEval (AI-native SDLC pilot)

Companion to `intent.md` (FR/NFR/SEC/AI/AC IDs refer to it). Evidence basis: repo at 4.2.6 (HEAD `55ac4392a`, 2026-12-19), CI workflow inventory, Poetry manifests. Measurements vs estimates labelled.

## 1. Architecture — current state (verified)
Python library (`deepeval/`): metrics (core + community), test_case/dataset/benchmarks, model provider wrappers (`deepeval/models/`), evaluation engine + tracing. TypeScript companion under `typescript/`. Docs site under `docs/` (Next.js app + content). CI: 15+ workflows (test_core, test_metrics, test_integrations, test_model_registry, typescript_*, black/ruff via pre-commit, changelog, release). Tests: `tests/test_core`, `tests/test_integrations`, metrics suites; pytest + xdist + asyncio markers (`skip_test` excluded by default addopts).

## 2. Target state (this programme)
Identical runtime. Additions are process/tooling: intent/spec/plan chain, REVIEW policy, Makefile verify mirror, control bands v1 (report-only), agent hooks/skills/evals, audit evidence.

## 3. Transition states
T0 today (process in chat/PRs) → T1 pilot artifacts + guardrails (this change) → T2 continuous evals + bands live history → T3 maintainer decisions (branch protection identities, release path hardening).

## 4. Capacity model
Library, not a service: no runtime concurrency SLO. CI minutes are the scarce resource (workflow matrix across core/integrations/typescript). Estimates: core suite runtime measured locally via `make verify` (recorded in baseline); timeouts in CI are workflow-level. No perf claims beyond executed runs.

## 5. APIs
Public Python API (`deepeval.evaluate`, metrics classes, CLI entry `deepeval` via Poetry scripts). Additive evolution; breaking changes require maintainer approval + changelog. CLI commands stable; new flags additive.

## 6. Data
Test cases/datasets are user-owned files (JSON/CSV/data classes); library persists results only where the user directs (Confident platform optional sync — credentials env-only). No library-side datastore migrations.

## 7. AI architecture
Metrics split deterministic (no model call) vs model-based (judge LLM via provider wrappers). Agent configuration (CLAUDE/AGENTS/skills/hooks) treated as code: CI evals gate changes (`agent-evals.yml`, deterministic subset first). Prompt/judge changes require eval evidence before merge per REVIEW.md Compliance pass.

## 8. UI/UX
Docs site (Next.js) + CLI output. Accessibility target: semantic docs, keyboard-operable nav (existing site conventions); no new UI surface in this pilot.

## 9. Security architecture (summary)
Threats: leaked provider keys (env-only, hook-blocked paths, secret-pattern review), supply chain (Poetry lock, pinned CI actions), weakened tests (review policy + hooks), generated-file drift (graphify-out/registries regenerated, never hand-edited). No certification claimed.

## 10. Trade-offs (recorded)
Poetry retained (existing lock/tooling; uv migration is a separate maintainer decision) · deterministic-first evals (no API spend in CI default path) · report-only bands v1 (human triage before any automation) · AGENTS.md canonical + CLAUDE.md symlink (portfolio standard).

## 11. Requirement → design map (extract)
FR-001→`deepeval/metrics/`; FR-002→`test_case/dataset/benchmarks`; FR-003→`deepeval/models/`; FR-004→this pilot's artifacts; FR-005→`evals/` + `agent-evals.yml`; SEC-001→env-only keys + hooks; SEC-002→protect-paths hook; SEC-004→release workflow + approval gate; AI-001→deterministic metric contracts; AI-002→evals CI.
