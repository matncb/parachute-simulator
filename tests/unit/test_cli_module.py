import json

import pytest

from simulator import cli


def test_cli_help_global(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "help",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    assert "Parachute Recovery Simulator CLI" in output
    assert "Examples:" in output


def test_cli_help_for_specific_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "help",
            "run",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    assert "Run the full simulation pipeline" in output
    assert "--scenario" in output


def test_cli_help_unknown_topic_exits(monkeypatch) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "help",
            "unknown-command",
        ],
    )
    with pytest.raises(SystemExit):
        cli.main()


def test_cli_main_run_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "run",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert "cd" in payload
    assert "loads" in payload


def test_cli_main_optimize_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "optimize",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert "feasible_candidates" in payload


def test_cli_main_pareto_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "pareto",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert "pareto_front" in payload


def test_cli_main_cfd_fsi_export_command(monkeypatch, capsys, tmp_path) -> None:
    mesh_path = tmp_path / "mesh.obj"
    exchange_path = tmp_path / "exchange.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "cfd-fsi-export",
            "--scenario",
            "scenarios/baseline.yaml",
            "--mesh-output",
            str(mesh_path),
            "--exchange-output",
            str(exchange_path),
            "--cd-model",
            "l2",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["mesh_obj_path"] == str(mesh_path)
    assert payload["exchange_json_path"] == str(exchange_path)


def test_cli_main_attitude_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "attitude",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["damping_ratio"] > 0


def test_cli_main_line_reliability_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "line-reliability",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["fatigue_damage_index"] >= 0


def test_cli_main_native_benchmark_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "native-benchmark",
            "--samples",
            "8",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["kernel_name"] == "opening_load_kernel"


def test_cli_main_native_campaign_benchmark_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "native-campaign-benchmark",
            "--samples",
            "12000",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["kernel_name"] == "campaign_propagation_kernel"
    assert payload["samples"] >= 12000


def test_cli_main_campaign_command(monkeypatch, capsys, tmp_path) -> None:
    output_path = tmp_path / "campaign_report.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "campaign",
            "--scenario",
            "scenarios/baseline.yaml",
            "--seeds",
            "8",
            "--output",
            str(output_path),
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["seeds_evaluated"] >= 8
    assert payload["risk_summary"]["sample_count"] == payload["seeds_evaluated"]
    assert output_path.exists()


def test_cli_main_high_fidelity_validate_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "high-fidelity-validate",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["cd_reference_cases"] >= 12


def test_cli_main_library_requalify_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "library-requalify",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["release_blocked"] in {True, False}


def test_cli_main_monotonic_validate_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "monotonic-validate",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert isinstance(payload["checks"], list)


def test_cli_main_drift_baseline_update_and_audit_commands(monkeypatch, capsys, tmp_path) -> None:
    baseline_path = tmp_path / "baseline.json"

    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "drift-baseline-update",
            "--output",
            str(baseline_path),
        ],
    )
    cli.main()
    first_payload = json.loads(capsys.readouterr().out)
    assert first_payload["baseline_path"] == str(baseline_path)

    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "drift-audit",
            "--baseline",
            str(baseline_path),
            "--threshold-pct",
            "8.0",
        ],
    )
    cli.main()
    second_payload = json.loads(capsys.readouterr().out)
    assert second_payload["all_passed"] in {True, False}


def test_cli_main_performance_budget_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "performance-budget",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert isinstance(payload["checks"], list)


def test_cli_main_branch_coverage_gate_command(monkeypatch, capsys, tmp_path) -> None:
    coverage_xml = tmp_path / "coverage.xml"
    coverage_xml.write_text(
        """
<coverage>
    <packages>
        <package>
            <classes>
                <class filename=\"src/simulator/physics.py\" branch-rate=\"0.91\" />
                <class filename=\"src/simulator/validation.py\" branch-rate=\"0.89\" />
                <class filename=\"src/simulator/native_kernel.py\" branch-rate=\"0.92\" />
            </classes>
        </package>
    </packages>
</coverage>
        """.strip(),
        encoding="utf-8",
    )

    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "branch-coverage-gate",
            "--coverage-xml",
            str(coverage_xml),
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["all_passed"] in {True, False}


def test_cli_main_memory_budget_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "memory-budget",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert isinstance(payload["checks"], list)


def test_cli_main_numerical_stability_validate_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "numerical-stability-validate",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert isinstance(payload["checks"], list)


def test_cli_main_determinism_validate_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "determinism-validate",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert isinstance(payload["checks"], list)


def test_cli_main_environment_fingerprint_command(monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "environment-fingerprint",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["python_version"]


def test_cli_main_release_freeze_baseline_command(monkeypatch, capsys, tmp_path) -> None:
    output_path = tmp_path / "rc_baseline.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "release-freeze-baseline",
            "--output",
            str(output_path),
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["baseline_path"] == str(output_path)


def test_cli_main_release_signoff_command(monkeypatch, capsys, tmp_path) -> None:
    baseline_path = tmp_path / "rc_baseline.json"
    output_path = tmp_path / "rc_signoff.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "parachute-simulator",
            "release-signoff",
            "--baseline",
            str(baseline_path),
            "--output",
            str(output_path),
            "--sonar-status",
            "unknown",
        ],
    )
    cli.main()
    output = capsys.readouterr().out
    payload = json.loads(output)
    assert payload["frozen_baseline_path"] == str(baseline_path)
