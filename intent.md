# Intent — DeepEval (AI-native SDLC pilot)

**Metadata:** project `deepeval` · version 1.0 · 2026-12-19 · owner: repository maintainers (MrKyaw session) · execution mode: `audit_and_extend` (pilot) · sources: official playbook <https://claude.com/resources/articles/the-ai-native-sdlc-playbook> (fetched and read in full 2026-12-19), `AI_NATIVE_SDLC_MASTER_PROMPT.md` (supplementary).

## Problem statement
DeepEval is a widely-used LLM evaluation library whose delivery process lives in chat/PRs: no intent/spec/plan chain, no review policy file, no control bands, no agent guardrails. Agent-written changes now outpace human review capacity; governance must become artifact-driven and deterministic without slowing the maintainers.

## Business context
Open-source library (Poetry, v4.2.6 baseline) consumed by AI builders for metric evaluation, benchmarking, and regression testing of LLM apps. Value = trustworthy metrics and reproducible eval evidence. This pilot formalises the loop around the existing codebase; it does not restart the product.

## POCQ
**Undefined in the source prompt** (flag, do not invent). OQ-001; nothing depends on it.

## Pain points (observed at baseline)
- No `intent.md`/`spec.md`/`plan.md`/`REVIEW.md`/`bands.yaml`/`Makefile` at repo root; institutional knowledge scattered across `docs/`, `README.md`, `CONTRIBUTING.md`.
- Dirty main checkout (`feat/community/agent-as-a-judge`) carries large uncommitted community-metric work — process must protect in-flight work by default.
- No deterministic guardrails for agents (secrets, generated files, test weakening).

## Users / stakeholders
Maintainers (releases, reviews); contributors (PR authors); downstream users of the library; future agents maintaining the repo.

## Current → future state
Current: mature library, 15+ CI workflows (core/integrations/metrics/models/typescript), strong pytest suite (Poetry/pytest-xdist). Future: same codebase plus machine-readable intent→spec→plan→diff→test→review→release loop, deterministic control bands, agent hooks/skills — verified by execution, never by assertion.

## Objectives (measurable)
- OBJ-001 Zero regressions: mandatory CI suites green per merge.
- OBJ-002 Every change traceable FR→spec→plan→diff→test→evidence.
- OBJ-003 No secrets or weakened tests reach the repo (hooks + CI + review).
- OBJ-004 Release only via the existing maintainer release path with explicit approval.

## Functional requirements
- FR-001 Metrics library incl. deterministic community metrics — implemented.
- FR-002 Test-case/dataset/benchmark evaluation workflows — implemented.
- FR-003 Model provider integrations — implemented.
- FR-004 SDLC pilot artifacts (this change) — in progress.
- FR-005 Continuous agent-configuration evals in CI — planned (deterministic subset now; model-based later).

## Non-functional requirements
- NFR-001 Backward compatibility: additive APIs preferred; breaking changes maintainer-gated.
- NFR-002 Evidence over assertion: executed counts/timings cited; unmeasured items labelled.
- NFR-003 Reproducible dev/test: Poetry lock + `make verify` mirror of CI core.

## Security requirements
- SEC-001 No secrets in repo/logs/evidence: env-only keys, `.env.example` names only.
- SEC-002 Generated files never hand-edited (graphify-out, compiled registries).
- SEC-003 Branch protection on the default branch (maintainer decision; enablement verified by API).
- SEC-004 Publishing/releases require explicit maintainer approval (never inferred).

## AI requirements
- AI-001 Deterministic metrics contain no hidden model calls.
- AI-002 Agent configuration (CLAUDE/AGENTS/skills/hooks) regression-tested like code (evals in CI).

## User journeys
J1 Maintainer triages PR → REVIEW.md passes → CI → approval → release workflow. J2 Contributor adds a metric → plan → tests → CI suites → review. J3 Agent session → reads intent/spec/plan/CLAUDE → implements → `make verify` → PR.

## Success metrics / SLIs
CI pass rate per merge; core suite green locally via `make verify`; bands report (weekly, report-only v1).

## Constraints
Upstream remote is `confident-ai/deepeval` (fork workflow respected); maintainer capacity is the bottleneck; provider-keyed integration suites cannot run without credentials (by design — never fabricate).

## Scope / non-goals
In scope: pilot artifacts + guardrails + verification wrapper. Non-goals: publishing a release, restructuring the library, changing public APIs.

## Acceptance criteria
AC-001 Traceability ID→spec→plan→diff→test→evidence per change. AC-002 CI mandatory suites green. AC-003 No claim beyond measured evidence. AC-004 Gates respected; deviations recorded in `docs/audit/PLAYBOOK_COMPLIANCE.md`.

## Open questions
OQ-001 POCQ definition. OQ-002 Branch-protection approver identities (upstream vs fork). OQ-003 Eval corpus/budget for model-based evals. OQ-004 Bands metric history accumulation start.

## Ownership / approval
Owner: repository maintainers. **Approval status: approved for `audit_and_extend` execution** — scope/mode decided by owner in session 2026-12-19; merging the PR carrying this file records acceptance (playbook Stage 1 governance).

## Revision history
v1.0 2026-12-19 — initial intent from audit baseline (4.2.6, HEAD `55ac4392a`).
