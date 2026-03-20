import json
import subprocess
import sys


def test_cli_native_benchmark_command() -> None:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "native-benchmark",
            "--samples",
            "8",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert payload["kernel_name"] == "opening_load_kernel"
    assert payload["samples"] >= 8
