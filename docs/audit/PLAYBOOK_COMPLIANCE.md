# Playbook compliance — DeepEval pilot (2026-12-19)

Reference: official playbook fetched and read in full. Supplementary prompt items labelled as such.

| Play | Status | Evidence | Gap |
|---|---|---|---|
| 01 intent.md | Implemented (this change) | intent.md v1.0, approval on merge | survival metrics not instrumented |
| 02 spec in one session | Partial | spec.md drafted hand-in-hand; skills now exist for future sessions | skill-trigger testing pending Claude Code use |
| 03 plan mode / plan.md | Partial | plan.md E1-E4; per-change plans in PRs until habit forms | diff-vs-plan via REVIEW Compliance pass |
| 03 CLAUDE.md | Implemented | AGENTS.md + CLAUDE.md symlink | mistake-led loop starts now |
| 03 Skills | Implemented (1) | .claude/skills/secure-metric-change | expand per policy area (P2) |
| 03 Hooks guardrails | Implemented (repo-level) | .claude/settings.json + 2 tested hooks | managed settings if Claude Code adopted org-wide |
| 03 Parallel/subagents | Partial | worktree isolation practised; verifier.md defined | agent definitions only if Claude Code adopted |
| 04 Feedback loop | Implemented | make verify mirrored to CI core | full-suite local runtime not claimed |
| 04 Continuous evals | Partial (deterministic v1) | evals/check_config_evals.py + agent-evals.yml | model-based evals await budget (OQ-003) |
| 05 AI PR review | Partial | REVIEW.md policy; owner review in PR threads | managed review service not evaluated |
| 05 Approval-gate hooks | Implemented (repo-level) | production-gate.sh blocks publish w/o RELEASE_APPROVAL | branch protection identities = OQ-002 |
| 05 CI/CD | Partial | existing 15+ workflows; bands report-only added | SBOM/signing not evaluated |
| 06 Closing loop | Partial (v1 seeded) | bands.yaml + detector + weekly workflow | human triage; history accumulating |
| 06 Recurring scans | Missing | deterministic CI only | admin/spend decision |
| 06 Claude Tag | Unverified/N/A | no chat-channel evidence | adopt only if workflow exists |

Scorecard (supplementary, estimate): baseline ~55/100 pre-pilot.
