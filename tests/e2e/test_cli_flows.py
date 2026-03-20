import json
import subprocess
import sys


def _run_command(command: str) -> dict:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            command,
            "--scenario",
            "scenarios/baseline.yaml",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    return json.loads(process.stdout)


def test_cli_run_flow() -> None:
    payload = _run_command("run")
    assert "cd" in payload
    assert "loads" in payload
    assert "trajectory" in payload


def test_cli_cd_flow() -> None:
    payload = _run_command("cd")
    assert payload["cd"] > 0
    assert payload["uncertainty_pct"] > 0
