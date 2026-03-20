import json
import subprocess
import sys


def test_cli_line_reliability_command() -> None:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "line-reliability",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert payload["fatigue_damage_index"] >= 0
    assert 0 < payload["reliability_index"] <= 1
