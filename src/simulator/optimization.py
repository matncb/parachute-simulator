from __future__ import annotations

import random

from simulator.models import CandidateReport, OptimizationReport, SimulationScenario
from simulator.physics import estimate_cd_sprint1, simulate_opening_load, simulate_trajectory


def run_optimization(scenario: SimulationScenario) -> OptimizationReport:
    rng = random.Random(scenario.optimization.seed)
    candidates: list[CandidateReport] = []

    for _ in range(scenario.optimization.population_size * scenario.optimization.generations):
        trial = scenario.model_copy(deep=True)
        trial.parachute.diameter_m = rng.uniform(0.8, 3.0)
        trial.parachute.vent_ratio = rng.uniform(0.0, 0.35)
        trial.parachute.porosity = rng.uniform(0.0, 0.25)
        trial.parachute.line_count = rng.randint(6, 32)

        cd = estimate_cd_sprint1(trial, model_preference="auto")
        loads = simulate_opening_load(trial, cd)
        traj = simulate_trajectory(trial, cd)

        feasible = (
            loads.critical_line_load_n <= scenario.line_material.line_allowable_load_n
            and loads.structural_margin_ratio >= 1.1
            and traj.touchdown_velocity_p95_m_s <= 13.0
        )
        if not feasible:
            continue

        objective = (
            0.40 * loads.critical_line_load_n
            + 280.0 * traj.touchdown_velocity_p95_m_s
            + 1.2 * traj.drift_distance_p90_m
            + 120.0 / max(1e-6, loads.structural_margin_ratio)
        )
        candidates.append(
            CandidateReport(
                diameter_m=trial.parachute.diameter_m,
                vent_ratio=trial.parachute.vent_ratio,
                porosity=trial.parachute.porosity,
                line_count=trial.parachute.line_count,
                objective_score=objective,
            )
        )

    candidates.sort(key=lambda item: item.objective_score)
    return OptimizationReport(seed=scenario.optimization.seed, feasible_candidates=candidates[:10])
