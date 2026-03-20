import json
import subprocess
import sys


def test_cli_campaign_command(tmp_path) -> None:
    output_path = tmp_path / "campaign.json"
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "campaign",
            "--scenario",
            "scenarios/baseline.yaml",
            "--seeds",
            "8",
            "--output",
            str(output_path),
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    payload = json.loads(process.stdout)
    assert payload["seeds_evaluated"] >= 8
    assert payload["risk_summary"]["sample_count"] == payload["seeds_evaluated"]
    assert output_path.exists()
