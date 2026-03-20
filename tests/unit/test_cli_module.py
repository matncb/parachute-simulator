import json

from simulator import cli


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
