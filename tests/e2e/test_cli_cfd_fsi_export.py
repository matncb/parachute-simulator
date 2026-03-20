import json
import subprocess
import sys
from pathlib import Path


def test_cli_cfd_fsi_export_command(tmp_path: Path) -> None:
    mesh_path = tmp_path / "canopy.obj"
    exchange_path = tmp_path / "exchange.json"

    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "cfd-fsi-export",
            "--scenario",
            "scenarios/baseline.yaml",
            "--mesh-output",
            str(mesh_path),
            "--exchange-output",
            str(exchange_path),
            "--cd-model",
            "l2",
        ],
        check=True,
        text=True,
        capture_output=True,
    )

    payload = json.loads(process.stdout)
    exchange_payload = json.loads(exchange_path.read_text(encoding="utf-8"))

    assert mesh_path.exists()
    assert exchange_path.exists()
    assert payload["mesh_obj_path"] == str(mesh_path)
    assert payload["exchange_json_path"] == str(exchange_path)
    assert exchange_payload["mesh"]["obj_path"] == str(mesh_path)
