"""Deterministic control-band detector (Stage 6 — Maintain, v1).

Reads `bands.yaml` and evaluates observations with fixed rules only —
no model judgement in thresholds. v1 modes:
- `--series-file`: JSON list of daily values for the first zscore metric.
- `--fetch-github`: daily failure rates from this repo's Tests workflow
  runs via the GitHub API (token from GITHUB_TOKEN env, never printed).
- `--health-url`: probe once; consecutive failures tracked by the caller
  workflow via repeated invocations is out of scope for v1 — this mode
  reports a single-probe finding (tier 1 on failure).

Output is a JSON report on stdout (and `--output` file when given).
Exit code is non-zero only on configuration/usage errors, never on a
band breach — triage is a human step (see bands.yaml governance).
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
import urllib.request
from datetime import UTC, datetime, timedelta
from pathlib import Path

import yaml


def rolling_baseline(values: list[float]) -> tuple[float, float]:
    if not values:
        return 0.0, 0.0
    mean = statistics.fmean(values)
    sd = statistics.pstdev(values) if len(values) > 1 else 0.0
    return mean, sd


def classify_zscore(current: float, mean: float, sd: float) -> int:
    """0 = within 1σ, else 1/2/3 for >1/>2/>3σ (upper direction only)."""
    if current <= mean:
        return 0
    if sd == 0:
        return 3
    z = (current - mean) / sd
    if z > 3:
        return 3
    if z > 2:
        return 2
    if z > 1:
        return 1
    return 0


def evaluate_series(values: list[float], minimum_samples: int = 7) -> dict:
    if len(values) < minimum_samples + 1:
        return {"tier": 0, "action": "insufficient_samples", "sigma": 0.0}
    mean, sd = rolling_baseline(values[:-1])
    current = values[-1]
    tier = classify_zscore(current, mean, sd)
    sigma = 0.0 if sd == 0 else round((current - mean) / sd, 3)
    actions = {0: "log", 1: "log", 2: "diagnose", 3: "propose_remediation"}
    return {
        "tier": tier,
        "action": actions[tier],
        "sigma": sigma,
        "baseline_mean": round(mean, 6),
        "baseline_sigma": round(sd, 6),
        "current": current,
    }


def evaluate_consecutive(failures: int) -> dict:
    tier = (
        3
        if failures >= 3
        else 2 if failures == 2 else 1 if failures == 1 else 0
    )
    actions = {0: "log", 1: "log", 2: "diagnose", 3: "propose_remediation"}
    return {
        "tier": tier,
        "action": actions[tier],
        "consecutive_failures": failures,
    }


def daily_failure_rates(runs: list[dict], days: int = 30) -> list[float]:
    """Daily failed/(completed) ratios for the last `days` UTC days, oldest first."""
    buckets: dict[str, list[int]] = {}
    for run in runs:
        if run.get("status") != "completed":
            continue
        stamp = (run.get("run_started_at") or run.get("created_at") or "")[:10]
        if not stamp:
            continue
        total, failed = buckets.get(stamp, (0, 0))
        buckets[stamp] = (
            total + 1,
            failed
            + (1 if run.get("conclusion") not in (None, "success") else 0),
        )
    today = datetime.now(UTC).date()
    rates = []
    for offset in range(days - 1, -1, -1):
        day = (today - timedelta(days=offset)).isoformat()
        total, failed = buckets.get(day, (0, 0))
        rates.append(failed / total if total else 0.0)
    return rates


def fetch_github_series(repo: str, workflow: str, token: str) -> list[float]:
    url = (
        f"https://api.github.com/repos/{repo}/actions/workflows/{workflow}/runs"
        f"?per_page=100&status=completed"
    )
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            **({"Authorization": f"Bearer {token}"} if token else {}),
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.loads(response.read().decode())
    return daily_failure_rates(payload.get("workflow_runs") or [])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate control bands (bands.yaml)"
    )
    parser.add_argument("--config", default="bands.yaml")
    parser.add_argument(
        "--series-file",
        help="JSON list of daily values for the first zscore metric",
    )
    parser.add_argument(
        "--fetch-github",
        action="store_true",
        help="Fetch CI failure rates via GitHub API",
    )
    parser.add_argument(
        "--health-url",
        help="Probe this URL once and report a single-probe finding",
    )
    parser.add_argument(
        "--output", help="Write JSON report to this path as well as stdout"
    )
    args = parser.parse_args(argv)

    config = yaml.safe_load(Path(args.config).read_text()) or {}
    findings = []
    for metric in config.get("metrics") or []:
        name = metric.get("name")
        rules = (metric.get("detection") or {}).get("rules")
        minimum = int(
            (metric.get("baseline") or {}).get("minimum_samples") or 7
        )
        if rules == "zscore":
            if args.fetch_github:
                import os as _os

                workflow = (metric.get("source_detail") or {}).get(
                    "workflow"
                ) or "test.yml"
                series = fetch_github_series(
                    _os.environ.get("GITHUB_REPOSITORY", ""),
                    workflow,
                    _os.environ.get("GITHUB_TOKEN", ""),
                )
            elif args.series_file:
                series = [
                    float(v)
                    for v in json.loads(Path(args.series_file).read_text())
                ]
            else:
                continue
            result = evaluate_series(series, minimum_samples=minimum)
            findings.append({"metric": name, **result})
        elif rules == "consecutive_failures" and args.health_url:
            try:
                with urllib.request.urlopen(
                    args.health_url, timeout=10
                ) as response:
                    failures = 0 if response.status == 200 else 1
            except Exception:
                failures = 1
            findings.append({"metric": name, **evaluate_consecutive(failures)})
    report = {
        "generated_at": datetime.now(UTC).isoformat(),
        "findings": findings,
    }
    text = json.dumps(report, indent=2)
    print(text)
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
