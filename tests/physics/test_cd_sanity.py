from simulator.physics import estimate_cd
from simulator.scenario import load_scenario


def test_cd_reduces_with_larger_vent_ratio() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")

    scenario_low_vent = scenario.model_copy(deep=True)
    scenario_low_vent.parachute.vent_ratio = 0.05
    cd_low = estimate_cd(scenario_low_vent)

    scenario_high_vent = scenario.model_copy(deep=True)
    scenario_high_vent.parachute.vent_ratio = 0.25
    cd_high = estimate_cd(scenario_high_vent)

    assert cd_high.cd < cd_low.cd


def test_cd_contains_uncertainty_metadata() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = estimate_cd(scenario)

    assert report.uncertainty_pct > 0
    assert report.confidence_class in {"A", "B"}
