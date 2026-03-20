from __future__ import annotations

from pathlib import Path

import yaml

from simulator.models import SimulationScenario


def load_scenario(path: str) -> SimulationScenario:
    scenario_path = Path(path)
    data = yaml.safe_load(scenario_path.read_text(encoding="utf-8"))
    return SimulationScenario.model_validate(data)
