from simulator.optimization import run_optimization
from simulator.scenario import load_scenario


def _dominates(a: dict[str, float], b: dict[str, float]) -> bool:
    no_worse = (
        a["critical_line_load_n"] <= b["critical_line_load_n"]
        and a["touchdown_velocity_p95_m_s"] <= b["touchdown_velocity_p95_m_s"]
        and a["drift_distance_p90_m"] <= b["drift_distance_p90_m"]
    )
    strictly_better = (
        a["critical_line_load_n"] < b["critical_line_load_n"]
        or a["touchdown_velocity_p95_m_s"] < b["touchdown_velocity_p95_m_s"]
        or a["drift_distance_p90_m"] < b["drift_distance_p90_m"]
    )
    return no_worse and strictly_better


def test_pareto_front_is_not_dominated() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_optimization(scenario)
    front = [item.model_dump() for item in report.pareto_front]

    assert len(front) > 0

    for idx, candidate in enumerate(front):
        for jdx, other in enumerate(front):
            if idx == jdx:
                continue
            assert not _dominates(other, candidate)


def test_pareto_output_is_bounded() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_optimization(scenario)

    assert len(report.pareto_front) <= 12
