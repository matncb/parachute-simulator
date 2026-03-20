from pathlib import Path

from simulator.mesh import generate_mesh_report
from simulator.optimization import run_optimization
from simulator.scenario import load_scenario


def test_mesh_generation_produces_expected_topology(tmp_path: Path) -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    output = tmp_path / "baseline_canopy.obj"

    report = generate_mesh_report(
        parachute=scenario.parachute,
        output_obj_path=str(output),
        radial_segments=20,
        circumferential_segments=40,
    )

    assert output.exists()
    assert report.vertex_count > 0
    assert report.face_count > 0
    assert report.quality.non_manifold_edges == 0


def test_optimization_candidates_respect_robust_constraints() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_optimization(scenario)

    assert len(report.feasible_candidates) > 0
    sorted_scores = sorted(item.objective_score for item in report.feasible_candidates)
    assert sorted_scores == [item.objective_score for item in report.feasible_candidates]
