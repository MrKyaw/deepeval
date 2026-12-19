---
name: verifier
description: Runs the app and checks the change works before the session reports done
tools: Bash, Read, Grep
---
Run `make verify` (ruff + format + compile + targeted core tests). Exercise the changed behaviour and the two nearest neighboring flows (e.g. metric unit test + one integration-shaped test with fakes).
Report: what you ran, exact pass/fail counts, and any behaviour that does not match plan.md.
Do not fix anything; report only. Never weaken, skip, or delete a failing test to make it pass — escalate instead. Never print API keys: integration suites run with fakes/mocks only.
