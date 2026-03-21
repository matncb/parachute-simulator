from __future__ import annotations

import time
import xml.etree.ElementTree as ET
from collections.abc import Callable
from pathlib import Path

from simulator.campaign import run_mission_campaign
from simulator.models import (
    BranchCoverageGateReport,
    BranchCoverageItemReport,
    CliPerformanceBudgetReport,
    CommandBudgetReport,
)
from simulator.physics import estimate_cd_sprint1, simulate_opening_load, simulate_trajectory
from simulator.scenario import load_scenario
from simulator.validation import run_high_fidelity_validation


def run_cli_performance_budget() -> CliPerformanceBudgetReport:
    scenario_path = Path(__file__).resolve().parents[2] / "scenarios" / "baseline.yaml"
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
        "src/simulator/validation.py": 80.0,
        "src/simulator/native_kernel.py": 80.0,
    }

    checks: list[BranchCoverageItemReport] = []
    for file_path, threshold_pct in thresholds.items():
        matched = None
        for class_node in classes:
            filename = class_node.attrib.get("filename", "")
            if filename == file_path:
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
