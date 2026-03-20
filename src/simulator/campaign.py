from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Literal

from simulator.models import (
    CampaignSampleReport,
    MissionCampaignReport,
    MissionRiskSummaryReport,
    SimulationScenario,
)
from simulator.physics import estimate_cd_sprint1, simulate_opening_load, simulate_trajectory


def _quantile(values: list[float], percentile: float) -> float:
    if not values:
        return 0.0
    sorted_values = sorted(values)
    index = int(percentile * (len(sorted_values) - 1))
    return sorted_values[index]


def run_mission_campaign(
    scenario: SimulationScenario,
    seeds_evaluated: int = 16,
    output_json_path: str | None = None,
) -> MissionCampaignReport:
    run_count = max(8, seeds_evaluated)
    baseline_seed = scenario.optimization.seed
    samples: list[CampaignSampleReport] = []

    for offset in range(run_count):
        seed = baseline_seed + offset
        rng = random.Random(seed)

        trial = scenario.model_copy(deep=True)
        trial.optimization.seed = seed

        wind_factor = 1.0 + rng.uniform(-0.12, 0.15)
        gust_factor = 1.0 + rng.uniform(-0.18, 0.22)
        velocity_factor = 1.0 + rng.uniform(-0.09, 0.11)

        trial.environment.wind_speed_m_s = max(0.0, trial.environment.wind_speed_m_s * wind_factor)
        trial.environment.wind_gust_std_m_s = max(
            0.0,
            trial.environment.wind_gust_std_m_s * gust_factor,
        )
        trial.deployment.deploy_velocity_m_s = max(
            0.1,
            trial.deployment.deploy_velocity_m_s * velocity_factor,
        )

        cd = estimate_cd_sprint1(trial, model_preference="l2")
        loads = simulate_opening_load(trial, cd)
        trajectory = simulate_trajectory(trial, cd)

        sample_confidence: Literal["A", "B"] = "A"
        if "B" in {cd.confidence_class, loads.confidence_class, trajectory.confidence_class}:
            sample_confidence = "B"

        samples.append(
            CampaignSampleReport(
                seed=seed,
                peak_total_load_n=loads.peak_total_load_n,
                structural_margin_ratio=loads.structural_margin_ratio,
                drift_distance_p90_m=trajectory.drift_distance_p90_m,
                touchdown_velocity_p95_m_s=trajectory.touchdown_velocity_p95_m_s,
                reliability_index=loads.reliability_index,
                confidence_class=sample_confidence,
            )
        )

    peak_loads = [item.peak_total_load_n for item in samples]
    drifts = [item.drift_distance_p90_m for item in samples]
    touchdowns = [item.touchdown_velocity_p95_m_s for item in samples]
    margins = [item.structural_margin_ratio for item in samples]
    reliabilities = [item.reliability_index for item in samples]

    overload_risk_probability = sum(1 for value in margins if value < 1.0) / len(margins)
    hard_touchdown_limit = 8.0
    hard_touchdown_count = sum(1 for value in touchdowns if value > hard_touchdown_limit)
    hard_touchdown_risk_probability = hard_touchdown_count / len(touchdowns)

    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    if overload_risk_probability > 0.05:
        warnings.append("Overload probability above 5% in mission campaign.")
        confidence_class = "B"
    if hard_touchdown_risk_probability > 0.1:
        warnings.append("Hard-touchdown probability above 10% in mission campaign.")
        confidence_class = "B"
    if any(item.confidence_class == "B" for item in samples):
        warnings.append("At least one sample has downgraded confidence class.")
        confidence_class = "B"

    summary = MissionRiskSummaryReport(
        sample_count=len(samples),
        p50_peak_total_load_n=_quantile(peak_loads, 0.5),
        p95_peak_total_load_n=_quantile(peak_loads, 0.95),
        p95_drift_distance_m=_quantile(drifts, 0.95),
        p95_touchdown_velocity_m_s=_quantile(touchdowns, 0.95),
        mean_structural_margin_ratio=sum(margins) / len(margins),
        mean_reliability_index=sum(reliabilities) / len(reliabilities),
        overload_risk_probability=overload_risk_probability,
        hard_touchdown_risk_probability=hard_touchdown_risk_probability,
        confidence_class=confidence_class,
        warnings=warnings,
    )

    report = MissionCampaignReport(
        baseline_seed=baseline_seed,
        seeds_evaluated=len(samples),
        samples=samples,
        risk_summary=summary,
        output_json_path=output_json_path,
    )

    if output_json_path is not None:
        output_path = Path(output_json_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report.model_dump(), indent=2), encoding="utf-8")

    return report
