import time

from simulator.pipeline import run_pipeline
from simulator.scenario import load_scenario


def test_baseline_runtime_under_budget() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    start = time.perf_counter()
    run_pipeline(scenario)
    duration = time.perf_counter() - start
    assert duration < 1.0
