from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from simulator.campaign import run_mission_campaign
from simulator.coupling import export_cfd_fsi_exchange
from simulator.mesh import generate_mesh_report
from simulator.native_kernel import run_native_campaign_benchmark, run_native_kernel_benchmark
from simulator.optimization import run_optimization
from simulator.physics import (
    analyze_stability,
    cd_benchmark_rmse,
    estimate_cd_sprint1,
    opening_load_benchmark_rmse,
    simulate_attitude_dynamics,
    simulate_opening_load,
    simulate_trajectory,
)
from simulator.pipeline import run_pipeline
from simulator.quality_gates import (
    run_branch_coverage_gate,
    run_cli_performance_budget,
    run_determinism_gate,
    run_environment_fingerprint_report,
    run_memory_budget_gate,
    run_numerical_stability_gate,
)
from simulator.release_candidate import (
    freeze_release_candidate_baseline,
    generate_release_candidate_signoff,
)
from simulator.scenario import load_scenario
from simulator.validation import (
    run_drift_audit,
    run_high_fidelity_validation,
    run_library_requalification,
    run_monotonic_trend_validation,
    write_validation_baseline,
)


def _to_json(payload: Any) -> str:
    if hasattr(payload, "model_dump"):
        return json.dumps(payload.model_dump(), indent=2)
    return json.dumps(payload, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser(prog="parachute-simulator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    for cmd in [
        "run",
        "cd",
        "load",
        "trajectory",
        "stability",
        "attitude",
        "line-reliability",
        "campaign",
        "native-benchmark",
        "native-campaign-benchmark",
        "high-fidelity-validate",
        "monotonic-validate",
        "drift-audit",
        "drift-baseline-update",
        "performance-budget",
        "memory-budget",
        "numerical-stability-validate",
        "determinism-validate",
        "environment-fingerprint",
        "release-freeze-baseline",
        "release-signoff",
        "branch-coverage-gate",
        "library-requalify",
        "optimize",
        "pareto",
        "cd-benchmark",
        "load-benchmark",
        "mesh-generate",
        "cfd-fsi-export",
    ]:
        command_parser = subparsers.add_parser(cmd)
        if cmd not in {
            "cd-benchmark",
            "load-benchmark",
            "native-benchmark",
            "native-campaign-benchmark",
            "high-fidelity-validate",
            "monotonic-validate",
            "drift-audit",
            "drift-baseline-update",
            "performance-budget",
            "memory-budget",
            "numerical-stability-validate",
            "determinism-validate",
            "environment-fingerprint",
            "release-freeze-baseline",
            "release-signoff",
            "branch-coverage-gate",
            "library-requalify",
            "mesh-generate",
            "cfd-fsi-export",
        }:
            command_parser.add_argument("--scenario", required=True)
            command_parser.add_argument(
                "--cd-model",
                choices=["auto", "l0", "l1", "l2"],
                default="auto",
            )
        if cmd == "mesh-generate":
            command_parser.add_argument("--scenario", required=True)
            command_parser.add_argument("--output", required=True)
            command_parser.add_argument("--radial-segments", type=int, default=24)
            command_parser.add_argument("--circum-segments", type=int, default=48)
        if cmd == "cfd-fsi-export":
            command_parser.add_argument("--scenario", required=True)
            command_parser.add_argument("--mesh-output", required=True)
            command_parser.add_argument("--exchange-output", required=True)
            command_parser.add_argument("--radial-segments", type=int, default=24)
            command_parser.add_argument("--circum-segments", type=int, default=48)
            command_parser.add_argument(
                "--cd-model",
                choices=["auto", "l0", "l1", "l2"],
                default="auto",
            )
        if cmd == "native-benchmark":
            command_parser.add_argument("--samples", type=int, default=24)
        if cmd == "native-campaign-benchmark":
            command_parser.add_argument("--samples", type=int, default=20000)
        if cmd == "campaign":
            command_parser.add_argument("--seeds", type=int, default=16)
            command_parser.add_argument("--output", required=False)
        if cmd == "drift-audit":
            command_parser.add_argument("--baseline", required=False)
            command_parser.add_argument("--threshold-pct", type=float, default=8.0)
        if cmd == "drift-baseline-update":
            command_parser.add_argument("--output", required=False)
        if cmd == "branch-coverage-gate":
            command_parser.add_argument("--coverage-xml", default="coverage.xml")
        if cmd == "release-freeze-baseline":
            command_parser.add_argument("--output", required=False)
        if cmd == "release-signoff":
            command_parser.add_argument("--baseline", required=False)
            command_parser.add_argument("--output", required=False)
            command_parser.add_argument(
                "--sonar-status",
                choices=["passed", "failed", "unknown"],
                default="unknown",
            )

    args = parser.parse_args()
    if args.command == "cd-benchmark":
        benchmark_payload = {
            "rmse_l0": cd_benchmark_rmse("l0"),
            "rmse_l1": cd_benchmark_rmse("l1"),
            "rmse_l2": cd_benchmark_rmse("l2"),
        }
        print(_to_json(benchmark_payload))
        return

    if args.command == "load-benchmark":
        load_benchmark_payload = {
            "rmse_uncalibrated": opening_load_benchmark_rmse(calibrated=False),
            "rmse_calibrated": opening_load_benchmark_rmse(calibrated=True),
        }
        print(_to_json(load_benchmark_payload))
        return

    if args.command == "native-benchmark":
        print(_to_json(run_native_kernel_benchmark(samples=args.samples)))
        return

    if args.command == "native-campaign-benchmark":
        print(_to_json(run_native_campaign_benchmark(samples=args.samples)))
        return

    if args.command == "high-fidelity-validate":
        print(_to_json(run_high_fidelity_validation()))
        return

    if args.command == "monotonic-validate":
        print(_to_json(run_monotonic_trend_validation()))
        return

    if args.command == "drift-audit":
        print(
            _to_json(
                run_drift_audit(
                    baseline_path=args.baseline,
                    threshold_pct=args.threshold_pct,
                )
            )
        )
        return

    if args.command == "drift-baseline-update":
        print(_to_json(write_validation_baseline(output_path=args.output)))
        return

    if args.command == "performance-budget":
        print(_to_json(run_cli_performance_budget()))
        return

    if args.command == "memory-budget":
        print(_to_json(run_memory_budget_gate()))
        return

    if args.command == "numerical-stability-validate":
        print(_to_json(run_numerical_stability_gate()))
        return

    if args.command == "determinism-validate":
        print(_to_json(run_determinism_gate()))
        return

    if args.command == "environment-fingerprint":
        print(_to_json(run_environment_fingerprint_report()))
        return

    if args.command == "release-freeze-baseline":
        print(_to_json(freeze_release_candidate_baseline(output_path=args.output)))
        return

    if args.command == "release-signoff":
        print(
            _to_json(
                generate_release_candidate_signoff(
                    baseline_path=args.baseline,
                    output_path=args.output,
                    sonar_status=args.sonar_status,
                )
            )
        )
        return

    if args.command == "branch-coverage-gate":
        print(_to_json(run_branch_coverage_gate(coverage_xml_path=args.coverage_xml)))
        return

    if args.command == "library-requalify":
        print(_to_json(run_library_requalification()))
        return

    if args.command == "mesh-generate":
        scenario = load_scenario(args.scenario)
        mesh_payload = generate_mesh_report(
            parachute=scenario.parachute,
            output_obj_path=str(Path(args.output)),
            radial_segments=args.radial_segments,
            circumferential_segments=args.circum_segments,
        )
        print(_to_json(mesh_payload))
        return

    if args.command == "cfd-fsi-export":
        scenario = load_scenario(args.scenario)
        cd_report = estimate_cd_sprint1(scenario, model_preference=args.cd_model)
        mesh_report = generate_mesh_report(
            parachute=scenario.parachute,
            output_obj_path=str(Path(args.mesh_output)),
            radial_segments=args.radial_segments,
            circumferential_segments=args.circum_segments,
        )
        exchange_report = export_cfd_fsi_exchange(
            scenario=scenario,
            cd=cd_report,
            mesh_report=mesh_report,
            output_json_path=str(Path(args.exchange_output)),
        )
        print(_to_json(exchange_report))
        return

    scenario = load_scenario(args.scenario)

    if args.command == "run":
        print(_to_json(run_pipeline(scenario, cd_model_preference=args.cd_model)))
    elif args.command == "cd":
        print(_to_json(estimate_cd_sprint1(scenario, model_preference=args.cd_model)))
    elif args.command in {"load", "line-reliability"}:
        cd = estimate_cd_sprint1(scenario, model_preference=args.cd_model)
        print(_to_json(simulate_opening_load(scenario, cd)))
    elif args.command == "trajectory":
        cd = estimate_cd_sprint1(scenario, model_preference=args.cd_model)
        print(_to_json(simulate_trajectory(scenario, cd)))
    elif args.command == "stability":
        print(_to_json(analyze_stability(scenario)))
    elif args.command == "attitude":
        cd = estimate_cd_sprint1(scenario, model_preference=args.cd_model)
        trajectory = simulate_trajectory(scenario, cd)
        print(_to_json(simulate_attitude_dynamics(scenario, trajectory)))
    elif args.command == "campaign":
        print(
            _to_json(
                run_mission_campaign(
                    scenario=scenario,
                    seeds_evaluated=args.seeds,
                    output_json_path=args.output,
                )
            )
        )
    elif args.command == "optimize":
        print(_to_json(run_optimization(scenario)))
    elif args.command == "pareto":
        optimization_payload = run_optimization(scenario)
        print(
            _to_json(
                {
                    "seed": optimization_payload.seed,
                    "pareto_front": [
                        item.model_dump() for item in optimization_payload.pareto_front
                    ],
                }
            )
        )


if __name__ == "__main__":
    main()
