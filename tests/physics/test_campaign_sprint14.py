from simulator.campaign import run_mission_campaign
from simulator.scenario import load_scenario


def test_campaign_report_percentiles_and_bounds() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_mission_campaign(scenario, seeds_evaluated=10)

    assert report.seeds_evaluated >= 8
    assert len(report.samples) == report.seeds_evaluated
    assert report.risk_summary.sample_count == report.seeds_evaluated
    assert report.risk_summary.p95_peak_total_load_n >= report.risk_summary.p50_peak_total_load_n
    assert 0.0 <= report.risk_summary.overload_risk_probability <= 1.0
    assert 0.0 <= report.risk_summary.hard_touchdown_risk_probability <= 1.0


def test_campaign_overload_risk_increases_with_weaker_lines() -> None:
    baseline = load_scenario("scenarios/baseline.yaml")
    weak = baseline.model_copy(deep=True)
    weak.line_material.line_allowable_load_n = 550.0

    baseline_report = run_mission_campaign(baseline, seeds_evaluated=12)
    weak_report = run_mission_campaign(weak, seeds_evaluated=12)

    assert (
        weak_report.risk_summary.overload_risk_probability
        >= baseline_report.risk_summary.overload_risk_probability
    )
