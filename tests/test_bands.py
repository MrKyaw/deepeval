"""Control-band detector: deterministic tier classification (Stage 6 v1)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from datetime import UTC

from detect_bands import (  # noqa: E402
    classify_zscore,
    daily_failure_rates,
    evaluate_consecutive,
    evaluate_series,
)


def test_classify_zscore_tiers():
    assert classify_zscore(0.05, 0.05, 0.01) == 0
    assert (
        classify_zscore(0.04, 0.05, 0.01) == 0
    )  # below mean: direction upper only
    assert classify_zscore(0.065, 0.05, 0.01) == 1
    assert classify_zscore(0.075, 0.05, 0.01) == 2
    assert classify_zscore(0.09, 0.05, 0.01) == 3
    assert (
        classify_zscore(0.06, 0.05, 0.0) == 3
    )  # zero-variance baseline: any rise is anomalous


def test_evaluate_series_insufficient_and_spike():
    assert evaluate_series([0.1] * 5)["action"] == "insufficient_samples"
    series = [0.05] * 20 + [0.5]
    result = evaluate_series(series)
    assert result["tier"] == 3
    assert result["action"] == "propose_remediation"


def test_evaluate_consecutive_tiers():
    assert evaluate_consecutive(0)["tier"] == 0
    assert evaluate_consecutive(1)["tier"] == 1
    assert evaluate_consecutive(2)["action"] == "diagnose"
    assert evaluate_consecutive(5)["tier"] == 3


def test_daily_failure_rates_buckets():
    from datetime import datetime

    today = datetime.now(UTC).strftime("%Y-%m-%d")
    runs = [
        {
            "status": "completed",
            "conclusion": "success",
            "run_started_at": f"{today}T01:00:00Z",
        },
        {
            "status": "completed",
            "conclusion": "failure",
            "run_started_at": f"{today}T02:00:00Z",
        },
        {
            "status": "in_progress",
            "conclusion": None,
            "run_started_at": f"{today}T03:00:00Z",
        },
    ]
    rates = daily_failure_rates(runs, days=2)
    assert rates[-1] == 0.5
    assert len(rates) == 2
