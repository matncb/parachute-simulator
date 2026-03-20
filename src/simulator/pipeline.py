from __future__ import annotations

from simulator.models import PipelineReport, SimulationScenario
from simulator.optimization import run_optimization
from simulator.physics import estimate_cd, simulate_opening_load, simulate_trajectory


def run_pipeline(scenario: SimulationScenario) -> PipelineReport:
    cd = estimate_cd(scenario)
    loads = simulate_opening_load(scenario, cd)
    trajectory = simulate_trajectory(scenario, cd)
    optimization = run_optimization(scenario)
    return PipelineReport(cd=cd, loads=loads, trajectory=trajectory, optimization=optimization)
