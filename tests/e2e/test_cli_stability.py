import json
import subprocess
import sys


def test_cli_stability_command() -> None:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "stability",
            "--scenario",
            "scenarios/baseline.yaml",
            "--cd-model",
            "auto",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert "baseline_stability_index" in payload
    assert "recommended_vent_ratio" in payload
