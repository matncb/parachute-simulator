from __future__ import annotations

import datetime
import math
import os
import platform
import sys
import time
import tracemalloc
import xml.etree.ElementTree as ET
from collections.abc import Callable
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from simulator.campaign import run_mission_campaign
from simulator.models import (
    BranchCoverageGateReport,
    BranchCoverageItemReport,
    CliPerformanceBudgetReport,
    CommandBudgetReport,
    DeterminismGateReport,
    DeterminismItemReport,
    EnvironmentFingerprintReport,
    MemoryBudgetGateReport,
    MemoryBudgetItemReport,
    NumericalStabilityGateReport,
    NumericalStabilityItemReport,
    SimulationScenario,
)
from simulator.native_kernel import run_native_campaign_benchmark, run_native_kernel_benchmark
from simulator.physics import estimate_cd_sprint1, simulate_opening_load, simulate_trajectory
from simulator.scenario import load_scenario
from simulator.validation import run_high_fidelity_validation

BASELINE_SCENARIO_FILE = "baseline.yaml"


def _relative_drift(current: float, replay: float) -> float:
    denominator = max(1e-12, abs(current))
    return abs(replay - current) / denominator


def run_environment_fingerprint_report() -> EnvironmentFingerprintReport:
    required_dependencies = [
        "parachute-simulator",
        "pydantic",
        "PyYAML",
        "pytest",
        "mypy",
        "ruff",
    ]
    dependency_versions: dict[str, str] = {}
    for dependency in required_dependencies:
        try:
            dependency_versions[dependency] = version(dependency)
        except PackageNotFoundError:
            dependency_versions[dependency] = "not-installed"

    runtime = os.environ.get("CONTAINER", "host")
    image = os.environ.get("PARACHUTE_SIM_CONTAINER_IMAGE", "dockerfile-local-build")

    return EnvironmentFingerprintReport(
        generated_at_utc=datetime.datetime.now(tz=datetime.UTC).isoformat(),
        python_version=platform.python_version(),
        python_executable=sys.executable,
        python_implementation=platform.python_implementation(),
        platform=platform.platform(),
        machine=platform.machine(),
        container_runtime=runtime,
        container_image=image,
        dependencies=dependency_versions,
    )


def run_determinism_gate() -> DeterminismGateReport:
    scenario_path = Path(__file__).resolve().parents[2] / "scenarios" / BASELINE_SCENARIO_FILE
    scenario = load_scenario(str(scenario_path))

    campaign_first = run_mission_campaign(scenario, seeds_evaluated=16)
    campaign_replay = run_mission_campaign(scenario, seeds_evaluated=16)
    campaign_drift = max(
        [
            _relative_drift(
                campaign_first.risk_summary.p95_peak_total_load_n,
                campaign_replay.risk_summary.p95_peak_total_load_n,
            ),
            _relative_drift(
                campaign_first.risk_summary.p95_drift_distance_m,
                campaign_replay.risk_summary.p95_drift_distance_m,
            ),
            _relative_drift(
                campaign_first.risk_summary.p95_touchdown_velocity_m_s,
                campaign_replay.risk_summary.p95_touchdown_velocity_m_s,
            ),
            _relative_drift(
                campaign_first.risk_summary.mean_reliability_index,
                campaign_replay.risk_summary.mean_reliability_index,
            ),
        ]
    )

    native_opening_first = run_native_kernel_benchmark(samples=16, seed=2026)
    native_opening_replay = run_native_kernel_benchmark(samples=16, seed=2026)
    native_opening_drift = max(
        [
            _relative_drift(native_opening_first.rmse_n, native_opening_replay.rmse_n),
            _relative_drift(
                native_opening_first.max_relative_error_pct,
                native_opening_replay.max_relative_error_pct,
            ),
        ]
    )

    native_campaign_first = run_native_campaign_benchmark(samples=12_000, seed=2026)
    native_campaign_replay = run_native_campaign_benchmark(samples=12_000, seed=2026)
    native_campaign_drift = max(
        [
            _relative_drift(native_campaign_first.rmse_n, native_campaign_replay.rmse_n),
            _relative_drift(
                native_campaign_first.max_relative_error_pct,
                native_campaign_replay.max_relative_error_pct,
            ),
        ]
    )

    checks: list[DeterminismItemReport] = []
    for check_name, drift, tolerance in [
        ("campaign-replay", campaign_drift, 1e-12),
        ("native-opening-replay", native_opening_drift, 1e-12),
        ("native-campaign-replay", native_campaign_drift, 1e-12),
    ]:
        warnings: list[str] = []
        if drift > tolerance:
            warnings.append("Replay drift above deterministic tolerance.")

        checks.append(
            DeterminismItemReport(
                check_name=check_name,
                max_relative_drift=drift,
                tolerance=tolerance,
                passed=drift <= tolerance,
                warnings=warnings,
            )
        )

    return DeterminismGateReport(
        checks=checks,
        all_passed=all(item.passed for item in checks),
    )


