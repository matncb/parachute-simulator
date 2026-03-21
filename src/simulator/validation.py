from __future__ import annotations

import json
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path

from simulator.models import (
    DriftAuditReport,
    DriftMetricReport,
    HighFidelityValidationReport,
    LibraryQualificationReport,
    MonotonicValidationReport,
    SimulationScenario,
    ValidationBaselineReport,
    ValidationCheckReport,
)
from simulator.physics import (
    cd_benchmark_rmse,
    estimate_cd_sprint1,
    line_reliability_benchmark_rmse,
    load_cd_benchmark_cases,
    load_line_reliability_benchmark_cases,
    opening_load_benchmark_rmse,
    simulate_opening_load,
    simulate_trajectory,
)
from simulator.scenario import load_scenario


def _default_baseline_path() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "validation_baseline.json"


def _check_le(name: str, measured: float, threshold: float) -> ValidationCheckReport:
    return ValidationCheckReport(
        name=name,
        measured_value=measured,
        threshold_value=threshold,
        comparator="le",
        passed=measured <= threshold,
    )


def _check_ge(name: str, measured: float, threshold: float) -> ValidationCheckReport:
    return ValidationCheckReport(
        name=name,
        measured_value=measured,
        threshold_value=threshold,
        comparator="ge",
        passed=measured >= threshold,
    )


def run_high_fidelity_validation() -> HighFidelityValidationReport:
    cd_cases = load_cd_benchmark_cases()
    line_cases = load_line_reliability_benchmark_cases()

    rmse_l1 = cd_benchmark_rmse("l1")
    rmse_l2 = cd_benchmark_rmse("l2")
    opening_uncalibrated = opening_load_benchmark_rmse(calibrated=False)
    opening_calibrated = opening_load_benchmark_rmse(calibrated=True)
    line_reliability_rmse = line_reliability_benchmark_rmse()

    checks = [
        _check_ge("cd_reference_case_count", float(len(cd_cases)), 12.0),
        _check_ge("line_reliability_reference_case_count", float(len(line_cases)), 6.0),
        _check_le("cd_l2_rmse", rmse_l2, rmse_l1),
        _check_le("opening_calibrated_rmse", opening_calibrated, opening_uncalibrated),
        _check_le("line_reliability_rmse", line_reliability_rmse, 0.20),
    ]

    all_passed = all(item.passed for item in checks)

    return HighFidelityValidationReport(
        cd_reference_cases=len(cd_cases),
        line_reliability_reference_cases=len(line_cases),
        checks=checks,
        all_passed=all_passed,
    )


def _collect_validation_metrics() -> dict[str, float]:
    rmse_l1 = cd_benchmark_rmse("l1")
    rmse_l2 = cd_benchmark_rmse("l2")
    opening_uncalibrated = opening_load_benchmark_rmse(calibrated=False)
    opening_calibrated = opening_load_benchmark_rmse(calibrated=True)
    line_rmse = line_reliability_benchmark_rmse()
    return {
        "cd_l1_rmse": rmse_l1,
        "cd_l2_rmse": rmse_l2,
        "opening_uncalibrated_rmse": opening_uncalibrated,
        "opening_calibrated_rmse": opening_calibrated,
        "line_reliability_rmse": line_rmse,
    }


def _validation_reference_scenario() -> SimulationScenario:
    scenario_path = Path(__file__).resolve().parents[2] / "scenarios" / "baseline.yaml"
    scenario = load_scenario(str(scenario_path))
    scenario.line_material.deployment_cycles = 100
    return scenario


def _count_monotonic_violations(values: list[float], *, non_decreasing: bool) -> int:
    violations = 0
    for previous, current in zip(values, values[1:], strict=False):
        if non_decreasing and current < previous:
            violations += 1
        if not non_decreasing and current > previous:
            violations += 1
    return violations


