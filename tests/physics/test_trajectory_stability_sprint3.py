from simulator.physics import analyze_stability, estimate_cd_sprint1, simulate_trajectory
from simulator.scenario import load_scenario


def test_wind_uncertainty_increases_drift_p90() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    cd = estimate_cd_sprint1(scenario, model_preference="auto")
    report = simulate_trajectory(scenario, cd)

    assert report.drift_distance_p90_m >= report.drift_distance_m


def test_stability_reduces_with_higher_vent_ratio() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")

    low_vent = scenario.model_copy(deep=True)
    low_vent.parachute.vent_ratio = 0.04
    low_stability = analyze_stability(low_vent).baseline_stability_index

    high_vent = scenario.model_copy(deep=True)
    high_vent.parachute.vent_ratio = 0.24
    high_stability = analyze_stability(high_vent).baseline_stability_index

    assert high_stability < low_stability


def test_stability_grid_shape() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = analyze_stability(scenario)

    assert len(report.vent_ratio_grid) == len(report.stability_grid)
    assert report.min_stability_index <= report.baseline_stability_index
    assert report.baseline_stability_index <= report.max_stability_index
