from simulator.models import (
    BranchCoverageGateReport,
    CliPerformanceBudgetReport,
    DeterminismGateReport,
    DriftAuditReport,
    EnvironmentFingerprintReport,
    HighFidelityValidationReport,
    MemoryBudgetGateReport,
    MonotonicValidationReport,
    NumericalStabilityGateReport,
)
from simulator.release_candidate import (
    freeze_release_candidate_baseline,
    generate_release_candidate_signoff,
)


def test_freeze_release_candidate_baseline_writes_target_file(tmp_path) -> None:
    baseline_path = tmp_path / "rc_baseline.json"
    report = freeze_release_candidate_baseline(output_path=str(baseline_path))
    assert report.baseline_path == str(baseline_path)
    assert baseline_path.exists()


def test_generate_release_candidate_signoff_passes_when_all_gates_pass(
    monkeypatch,
    tmp_path,
) -> None:
    baseline_path = tmp_path / "baseline.json"
    baseline_path.write_text(
        '{"generated_at_utc":"2026-03-20T00:00:00+00:00","metrics":{"cd_l1_rmse":0.052}}',
        encoding="utf-8",
    )
    output_path = tmp_path / "signoff.json"

    monkeypatch.setattr(
        "simulator.release_candidate.run_branch_coverage_gate",
        lambda coverage_xml_path="coverage.xml": BranchCoverageGateReport(
            coverage_xml_path=coverage_xml_path,
            checks=[],
            all_passed=True,
            warnings=[],
        ),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_high_fidelity_validation",
        lambda: HighFidelityValidationReport(
            cd_reference_cases=12,
            line_reliability_reference_cases=6,
            checks=[],
            all_passed=True,
        ),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_monotonic_trend_validation",
        lambda: MonotonicValidationReport(checks=[], all_passed=True),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_drift_audit",
        lambda baseline_path, threshold_pct=8.0: DriftAuditReport(
            baseline_path=baseline_path,
            metrics=[],
            all_passed=True,
            warnings=[],
        ),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_cli_performance_budget",
        lambda: CliPerformanceBudgetReport(checks=[], all_passed=True),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_memory_budget_gate",
        lambda: MemoryBudgetGateReport(checks=[], all_passed=True),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_numerical_stability_gate",
        lambda: NumericalStabilityGateReport(checks=[], all_passed=True),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_determinism_gate",
        lambda: DeterminismGateReport(checks=[], all_passed=True),
    )
    monkeypatch.setattr(
        "simulator.release_candidate.run_environment_fingerprint_report",
        lambda: EnvironmentFingerprintReport(
            generated_at_utc="2026-03-20T00:00:00+00:00",
            python_version="3.11.0",
            python_executable="/usr/bin/python",
            python_implementation="CPython",
            platform="Linux",
            machine="x86_64",
            container_runtime="docker",
            container_image="test-image",
            dependencies={},
        ),
    )

    report = generate_release_candidate_signoff(
        baseline_path=str(baseline_path),
        output_path=str(output_path),
        sonar_status="passed",
    )
    assert report.all_passed
    assert output_path.exists()
