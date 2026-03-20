from simulator.physics import estimate_cd_sprint1, simulate_opening_load
from simulator.scenario import load_scenario


def test_line_distribution_respects_count() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    cd = estimate_cd_sprint1(scenario, model_preference="auto")
    loads = simulate_opening_load(scenario, cd)

    assert len(loads.line_loads_n) == scenario.parachute.line_count
    assert abs(sum(loads.line_loads_n) - loads.peak_total_load_n) < 1e-6
    assert loads.opening_impulse_n_s > 0
    assert loads.opening_shock_index > 0
    assert loads.fatigue_damage_index >= 0
    assert 0 < loads.reliability_index <= 1
    assert loads.effective_line_allowable_load_n > 0


def test_higher_velocity_increases_peak_load() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")

    low = scenario.model_copy(deep=True)
    low.deployment.deploy_velocity_m_s = 20.0
    low_cd = estimate_cd_sprint1(low, model_preference="auto")
    low_load = simulate_opening_load(low, low_cd)

    high = scenario.model_copy(deep=True)
    high.deployment.deploy_velocity_m_s = 35.0
    high_cd = estimate_cd_sprint1(high, model_preference="auto")
    high_load = simulate_opening_load(high, high_cd)

    assert high_load.peak_total_load_n > low_load.peak_total_load_n


def test_structural_margin_warning_when_overload() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    scenario.line_material.line_allowable_load_n = 50.0

    cd = estimate_cd_sprint1(scenario, model_preference="auto")
    loads = simulate_opening_load(scenario, cd)

    assert loads.structural_margin_ratio < 1.0
    assert any("overload risk" in warning for warning in loads.warnings)
