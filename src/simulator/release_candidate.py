from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

from simulator.models import (
    GoNoGoItemReport,
    ReleaseCandidateSignoffReport,
    ValidationBaselineReport,
)
from simulator.quality_gates import (
    run_branch_coverage_gate,
    run_cli_performance_budget,
    run_determinism_gate,
    run_environment_fingerprint_report,
    run_memory_budget_gate,
    run_numerical_stability_gate,
)
from simulator.validation import (
    run_drift_audit,
    run_high_fidelity_validation,
    run_monotonic_trend_validation,
    write_validation_baseline,
)

RC_BASELINE_PATH = Path("data/release_candidate_validation_baseline.json")
RC_SIGNOFF_PATH = Path("data/release_candidate_signoff.json")


def freeze_release_candidate_baseline(output_path: str | None = None) -> ValidationBaselineReport:
    target_path = str(Path(output_path)) if output_path else str(RC_BASELINE_PATH)
    return write_validation_baseline(output_path=target_path)


def _sonar_gate_passed(sonar_status: Literal["passed", "failed", "unknown"]) -> bool:
    return sonar_status == "passed"


def generate_release_candidate_signoff(
    *,
    baseline_path: str | None = None,
    output_path: str | None = None,
    sonar_status: Literal["passed", "failed", "unknown"] = "unknown",
) -> ReleaseCandidateSignoffReport:
    frozen_baseline = Path(baseline_path) if baseline_path else RC_BASELINE_PATH
    signoff_output = Path(output_path) if output_path else RC_SIGNOFF_PATH

    if not frozen_baseline.exists():
        freeze_release_candidate_baseline(str(frozen_baseline))

    branch_coverage = run_branch_coverage_gate("coverage.xml")
    high_fidelity = run_high_fidelity_validation()
    monotonic = run_monotonic_trend_validation()
    drift = run_drift_audit(baseline_path=str(frozen_baseline), threshold_pct=8.0)
    cli_performance = run_cli_performance_budget()
    memory_budget = run_memory_budget_gate()
    numerical_stability = run_numerical_stability_gate()
    determinism = run_determinism_gate()
    environment = run_environment_fingerprint_report()

    quality_gate_passed = branch_coverage.all_passed
    sonar_gate_passed = _sonar_gate_passed(sonar_status)
    physics_gate_passed = all(
        [
            high_fidelity.all_passed,
            monotonic.all_passed,
            drift.all_passed,
            numerical_stability.all_passed,
        ]
    )
    performance_gate_passed = cli_performance.all_passed and memory_budget.all_passed
    reproducibility_gate_passed = determinism.all_passed

    checklist = [
        GoNoGoItemReport(
            item_name="quality-branch-coverage",
            passed=quality_gate_passed,
            details="Branch coverage gate must pass for critical modules.",
        ),
        GoNoGoItemReport(
            item_name="sonar-quality-gate",
            passed=sonar_gate_passed,
            details="Sonar quality gate must be PASSED in release pipeline.",
        ),
        GoNoGoItemReport(
            item_name="physics-validation-suite",
            passed=physics_gate_passed,
            details=(
                "High-fidelity, monotonic trend, drift audit and "
                "numerical stability must pass."
            ),
        ),
        GoNoGoItemReport(
            item_name="performance-resource-suite",
            passed=performance_gate_passed,
            details="CLI runtime budgets and memory budgets must pass.",
        ),
        GoNoGoItemReport(
            item_name="reproducibility-determinism",
            passed=reproducibility_gate_passed,
            details="Deterministic replay checks must pass.",
        ),
    ]

    warnings: list[str] = []
    if sonar_status == "unknown":
        warnings.append(
            "Sonar status unknown: run docker-sonar-scan and call "
            "release-signoff with --sonar-status passed."
        )

    all_passed = all(item.passed for item in checklist)

    report = ReleaseCandidateSignoffReport(
        generated_at_utc=datetime.now(UTC).isoformat(),
        frozen_baseline_path=str(frozen_baseline),
        output_path=str(signoff_output),
        quality_gate_passed=quality_gate_passed,
        sonar_gate_passed=sonar_gate_passed,
        physics_gate_passed=physics_gate_passed,
        performance_gate_passed=performance_gate_passed,
        reproducibility_gate_passed=reproducibility_gate_passed,
        all_passed=all_passed,
        checklist=checklist,
        branch_coverage=branch_coverage,
        high_fidelity_validation=high_fidelity,
        monotonic_validation=monotonic,
        drift_audit=drift,
        cli_performance=cli_performance,
        memory_budget=memory_budget,
        numerical_stability=numerical_stability,
        determinism=determinism,
        environment_fingerprint=environment,
        warnings=warnings,
    )

    signoff_output.parent.mkdir(parents=True, exist_ok=True)
    signoff_output.write_text(json.dumps(report.model_dump(), indent=2), encoding="utf-8")

    return report
