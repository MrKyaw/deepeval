# Plan — AI-native SDLC pilot (DeepEval)

Inputs: `intent.md` v1.0 (approved on merge), `spec.md`, audit artifacts in `docs/audit/`.
Mode: read-only plan first (this file), then controlled execution per task. Releases/publishing remain maintainer-only.

## EPIC E1 — SDLC foundations (P0/P1) — this change
| Task | Files | Tests / evidence | Rollback |
|---|---|---|---|
| T1.1 Intent/spec/plan artifacts | `intent.md`, `spec.md`, `plan.md` | Owner merge = approval | revert commit |
| T1.2 Audit & compliance record | `docs/audit/*.md` | Cross-checked vs repo/CI manifests | revert commit |
| T1.3 Institutional knowledge | `AGENTS.md`, `CLAUDE.md` symlink | Symlink resolves; commands verified | revert commit |
| T1.4 Review policy | `REVIEW.md` | Adopted from this PR onward | revert commit |
| T1.5 Verify wrapper | `Makefile` (`test/lint/build/verify`) | `make verify` executed | revert commit |
| T1.6 Guardrail hooks + verifier agent + skill | `.claude/settings.json`, `.claude/hooks/*`, `.claude/agents/verifier.md`, `.claude/skills/secure-metric-change/SKILL.md` | Hook behaviour tests (block/allow/fail-closed) executed in-session | remove `.claude/` |
| T1.7 Control bands v1 + evals CI | `bands.yaml`, `scripts/detect_bands.py`, `tests/test_bands.py`, `evals/check_config_evals.py`, `.github/workflows/{bands,agent-evals}.yml` | Unit tests; synthetic probe labelled; weekly/scheduled report-only | disable workflows |

Dependencies: none (all new files; generated-file paths untouched). Parallel-safe: yes.

## EPIC E2 — Continuous evals depth (P1)
Deterministic config evals → model-based judge evals with budget (OQ-003); incident-to-eval discipline per playbook Stage 4.

## EPIC E3 — Release hardening (P1/P2)
Branch-protection approver identities (OQ-002); SBOM/signing evaluation for release workflow; changelog automation check.

## EPIC E4 — Deferred
Docs-site accessibility audit; TypeScript companion SDLC parity; multi-metric bands history tuning.

## Global definition of done (per task)
Code + tests green locally and in CI; docs synced same PR; no secrets; rollback stated; measured evidence cited; deviations updated in `plan.md` same commit. Publishing only via maintainer release path with explicit approval (SEC-004).
