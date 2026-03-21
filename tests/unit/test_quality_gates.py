from types import SimpleNamespace

from simulator.quality_gates import (
    run_branch_coverage_gate,
  run_determinism_gate,
  run_environment_fingerprint_report,
    run_memory_budget_gate,
    run_numerical_stability_gate,
)


def test_branch_coverage_gate_passes_with_sufficient_branch_rate(tmp_path) -> None:
    coverage_xml = tmp_path / "coverage.xml"
    coverage_xml.write_text(
        """
<coverage>
  <packages>
    <package>
      <classes>
        <class filename=\"src/simulator/physics.py\" branch-rate=\"0.85\" />
        <class filename=\"src/simulator/validation.py\" branch-rate=\"0.81\" />
        <class filename=\"src/simulator/native_kernel.py\" branch-rate=\"0.83\" />
      </classes>
    </package>
  </packages>
</coverage>
        """.strip(),
        encoding="utf-8",
    )

    report = run_branch_coverage_gate(str(coverage_xml))
    assert report.all_passed


def test_branch_coverage_gate_fails_when_file_missing(tmp_path) -> None:
    coverage_xml = tmp_path / "coverage.xml"
    coverage_xml.write_text(
        """
<coverage>
  <packages>
    <package>
      <classes>
        <class filename=\"src/simulator/physics.py\" branch-rate=\"0.88\" />
      </classes>
    </package>
  </packages>
</coverage>
        """.strip(),
        encoding="utf-8",
    )

    report = run_branch_coverage_gate(str(coverage_xml))
    assert not report.all_passed
    assert report.warnings


def test_branch_coverage_gate_accepts_basename_paths(tmp_path) -> None:
    coverage_xml = tmp_path / "coverage.xml"
    coverage_xml.write_text(
        """
<coverage>
  <packages>
    <package>
      <classes>
        <class filename="physics.py" branch-rate="0.85" />
        <class filename="validation.py" branch-rate="0.81" />
        <class filename="native_kernel.py" branch-rate="0.83" />
      </classes>
    </package>
  </packages>
</coverage>
        """.strip(),
        encoding="utf-8",
    )

    report = run_branch_coverage_gate(str(coverage_xml))
    assert report.all_passed


def test_memory_budget_gate_has_checks() -> None:
    report = run_memory_budget_gate()
    assert isinstance(report.checks, list)
    assert len(report.checks) >= 4


def test_numerical_stability_gate_passes_extreme_envelope() -> None:
    report = run_numerical_stability_gate()
    assert report.all_passed


def test_environment_fingerprint_report_contains_core_fields() -> None:
  report = run_environment_fingerprint_report()
  assert report.python_version
  assert report.python_executable
  assert "pydantic" in report.dependencies


def test_determinism_gate_passes_with_stable_replay(monkeypatch) -> None:
  campaign_summary = SimpleNamespace(
    p95_peak_total_load_n=1200.0,
    p95_drift_distance_m=220.0,
    p95_touchdown_velocity_m_s=6.8,
    mean_reliability_index=0.97,
  )
  campaign_report = SimpleNamespace(risk_summary=campaign_summary)

  opening_report = SimpleNamespace(rmse_n=12.0, max_relative_error_pct=0.4)
  campaign_kernel_report = SimpleNamespace(rmse_n=0.8, max_relative_error_pct=0.2)

  monkeypatch.setattr(
    "simulator.quality_gates.run_mission_campaign",
    lambda scenario, seeds_evaluated=16: campaign_report,
  )
  monkeypatch.setattr(
    "simulator.quality_gates.run_native_kernel_benchmark",
    lambda samples=16, seed=2026: opening_report,
  )
  monkeypatch.setattr(
    "simulator.quality_gates.run_native_campaign_benchmark",
    lambda samples=12000, seed=2026: campaign_kernel_report,
  )

  report = run_determinism_gate()
  assert report.all_passed
  assert len(report.checks) == 3
