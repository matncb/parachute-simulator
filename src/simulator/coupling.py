from __future__ import annotations

import json
from pathlib import Path

from simulator.models import (
    CdReport,
    CfdFsiExchangeReport,
    MeshGenerationReport,
    SimulationScenario,
)


def export_cfd_fsi_exchange(
    scenario: SimulationScenario,
    cd: CdReport,
    mesh_report: MeshGenerationReport,
    output_json_path: str,
) -> CfdFsiExchangeReport:
    output_path = Path(output_json_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    warnings: list[str] = []
    if not mesh_report.quality.cfd_ready:
        warnings.append("Mesh quality is below recommended CFD threshold.")
    if cd.confidence_class == "B":
        warnings.append("Cd confidence downgraded; verify calibration domain before FSI run.")

    payload = {
        "version": "v1",
        "rocket": scenario.rocket.model_dump(),
        "parachute": scenario.parachute.model_dump(),
        "environment": {
            "altitude_m": scenario.environment.altitude_m,
            "temperature_k": scenario.environment.temperature_k,
            "air_density_kg_m3": scenario.environment.air_density_kg_m3,
            "wind_speed_m_s": scenario.environment.wind_speed_m_s,
            "wind_gust_std_m_s": scenario.environment.wind_gust_std_m_s,
        },
        "deployment": scenario.deployment.model_dump(),
        "line_material": scenario.line_material.model_dump(),
        "mesh": {
            "obj_path": mesh_report.obj_path,
            "vertex_count": mesh_report.vertex_count,
            "face_count": mesh_report.face_count,
            "quality": mesh_report.quality.model_dump(),
        },
        "aero_reference": {
            "cd": cd.cd,
            "model_level": cd.model_level,
            "reynolds_number": cd.reynolds_number,
            "uncertainty_pct": cd.uncertainty_pct,
        },
    }
    output_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    return CfdFsiExchangeReport(
        mesh_obj_path=mesh_report.obj_path,
        exchange_json_path=str(output_path),
        cd_model_level=cd.model_level,
        reference_cd=cd.cd,
        reynolds_number=cd.reynolds_number,
        line_stiffness_n_per_m=scenario.line_material.line_stiffness_n_per_m,
        line_damping_n_s_per_m=scenario.line_material.line_damping_n_s_per_m,
        inflation_time_s=scenario.deployment.inflation_time_s,
        warnings=warnings,
    )
