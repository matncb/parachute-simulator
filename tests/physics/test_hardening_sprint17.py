import json

from simulator.validation import (
    run_drift_audit,
    run_monotonic_trend_validation,
    write_validation_baseline,
)


def test_monotonic_trend_validation_passes() -> None:
    report = run_monotonic_trend_validation()
    assert report.all_passed
    assert len(report.checks) >= 3


def test_drift_audit_passes_with_fresh_baseline(tmp_path) -> None:
    baseline_path = tmp_path / "validation_baseline.json"
    write_validation_baseline(str(baseline_path))
    report = run_drift_audit(baseline_path=str(baseline_path), threshold_pct=8.0)
    assert report.all_passed
    assert len(report.metrics) >= 3


def test_drift_audit_detects_large_drift(tmp_path) -> None:
    baseline_path = tmp_path / "validation_baseline.json"
    write_validation_baseline(str(baseline_path))

    payload = json.loads(baseline_path.read_text(encoding="utf-8"))
    payload["metrics"]["cd_l2_rmse"] = float(payload["metrics"]["cd_l2_rmse"]) * 0.01
    baseline_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    report = run_drift_audit(baseline_path=str(baseline_path), threshold_pct=8.0)
    assert not report.all_passed
    assert any(not item.passed for item in report.metrics)
