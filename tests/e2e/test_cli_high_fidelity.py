import json
import subprocess
import sys


def test_cli_high_fidelity_validate_command() -> None:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "high-fidelity-validate",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert payload["cd_reference_cases"] >= 12
    assert payload["line_reliability_reference_cases"] >= 6
    assert isinstance(payload["checks"], list)


def test_cli_library_requalify_command() -> None:
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "library-requalify",
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert "pydantic" in payload["libraries"]
    assert "PyYAML" in payload["libraries"]
    assert "validation" in payload
