import json
import subprocess
import sys


def test_cli_cd_benchmark_command() -> None:
    process = subprocess.run(
        [sys.executable, "-m", "simulator.cli", "cd-benchmark"],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert payload["rmse_l0"] > 0
    assert payload["rmse_l1"] > 0
    assert payload["rmse_l1"] <= payload["rmse_l0"]
    assert payload["rmse_l2"] > 0
    assert payload["rmse_l2"] <= payload["rmse_l1"]
