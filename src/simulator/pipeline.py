from __future__ import annotations

from simulator.models import CdModelPreference, PipelineReport, SimulationScenario
from simulator.optimization import run_optimization
from simulator.physics import (
    analyze_stability,
    estimate_cd_sprint1,
    simulate_attitude_dynamics,
    simulate_opening_load,
    simulate_trajectory,
)


def run_pipeline(
    scenario: SimulationScenario,
    cd_model_preference: CdModelPreference = "auto",
) -> PipelineReport:
    cd = estimate_cd_sprint1(scenario, model_preference=cd_model_preference)
    loads = simulate_opening_load(scenario, cd)
    trajectory = simulate_trajectory(scenario, cd)
    stability = analyze_stability(scenario)
    attitude = simulate_attitude_dynamics(scenario, trajectory)
    optimization = run_optimization(scenario)
    return PipelineReport(
        cd=cd,
        loads=loads,
        trajectory=trajectory,
        stability=stability,
        attitude=attitude,
        optimization=optimization,
    )
