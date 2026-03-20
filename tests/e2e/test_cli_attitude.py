import json
import subprocess
import sys


def test_cli_attitude_command() -> None:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "attitude",
            "--scenario",
            "scenarios/baseline.yaml",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert payload["damping_ratio"] > 0
    assert payload["max_swing_angle_deg"] > 0
