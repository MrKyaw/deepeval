"""Deterministic agent-configuration evals (no provider calls).

Verifies pilot config invariants: required SDLC files exist and the
control-band detector classifies known series correctly. Exit 1 on any
failure so CI gates config regressions (playbook Stage 4)."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from detect_bands import evaluate_series  # noqa: E402


def main() -> int:
    corpus = json.loads((ROOT / "evals" / "config_cases.json").read_text())
    failed = 0
    for case in corpus.get("cases") or []:
        if case["check"] == "files_exist":
            missing = [f for f in case["files"] if not (ROOT / f).exists()]
            ok = not missing
            detail = (
                "missing: " + ",".join(missing) if missing else "all present"
            )
        elif case["check"] == "detector":
            got = evaluate_series(case["series"])["tier"]
            ok = got == case["expect_tier"]
            detail = f"expected tier {case['expect_tier']} got {got}"
        else:
            ok, detail = False, "unknown check"
        failed += 0 if ok else 1
        print(f"{'PASS' if ok else 'FAIL'} {case['name']}: {detail}")
    total = len(corpus.get("cases") or [])
    print(f"CONFIG EVALS: {total - failed}/{total} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
