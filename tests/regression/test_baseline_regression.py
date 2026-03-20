from simulator.pipeline import run_pipeline
from simulator.scenario import load_scenario


def test_baseline_regression_ranges() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_pipeline(scenario)

    assert 0.8 <= report.cd.cd <= 2.0
    assert 3.0 <= report.trajectory.terminal_velocity_m_s <= 25.0
    assert report.loads.peak_line_load_n < report.loads.peak_total_load_n
