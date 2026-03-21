from simulator.quality_gates import run_branch_coverage_gate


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
