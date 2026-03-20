from simulator.physics import estimate_cd_sprint1, simulate_opening_load
from simulator.scenario import load_scenario


def test_more_deployment_cycles_increases_fatigue_damage() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    cd = estimate_cd_sprint1(scenario, model_preference="auto")

    low_cycle = scenario.model_copy(deep=True)
    low_cycle.line_material.deployment_cycles = 20
    low_report = simulate_opening_load(low_cycle, cd)

    high_cycle = scenario.model_copy(deep=True)
    high_cycle.line_material.deployment_cycles = 500
    high_report = simulate_opening_load(high_cycle, cd)

    assert high_report.fatigue_damage_index > low_report.fatigue_damage_index
    assert high_report.reliability_index < low_report.reliability_index


def test_kevlar_has_higher_effective_allowable_than_nylon() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    cd = estimate_cd_sprint1(scenario, model_preference="auto")

    nylon = scenario.model_copy(deep=True)
    nylon.line_material.material_name = "nylon"
    nylon_report = simulate_opening_load(nylon, cd)

    kevlar = scenario.model_copy(deep=True)
    kevlar.line_material.material_name = "kevlar"
    kevlar_report = simulate_opening_load(kevlar, cd)

    assert (
        kevlar_report.effective_line_allowable_load_n
        > nylon_report.effective_line_allowable_load_n
    )
