import json
import subprocess
import sys


def test_cli_load_benchmark_command() -> None:
    process = subprocess.run(
        [sys.executable, "-m", "simulator.cli", "load-benchmark"],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert payload["rmse_uncalibrated"] > 0
    assert payload["rmse_calibrated"] > 0
    assert payload["rmse_calibrated"] <= payload["rmse_uncalibrated"]