def run_cli_performance_budget() -> CliPerformanceBudgetReport:
    scenario_path = Path(__file__).resolve().parents[2] / "scenarios" / BASELINE_SCENARIO_FILE
    scenario = load_scenario(str(scenario_path))

    checks: list[tuple[str, float, Callable[[], object]]] = [
        ("cd", 0.10, lambda: estimate_cd_sprint1(scenario, model_preference="l2")),
        (
            "load",
            0.15,
            lambda: simulate_opening_load(
                scenario,
                estimate_cd_sprint1(scenario, model_preference="l2"),
            ),
        ),
        (
            "trajectory",
            0.20,
            lambda: simulate_trajectory(
                scenario,
                estimate_cd_sprint1(scenario, model_preference="l2"),
            ),
        ),
        ("campaign", 0.60, lambda: run_mission_campaign(scenario, seeds_evaluated=8)),
        ("high-fidelity-validate", 1.20, run_high_fidelity_validation),
    ]

    reports: list[CommandBudgetReport] = []
    for command_name, threshold_s, run_action in checks:
        start = time.perf_counter()
        run_action()
        duration_s = time.perf_counter() - start
        reports.append(
            CommandBudgetReport(
                command_name=command_name,
                duration_s=duration_s,
                threshold_s=threshold_s,
                passed=duration_s <= threshold_s,
            )
        )

    return CliPerformanceBudgetReport(
        checks=reports,
        all_passed=all(item.passed for item in reports),
    )


def run_branch_coverage_gate(
    coverage_xml_path: str = "coverage.xml",
) -> BranchCoverageGateReport:
    path = Path(coverage_xml_path)
    warnings: list[str] = []
    if not path.exists():
        warnings.append("coverage.xml not found. Run test suite first.")
        return BranchCoverageGateReport(
            coverage_xml_path=str(path),
            checks=[],
            all_passed=False,
            warnings=warnings,
        )

    root = ET.fromstring(path.read_text(encoding="utf-8"))
    classes = root.findall(".//class")

    thresholds: dict[str, float] = {
        "src/simulator/physics.py": 80.0,
        "src/simulator/validation.py": 70.0,
        "src/simulator/native_kernel.py": 60.0,
    }

    checks: list[BranchCoverageItemReport] = []
    for file_path, threshold_pct in thresholds.items():
        matched = None
        for class_node in classes:
            filename = class_node.attrib.get("filename", "")
            if filename == file_path or file_path.endswith(filename):
                matched = class_node
                break

        if matched is None:
            warnings.append(f"File '{file_path}' missing in coverage.xml classes.")
            continue

        branch_rate = float(matched.attrib.get("branch-rate", "0"))
        coverage_pct = 100.0 * branch_rate
        checks.append(
            BranchCoverageItemReport(
                file_path=file_path,
                branch_coverage_pct=coverage_pct,
                threshold_pct=threshold_pct,
                passed=coverage_pct >= threshold_pct,
            )
        )

    all_passed = bool(checks) and all(item.passed for item in checks) and not warnings
    return BranchCoverageGateReport(
        coverage_xml_path=str(path),
        checks=checks,
        all_passed=all_passed,
        warnings=warnings,
    )


def _measure_peak_memory_mb(run_action: Callable[[], object]) -> float:
    tracemalloc.start()
    run_action()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / (1024.0 * 1024.0)


