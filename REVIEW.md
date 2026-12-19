# Review instructions

Review every PR in three passes; tag each finding with its pass.

## Passes
- **Bugs**: logic errors, broken edge cases, subtle regressions, metric-contract violations (deterministic metric gaining a hidden model call).
- **Security**: injection, credential leakage (keys in code/logs/fixtures), PII in traces, unsafe deserialization.
- **Compliance**: the change matches `intent.md` → `spec.md` → `plan.md` requirement IDs, preserves public APIs/compatibility, and includes the tests its plan promised.

## What "Important" means here
Reserve Important for findings that would break behaviour, leak data, breach a policy, or leave a mandatory gate unverifiable. Style and naming are nits.

## Cap the nits
Report at most five nits per review; summarise the rest as a count.

## Do not report
Generated files (`graphify-out/`, compiled registries/templates, `poetry.lock` churn from declared changes), and anything CI already enforces (ruff/black, pytest suites, typescript checks).

## Human gate
Findings advise; they do not approve. Merges/releases require maintainer approval recorded in the PR (merge or explicit approval comment), per `intent.md` SEC-004. The author of a change never records its release approval. Fork PRs: upstream maintainer review is the gate; do not bypass required checks.
