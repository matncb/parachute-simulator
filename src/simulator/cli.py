from __future__ import annotations

import argparse
import json
from typing import Any

from simulator.optimization import run_optimization
from simulator.physics import estimate_cd, simulate_opening_load, simulate_trajectory
from simulator.pipeline import run_pipeline
from simulator.scenario import load_scenario


def _to_json(payload: Any) -> str:
    if hasattr(payload, "model_dump"):
        return json.dumps(payload.model_dump(), indent=2)
    return json.dumps(payload, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser(prog="parachute-simulator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    for cmd in ["run", "cd", "load", "trajectory", "optimize"]:
        command_parser = subparsers.add_parser(cmd)
        command_parser.add_argument("--scenario", required=True)

    args = parser.parse_args()
    scenario = load_scenario(args.scenario)

    if args.command == "run":
        print(_to_json(run_pipeline(scenario)))
    elif args.command == "cd":
        print(_to_json(estimate_cd(scenario)))
    elif args.command == "load":
        cd = estimate_cd(scenario)
        print(_to_json(simulate_opening_load(scenario, cd)))
    elif args.command == "trajectory":
        cd = estimate_cd(scenario)
        print(_to_json(simulate_trajectory(scenario, cd)))
    elif args.command == "optimize":
        print(_to_json(run_optimization(scenario)))


if __name__ == "__main__":
    main()