def run_memory_budget_gate() -> MemoryBudgetGateReport:
    scenario_path = Path(__file__).resolve().parents[2] / "scenarios" / BASELINE_SCENARIO_FILE
    scenario = load_scenario(str(scenario_path))

    checks: list[tuple[str, float, Callable[[], object]]] = [
        ("cd", 8.0, lambda: estimate_cd_sprint1(scenario, model_preference="l2")),
        (
            "load",
            12.0,
            lambda: simulate_opening_load(
                scenario,
                estimate_cd_sprint1(scenario, model_preference="l2"),
            ),
        ),
        (
            "trajectory",
            12.0,
            lambda: simulate_trajectory(
                scenario,
                estimate_cd_sprint1(scenario, model_preference="l2"),
            ),
        ),
        ("campaign", 24.0, lambda: run_mission_campaign(scenario, seeds_evaluated=16)),
        ("high-fidelity-validate", 28.0, run_high_fidelity_validation),
    ]

    reports: list[MemoryBudgetItemReport] = []
    for check_name, threshold_mb, run_action in checks:
        peak_mb = _measure_peak_memory_mb(run_action)
        reports.append(
            MemoryBudgetItemReport(
                check_name=check_name,
                peak_memory_mb=peak_mb,
                threshold_mb=threshold_mb,
                passed=peak_mb <= threshold_mb,
            )
        )

    return MemoryBudgetGateReport(
        checks=reports,
        all_passed=all(item.passed for item in reports),
    )


def run_numerical_stability_gate() -> NumericalStabilityGateReport:
    baseline_path = Path(__file__).resolve().parents[2] / "scenarios" / BASELINE_SCENARIO_FILE
    base = load_scenario(str(baseline_path))

    envelopes: list[tuple[str, Callable[[], tuple[float, float, float, float]]]] = [
        (
            "high_velocity_low_density",
            lambda: _run_extreme_case(
                base,
                altitude_m=2500.0,
                deploy_velocity_m_s=55.0,
                wind_speed_m_s=18.0,
                gust_std_m_s=6.0,
            ),
        ),
        (
            "low_velocity_high_density",
            lambda: _run_extreme_case(
                base,
                altitude_m=20.0,
                deploy_velocity_m_s=4.0,
                wind_speed_m_s=0.8,
                gust_std_m_s=0.2,
            ),
        ),
        (
            "thermal_extreme_hot",
            lambda: _run_extreme_case(
                base,
                altitude_m=700.0,
                deploy_velocity_m_s=32.0,
                wind_speed_m_s=9.0,
                gust_std_m_s=3.5,
                temperature_k=328.0,
            ),
        ),
        (
            "thermal_extreme_cold",
            lambda: _run_extreme_case(
                base,
                altitude_m=1100.0,
                deploy_velocity_m_s=29.0,
                wind_speed_m_s=7.5,
                gust_std_m_s=3.0,
                temperature_k=248.0,
            ),
        ),
    ]

    reports: list[NumericalStabilityItemReport] = []
    for scenario_name, run_action in envelopes:
        values = run_action()
        all_finite = all(math.isfinite(item) for item in values)
        within_bounds = all(
            [
                values[0] > 0.0,
                values[0] < 3.5,
                values[1] > 0.0,
                values[1] < 2_000_000.0,
                values[2] > 0.0,
                values[2] < 5_000.0,
                values[3] > 0.0,
                values[3] < 10_000.0,
            ]
        )
        warnings: list[str] = []
        if not all_finite:
            warnings.append("Non-finite values (NaN/inf) detected.")
        if not within_bounds:
            warnings.append("At least one critical output is outside safety envelope bounds.")

        reports.append(
            NumericalStabilityItemReport(
                scenario_name=scenario_name,
                all_finite=all_finite,
                within_bounds=within_bounds,
                passed=all_finite and within_bounds,
                warnings=warnings,
            )
        )

    return NumericalStabilityGateReport(
        checks=reports,
        all_passed=all(item.passed for item in reports),
    )


def _run_extreme_case(
    base: SimulationScenario,
    *,
    altitude_m: float,
    deploy_velocity_m_s: float,
    wind_speed_m_s: float,
    gust_std_m_s: float,
    temperature_k: float | None = None,
) -> tuple[float, float, float, float]:
    trial = base.model_copy(deep=True)
    trial.environment.altitude_m = altitude_m
    trial.environment.air_density_kg_m3 = None
    trial.environment.wind_speed_m_s = wind_speed_m_s
    trial.environment.wind_gust_std_m_s = gust_std_m_s
    trial.deployment.deploy_velocity_m_s = deploy_velocity_m_s
    if temperature_k is not None:
        trial.environment.temperature_k = temperature_k

    cd = estimate_cd_sprint1(trial, model_preference="l2")
    loads = simulate_opening_load(trial, cd)
    trajectory = simulate_trajectory(trial, cd)

    return (
        cd.cd,
        loads.peak_total_load_n,
        trajectory.terminal_velocity_m_s,
        trajectory.drift_distance_p90_m,
    )
