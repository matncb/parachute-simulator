from simulator.campaign import run_mission_campaign
from simulator.scenario import load_scenario


def test_campaign_aggregates_match_sample_statistics() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")
    report = run_mission_campaign(scenario, seeds_evaluated=8)

    margins = [item.structural_margin_ratio for item in report.samples]
    reliabilities = [item.reliability_index for item in report.samples]

    expected_mean_margin = sum(margins) / len(margins)
    expected_mean_reliability = sum(reliabilities) / len(reliabilities)

    assert abs(report.risk_summary.mean_structural_margin_ratio - expected_mean_margin) < 1e-9
    assert abs(report.risk_summary.mean_reliability_index - expected_mean_reliability) < 1e-9
