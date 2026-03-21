from simulator.physics import (
    estimate_cd_sprint1,
    line_reliability_benchmark_rmse,
    load_cd_benchmark_cases,
    load_line_reliability_benchmark_cases,
    opening_load_benchmark_rmse,
    simulate_opening_load,
)
from simulator.scenario import load_scenario


def test_expanded_cd_reference_corpus_is_available() -> None:
    cases = load_cd_benchmark_cases()
    assert len(cases) >= 12


def test_line_reliability_reference_corpus_is_available() -> None:
    cases = load_line_reliability_benchmark_cases()
    assert len(cases) >= 6


def test_line_reliability_benchmark_rmse_within_budget() -> None:
    rmse = line_reliability_benchmark_rmse()
    assert rmse <= 0.20


def test_p0_uncertainty_budget_tightened_for_l2_and_line_reliability() -> None:
    scenario = load_scenario("scenarios/high_re_case.yaml")
    scenario.deployment.deploy_velocity_m_s = 5.0
    cd = estimate_cd_sprint1(scenario, model_preference="l2")
    loads = simulate_opening_load(scenario, cd)

    assert cd.model_level == "L2"
    assert cd.uncertainty_pct <= 6.0
    assert loads.uncertainty_pct <= 14.0


def test_calibrated_opening_rmse_remains_not_worse() -> None:
    rmse_uncalibrated = opening_load_benchmark_rmse(calibrated=False)
    rmse_calibrated = opening_load_benchmark_rmse(calibrated=True)
    assert rmse_calibrated <= rmse_uncalibrated
