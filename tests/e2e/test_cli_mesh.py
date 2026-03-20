import json
import subprocess
import sys
from pathlib import Path


def test_cli_mesh_generate_command(tmp_path: Path) -> None:
    output_obj = tmp_path / "mesh.obj"
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "simulator.cli",
            "mesh-generate",
            "--scenario",
            "scenarios/baseline.yaml",
            "--output",
            str(output_obj),
            "--radial-segments",
            "18",
            "--circum-segments",
            "36",
        ],
        check=True,
        text=True,
        capture_output=True,
    )

    payload = json.loads(process.stdout)
    assert output_obj.exists()
    assert payload["vertex_count"] > 0
    assert payload["face_count"] > 0
    assert payload["quality"]["non_manifold_edges"] == 0
