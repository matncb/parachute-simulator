import json
import subprocess
import sys


def test_cli_pareto_command() -> None:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "pareto",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert "pareto_front" in payload
    assert isinstance(payload["pareto_front"], list)
