from simulator.physics import cd_benchmark_rmse, estimate_cd_sprint1, load_cd_benchmark_cases
from simulator.scenario import load_scenario


def test_cd_benchmark_cases_loaded() -> None:
    cases = load_cd_benchmark_cases()
    assert len(cases) >= 8


def test_l1_rmse_not_worse_than_l0() -> None:
    rmse_l0 = cd_benchmark_rmse("l0")
    rmse_l1 = cd_benchmark_rmse("l1")
    assert rmse_l1 <= rmse_l0


def test_l2_rmse_not_worse_than_l1() -> None:
    rmse_l1 = cd_benchmark_rmse("l1")
    rmse_l2 = cd_benchmark_rmse("l2")
    assert rmse_l2 <= rmse_l1


def test_cd_model_selection_l1_forced() -> None:
    scenario = load_scenario("scenarios/high_re_case.yaml")
    scenario.deployment.deploy_velocity_m_s = 30.0

    report = estimate_cd_sprint1(scenario, model_preference="l1")
    assert report.model_level in {"L0", "L1"}
    assert report.cd > 0