def run_monotonic_trend_validation() -> MonotonicValidationReport:
    scenario = _validation_reference_scenario()

    velocities = [14.0, 20.0, 26.0, 32.0]
    peak_loads: list[float] = []
    for velocity in velocities:
        trial = scenario.model_copy(deep=True)
        trial.deployment.deploy_velocity_m_s = velocity
        cd = estimate_cd_sprint1(trial, model_preference="l2")
        peak_loads.append(simulate_opening_load(trial, cd).peak_total_load_n)

    cycles = [20, 80, 250, 600]
    reliabilities: list[float] = []
    for cycle_count in cycles:
        trial = scenario.model_copy(deep=True)
        trial.line_material.deployment_cycles = cycle_count
        cd = estimate_cd_sprint1(trial, model_preference="l2")
        reliabilities.append(simulate_opening_load(trial, cd).reliability_index)

    winds = [2.0, 4.0, 7.0, 10.0]
    drifts: list[float] = []
    for wind_speed in winds:
        trial = scenario.model_copy(deep=True)
        trial.environment.wind_speed_m_s = wind_speed
        cd = estimate_cd_sprint1(trial, model_preference="l2")
        drifts.append(simulate_trajectory(trial, cd).drift_distance_p90_m)

    checks = [
        _check_le(
            "peak_load_non_decreasing_with_velocity_violations",
            float(_count_monotonic_violations(peak_loads, non_decreasing=True)),
            0.0,
        ),
        _check_le(
            "reliability_non_increasing_with_cycles_violations",
            float(_count_monotonic_violations(reliabilities, non_decreasing=False)),
            0.0,
        ),
        _check_le(
            "drift_non_decreasing_with_wind_violations",
            float(_count_monotonic_violations(drifts, non_decreasing=True)),
            0.0,
        ),
    ]

    return MonotonicValidationReport(
        checks=checks,
        all_passed=all(item.passed for item in checks),
    )


def write_validation_baseline(output_path: str | None = None) -> ValidationBaselineReport:
    path = Path(output_path) if output_path else _default_baseline_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    metrics = _collect_validation_metrics()

    payload = {
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "metrics": metrics,
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    return ValidationBaselineReport(
        baseline_path=str(path),
        metrics=metrics,
    )


def run_drift_audit(
    baseline_path: str | None = None,
    threshold_pct: float = 8.0,
) -> DriftAuditReport:
    path = Path(baseline_path) if baseline_path else _default_baseline_path()
    warnings: list[str] = []

    if not path.exists():
        warnings.append("Validation baseline file not found.")
        return DriftAuditReport(
            baseline_path=str(path),
            metrics=[],
            all_passed=False,
            warnings=warnings,
        )

    baseline_payload = json.loads(path.read_text(encoding="utf-8"))
    baseline_metrics = dict(baseline_payload.get("metrics", {}))
    current_metrics = _collect_validation_metrics()

    metric_reports: list[DriftMetricReport] = []
    for name, baseline_value_raw in baseline_metrics.items():
        if name not in current_metrics:
            warnings.append(f"Metric '{name}' missing in current validation output.")
            continue

        baseline_value = float(baseline_value_raw)
        current_value = float(current_metrics[name])
        absolute_drift_pct = 100.0 * abs(current_value - baseline_value)
        absolute_drift_pct /= max(1e-9, abs(baseline_value))
        metric_reports.append(
            DriftMetricReport(
                name=name,
                baseline_value=baseline_value,
                current_value=current_value,
                absolute_drift_pct=absolute_drift_pct,
                threshold_pct=threshold_pct,
                passed=absolute_drift_pct <= threshold_pct,
            )
        )

    all_passed = (
        bool(metric_reports)
        and all(item.passed for item in metric_reports)
        and not warnings
    )
    return DriftAuditReport(
        baseline_path=str(path),
        metrics=metric_reports,
        all_passed=all_passed,
        warnings=warnings,
    )


def run_library_requalification() -> LibraryQualificationReport:
    validation = run_high_fidelity_validation()
    monotonic = run_monotonic_trend_validation()
    drift = run_drift_audit()

    libs = {
        "pydantic": version("pydantic"),
        "PyYAML": version("PyYAML"),
    }

    warnings: list[str] = []
    if not validation.all_passed:
        warnings.append(
            "Validation checks failed; scientific library qualification blocked."
        )
    if not monotonic.all_passed:
        warnings.append(
            "Monotonic trend validation failed; scientific library qualification blocked."
        )
    if not drift.all_passed:
        warnings.append("Drift audit failed; scientific library qualification blocked.")

    return LibraryQualificationReport(
        generated_at_utc=datetime.now(UTC).isoformat(),
        libraries=libs,
        validation=validation,
        release_blocked=bool(warnings),
        warnings=warnings,
    )
