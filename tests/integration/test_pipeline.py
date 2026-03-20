from simulator.pipeline import run_pipeline
from simulator.scenario import load_scenario


def test_pipeline_generates_all_sections() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_pipeline(scenario)

    assert report.cd.cd > 0
    assert report.loads.peak_total_load_n > 0
    assert report.loads.critical_line_load_n >= report.loads.peak_line_load_n
    assert len(report.loads.line_loads_n) == scenario.parachute.line_count
    assert report.trajectory.terminal_velocity_m_s > 0
    assert report.trajectory.drift_distance_p90_m >= report.trajectory.drift_distance_m
    assert report.stability.recommended_vent_ratio >= 0
    assert report.attitude.max_swing_angle_deg > 0
    assert len(report.stability.vent_ratio_grid) == len(report.stability.stability_grid)
    assert report.optimization.seed == scenario.optimization.seed
    assert isinstance(report.optimization.pareto_front, list)


def test_primary_outputs_have_uncertainty() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_pipeline(scenario)

    assert report.cd.uncertainty_pct > 0
    assert report.loads.uncertainty_pct > 0
    assert report.trajectory.uncertainty_pct > 0
    assert report.stability.uncertainty_pct > 0
    assert report.attitude.uncertainty_pct > 0
