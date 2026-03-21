from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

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


def _to_payload(payload: Any) -> Any:
    if hasattr(payload, "model_dump"):
        return payload.model_dump()
    return payload


METRIC_EXPLANATIONS: dict[str, str] = {
    "cd": "Aerodynamic drag coefficient used to estimate deceleration under canopy.",
    "reynolds_number": "Flow regime indicator used to assess calibration-domain validity.",
    "model_level": "Selected aerodynamic model level (L0/L1/L2).",
    "uncertainty_pct": "Estimated uncertainty of this result block.",
    "peak_total_load_n": "Maximum total opening load. Main structural sizing metric.",
    "critical_line_load_n": "Highest predicted load in the most loaded suspension line.",
    "structural_margin_ratio": "Structural margin = allowable load / critical load (target > 1.1).",
    "fatigue_damage_index": "Estimated accumulated fatigue damage per reuse cycle.",
    "reliability_index": "Reliability proxy from fatigue model (closer to 1 is better).",
    "terminal_velocity_m_s": "Predicted stabilized descent speed under canopy.",
    "descent_time_s": "Estimated descent time from deployment altitude to ground.",
    "drift_distance_p90_m": "P90 lateral drift distance (90% of cases below this value).",
    "touchdown_velocity_p95_m_s": "P95 touchdown speed (95% of cases below this value).",
    "stability_index": "Simplified canopy stability index (higher is better).",
    "max_swing_angle_deg": "Predicted maximum swing angle during attitude dynamics.",
    "yaw_rate_p95_deg_s": "P95 yaw rate during descent.",
    "all_passed": "Consolidated gate outcome.",
    "release_blocked": "Indicates whether release is blocked by qualification gates.",
}

PARAMETER_EXPLANATIONS: dict[str, str] = {
    "rocket.dry_mass_kg": "Dry rocket mass without propellant or consumables.",
    "rocket.wet_mass_kg": (
        "Mass used in descent/opening dynamics; includes propellant state "
        "at deployment."
    ),
    "rocket.reference_area_m2": (
        "Reference aerodynamic area for future body-drag coupling "
        "(currently passive)."
    ),
    "parachute.canopy_type": (
        "Canopy topology; changes baseline aerodynamic behavior "
        "and calibration bias."
    ),
    "parachute.diameter_m": "Canopy diameter; directly controls projected area and descent speed.",
    "parachute.vent_ratio": (
        "Vent radius ratio relative to canopy radius; affects "
        "Cd and stability."
    ),
    "parachute.porosity": "Effective canopy porosity; affects drag and inflation-related behavior.",
    "parachute.line_count": "Number of suspension lines; distributes total load among lines.",
    "environment.altitude_m": "Deployment altitude above ground/sea-level reference.",
    "environment.density_model": "Automatic density model when air_density_kg_m3 is null.",
    "environment.air_density_kg_m3": (
        "Manual air density override. If set, automatic model "
        "is bypassed."
    ),
    "environment.wind_speed_m_s": "Mean horizontal wind speed used in drift propagation.",
    "environment.wind_gust_std_m_s": (
        "Standard deviation of gust component for Monte Carlo perturbations."
    ),
    "environment.monte_carlo_samples": (
        "Number of stochastic samples for probabilistic trajectory metrics."
    ),
    "environment.temperature_k": (
        "Ambient temperature in Kelvin; used for thermal/material "
        "and density effects."
    ),
    "deployment.deploy_velocity_m_s": "Vehicle speed at parachute deployment instant.",
    "deployment.inflation_time_s": (
        "Characteristic canopy inflation duration used in load-time profile."
    ),
    "deployment.reefing_ratio": "Reefing level; influences inflation factor and opening loads.",
    "line_material.material_name": (
        "Line material preset for stiffness, damping, strength "
        "and fatigue scaling."
    ),
    "line_material.line_stiffness_n_per_m": (
        "Linearized line stiffness used for snatch-load estimation."
    ),
    "line_material.line_damping_n_s_per_m": (
        "Linearized line damping used in transient opening load."
    ),
    "line_material.line_allowable_load_n": (
        "Allowable line load used for structural margin and "
        "feasibility checks."
    ),
    "line_material.load_distribution_skew": (
        "Asymmetry factor for critical-line concentration "
        "versus average line load."
    ),
    "line_material.deployment_cycles": (
        "Expected reuse cycles used for fatigue/reliability estimation."
    ),
    "optimization.seed": (
        "Random seed for reproducible Monte Carlo "
        "and optimization workflows."
    ),
    "optimization.population_size": "Genetic algorithm population size (search breadth).",
    "optimization.generations": "Genetic algorithm iterations (search depth).",
    "cd_calibration.l0_min_reynolds": "Lower Reynolds bound for L0 confidence domain.",
    "cd_calibration.l0_max_reynolds": "Upper Reynolds bound for L0 confidence domain.",
    "cd_calibration.l1_min_reynolds": "Lower Reynolds bound to enable L1 correction.",
    "cd_calibration.l1_max_reynolds": "Upper Reynolds bound to enable L1 correction.",
    "cd_calibration.l2_min_reynolds": "Lower Reynolds bound to enable L2 correction.",
    "cd_calibration.l2_max_reynolds": "Upper Reynolds bound to enable L2 correction.",
}

UNIT_BY_SUFFIX: dict[str, str] = {
    "_kg_m3": "kg/m^3",
    "_n_s_per_m": "N·s/m",
    "_n_per_m": "N/m",
    "_m_s": "m/s",
    "_deg_s": "deg/s",
    "_deg": "deg",
    "_hz": "Hz",
    "_kg": "kg",
    "_m2": "m^2",
    "_m": "m",
    "_n_s": "N·s",
    "_n": "N",
    "_s": "s",
    "_k": "K",
    "_pct": "%",
}

UNITLESS_KEYS: set[str] = {
    "cd",
    "reynolds_number",
    "structural_margin_ratio",
    "fatigue_damage_index",
    "reliability_index",
    "stability_index",
    "opening_shock_index",
    "damping_ratio",
    "objective_score",
    "weighted_score",
}

COMMAND_METHODS: dict[str, list[str]] = {
    "run": [
        "Cd estimation: empirical multi-fidelity model (L0/L1/L2)",
        "Opening loads: reduced-order dynamic pressure + line spring-damper + calibration scale",
        "Trajectory: terminal-velocity closed form + Monte Carlo drift perturbation",
        "Stability/attitude: reduced-order heuristic dynamic indices",
        "Optimization: constrained genetic algorithm with Pareto extraction",
    ],
    "cd": ["Empirical drag model (L0/L1/L2) selected by Reynolds-domain rules."],
    "load": ["Opening-load reduced-order model calibrated against benchmark cases."],
    "trajectory": ["Descent model based on force balance and stochastic wind perturbation."],
    "stability": ["Vent-porosity heuristic stability envelope sweep."],
    "attitude": ["Reduced-order attitude dynamics model coupled to trajectory/gust statistics."],
    "campaign": ["Repeated mission sampling with multiple seeds and aggregated risk metrics."],
    "optimize": ["Constrained genetic optimization with penalties + Pareto non-dominated front."],
    "pareto": ["Constrained optimization; output filtered to Pareto front candidates."],
}

LIBRARIES_USED: list[str] = [
    "Python stdlib: argparse, json, math, random, pathlib",
    "Pydantic: scenario and report validation/serialization",
    "PyYAML: scenario file loading",
    (
        "Project modules: simulator.physics, simulator.pipeline, "
        "simulator.optimization, simulator.campaign"
    ),
]


def _unit_for_key(key: str) -> str | None:
    if key in UNITLESS_KEYS or key.endswith("_ratio") or key.endswith("_index"):
        return "-"
    if key.endswith("_count") or key.endswith("_samples") or key in {"seed", "generations"}:
        return "count"
    for suffix, unit in sorted(UNIT_BY_SUFFIX.items(), key=lambda item: len(item[0]), reverse=True):
        if key.endswith(suffix):
            return unit
    return None


def _format_value(value: Any) -> str:
    if isinstance(value, float):
        if abs(value) >= 1000:
            return f"{value:,.2f}".replace(",", "_")
        return f"{value:.4f}".rstrip("0").rstrip(".")
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _format_key(key: str) -> str:
    return key.replace("_", " ")


def _compact_scalar_list(values: list[Any]) -> str:
    shown = ", ".join(_format_value(item) for item in values[:5])
    if len(values) > 5:
        return f"[{shown}, ...] (total={len(values)})"
    return f"[{shown}]"


def _flatten(payload: Any, prefix: str = "") -> list[tuple[str, Any]]:
    items: list[tuple[str, Any]] = []
    if isinstance(payload, dict):
        for key, value in payload.items():
            current = f"{prefix}.{key}" if prefix else key
            items.extend(_flatten(value, current))
        return items
    if isinstance(payload, list):
        return [(prefix, payload)]
    return [(prefix, payload)]


def _find_first_value(payload: Any, key_name: str) -> Any | None:
    for key, value in _flatten(payload):
        if key.endswith(key_name):
            return value
    return None


def _cd_model_guidance(payload: Any) -> list[str]:
    model_level = _find_first_value(payload, "model_level")
    reynolds = _find_first_value(payload, "reynolds_number")
    lines = [
        "L0: baseline geometry-driven empirical model (widest validity, highest uncertainty).",
        "L1: canopy-calibrated correction over L0 inside calibration Reynolds band.",
        "L2: Reynolds-sensitive correction over L1 in tighter calibration band.",
        (
            "Practical rule: keep `--cd-model auto` unless you are "
            "running controlled sensitivity studies."
        ),
    ]
    if model_level is not None:
        lines.append(f"Selected model in this run: {model_level}.")
    if isinstance(reynolds, (int, float)):
        lines.append(f"Reynolds in this run: {_format_value(float(reynolds))} (-).")
        lines.append(
            "Action on Reynolds: if warnings indicate out-of-domain values, "
            "treat outputs as lower confidence, review scenario "
            "velocity/diameter/density, and prefer conservative margins."
        )
    return lines


def _build_markdown_report(
    command: str,
    payload: Any,
    scenario_payload: dict[str, Any] | None,
    requested_cd_model: str | None,
) -> str:
    normalized = _to_payload(payload)
    lines: list[str] = [
        f"# Simulation Report: {command}",
        "",
        f"Generated at (UTC): {datetime.now(UTC).isoformat()}",
        "",
        "## 1. Method and Software Stack",
        "",
    ]

    for method in COMMAND_METHODS.get(
        command,
        ["See command implementation path in simulator CLI."],
    ):
        lines.append(f"- {method}")

    lines.extend(["", "### Imported/Used Libraries", ""])
    for item in LIBRARIES_USED:
        lines.append(f"- {item}")

    if requested_cd_model is not None:
        lines.extend(["", f"Requested Cd model option: `{requested_cd_model}`", ""])

    lines.extend(["## 2. L0/L1/L2 and Reynolds Guidance", ""])
    for line in _cd_model_guidance(normalized):
        lines.append(f"- {line}")

    if scenario_payload is not None:
        lines.extend(["", "## 3. Input Parameters (Scenario)", ""])
        lines.append("| Parameter | Value | Unit | Explanation |")
        lines.append("|---|---:|---|---|")
        for key, value in _flatten(scenario_payload):
            if isinstance(value, (dict, list)):
                continue
            unit = _unit_for_key(key.split(".")[-1]) or "-"
            explanation = PARAMETER_EXPLANATIONS.get(
                key,
                "See scenario reference for this parameter.",
            )
            lines.append(f"| {key} | {_format_value(value)} | {unit} | {explanation} |")

    lines.extend(["", "## 4. Result Metrics", ""])
    lines.append("| Metric | Value | Unit | Meaning |")
    lines.append("|---|---:|---|---|")
    for key, value in _flatten(normalized):
        if isinstance(value, (dict, list)):
            continue
        leaf = key.split(".")[-1]
        unit = _unit_for_key(leaf) or "-"
        meaning = METRIC_EXPLANATIONS.get(leaf, "Computed result metric.")
        lines.append(f"| {key} | {_format_value(value)} | {unit} | {meaning} |")

    if command in {"optimize", "pareto", "run"}:
        lines.extend(
            [
                "",
                "## 5. Optimization Guide",
                "",
                "- Decision variables: canopy diameter, vent ratio, porosity, and line count.",
                (
                    "- Constraints: critical line load <= allowable load; "
                    "structural margin >= 1.1; touchdown P95 <= 13 m/s."
                ),
                (
                    "- Objective (weighted): lower critical line load, "
                    "lower touchdown velocity, lower drift, higher margin."
                ),
                (
                    "- Search method: genetic algorithm with tournament "
                    "selection, crossover, mutation, and elitism."
                ),
                (
                    "- Pareto front: non-dominated feasible candidates "
                    "balancing multiple competing objectives."
                ),
            ]
        )

    lines.extend(
        [
            "",
            "## 6. Next Actions",
            "",
            (
                "- If confidence is downgraded or warnings exist, "
                "review Reynolds/domain assumptions before design decisions."
            ),
            "- Use `--format json` for machine integration and CI pipelines.",
            "- Use `--report-md <path>` to persist this report for reviews and traceability.",
        ]
    )

    return "\n".join(lines) + "\n"


def _render_human_lines(
    payload: Any,
    *,
    explain_level: Literal["basic", "full"],
    indent: int = 0,
) -> list[str]:
    lines: list[str] = []
    prefix = "  " * indent

    if isinstance(payload, dict):
        for key, value in payload.items():
            pretty_key = _format_key(key)
            explanation = METRIC_EXPLANATIONS.get(key)

            if isinstance(value, dict):
                lines.append(f"{prefix}{pretty_key}:")
                lines.extend(
                    _render_human_lines(value, explain_level=explain_level, indent=indent + 1)
                )
                continue

            if isinstance(value, list):
                if not value:
                    lines.append(f"{prefix}- {pretty_key}: []")
                    continue

                if all(not isinstance(item, (dict, list)) for item in value):
                    if explain_level == "basic" and len(value) > 8:
                        lines.append(f"{prefix}- {pretty_key}: {len(value)} items")
                    else:
                        lines.append(f"{prefix}- {pretty_key}: {_compact_scalar_list(value)}")
                    continue

                if explain_level == "basic":
                    lines.append(f"{prefix}- {pretty_key}: {len(value)} items (details hidden)")
                    continue

                lines.append(f"{prefix}{pretty_key}:")
                for idx, item in enumerate(value[:5], start=1):
                    lines.append(f"{prefix}  - item {idx}:")
                    lines.extend(
                        _render_human_lines(item, explain_level=explain_level, indent=indent + 2)
                    )
                if len(value) > 5:
                    lines.append(f"{prefix}  - ... {len(value) - 5} additional items")
                continue

            line = f"{prefix}- {pretty_key}: {_format_value(value)}"
            unit = _unit_for_key(key)
            if unit is not None:
                line += f" {unit}"
            if explanation:
                line += f" | {explanation}"
            lines.append(line)
        return lines

    if isinstance(payload, list):
        lines.append(f"{prefix}- list with {len(payload)} items")
        return lines

    lines.append(f"{prefix}- {_format_value(payload)}")
    return lines


def _render_human_output(
    command: str,
    payload: Any,
    explain_level: Literal["basic", "full"],
) -> str:
    normalized = _to_payload(payload)
    title = COMMAND_HELP.get(command, "Result")
    lines = [f"=== {command} ===", title, ""]
    lines.extend(_render_human_lines(normalized, explain_level=explain_level))
    lines.extend(
        [
            "",
            "How to use this result:",
            "- For script/CI integration, use: --format json",
            "- For deeper human-readable detail, use: --explain full",
            "- For fast onboarding, use: parachute-simulator learn",
            "- For a complete report file, use: --report-md reports/<name>.md",
        ]
    )
    return "\n".join(lines)


def _emit_output(
    command: str,
    payload: Any,
    output_format: Literal["human", "json"],
    explain_level: Literal["basic", "full"],
    report_md_path: str | None = None,
    scenario_payload: dict[str, Any] | None = None,
    requested_cd_model: str | None = None,
) -> None:
    if report_md_path:
        report_path = Path(report_md_path)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(
            _build_markdown_report(
                command=command,
                payload=payload,
                scenario_payload=scenario_payload,
                requested_cd_model=requested_cd_model,
            ),
            encoding="utf-8",
        )
        print(f"Markdown report written to: {report_path}")

    if output_format == "json":
        print(_to_json(payload))
        return
    print(_render_human_output(command=command, payload=payload, explain_level=explain_level))


def _print_learn_guide() -> None:
    print(
        "\n".join(
            [
                "=== learn ===",
                "Quick guide to learn the simulator in minutes",
                "",
                "1) Run a baseline scenario:",
                "   parachute-simulator run --scenario scenarios/baseline.yaml",
                "",
                "2) Understand inputs (edit YAML):",
                "   - environment.altitude_m: deployment altitude",
                "   - environment.density_model: isa or isa_temperature_adjusted",
                "   - environment.air_density_kg_m3: null = automatic density model",
                "   - deployment.deploy_velocity_m_s: velocity at deployment",
                (
                    "   - parachute.diameter_m / vent_ratio / porosity: "
                    "geometry affecting drag and stability"
                ),
                "",
                "3) Focus on decision metrics:",
                "   - loads.structural_margin_ratio (target > 1.1)",
                "   - trajectory.touchdown_velocity_p95_m_s (lower is better)",
                "   - trajectory.drift_distance_p90_m (lower is better)",
                "",
                "4) For machine-readable output:",
                "   parachute-simulator run --scenario scenarios/baseline.yaml --format json",
                "",
                "5) Command help:",
                "   parachute-simulator help",
                "   parachute-simulator help run",
                "",
                "6) Generate a full markdown report:",
                (
                    "   parachute-simulator run --scenario scenarios/baseline.yaml "
                    "--report-md reports/run_report.md"
                ),
            ]
        )
    )


COMMAND_HELP: dict[str, str] = {
    "run": "Run the full simulation pipeline and output a consolidated report.",
    "cd": "Estimate drag coefficient report for the given scenario.",
    "load": "Compute opening-load and line-load metrics.",
    "trajectory": "Compute descent trajectory metrics.",
    "stability": "Compute canopy stability metrics.",
    "attitude": "Compute attitude dynamics report from trajectory state.",
    "line-reliability": "Compute line reliability and fatigue-related load metrics.",
    "campaign": "Run mission Monte Carlo campaign and aggregate risk summary.",
    "native-benchmark": "Run opening-load native C++ benchmark and equivalence report.",
    "native-campaign-benchmark": "Run campaign native C++ benchmark and equivalence report.",
    "high-fidelity-validate": "Run high-fidelity validation checks.",
    "monotonic-validate": "Run monotonic trend hardening checks.",
    "drift-audit": "Audit drift versus a validation baseline file.",
    "drift-baseline-update": "Write/update validation baseline metrics.",
    "performance-budget": "Run CLI runtime budget gate.",
    "memory-budget": "Run memory usage budget gate.",
    "numerical-stability-validate": "Run extreme-envelope numerical stability gate.",
    "determinism-validate": "Run deterministic replay gate.",
    "environment-fingerprint": "Generate environment fingerprint report.",
    "release-freeze-baseline": "Freeze release-candidate validation baseline.",
    "release-signoff": "Generate consolidated release sign-off package.",
    "branch-coverage-gate": "Run branch coverage gate from coverage.xml.",
    "library-requalify": "Run periodic library requalification workflow.",
    "optimize": "Run constrained genetic optimization and return feasible candidates.",
    "pareto": "Run optimization and return Pareto front only.",
    "cd-benchmark": "Compute RMSE against drag benchmark data.",
    "load-benchmark": "Compute RMSE against opening-load benchmark data.",
    "mesh-generate": "Generate procedural canopy mesh OBJ.",
    "cfd-fsi-export": "Generate mesh and CFD/FSI exchange payload.",
    "learn": "Show a practical onboarding guide with key inputs and outputs.",
    "help": "Show command help (global or per command).",
}


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="parachute-simulator",
        description=(
            "Parachute Recovery Simulator CLI (Docker-first operational workflow)."
        ),
        epilog=(
            "Examples:\n"
            "  python -m simulator.cli learn\n"
            "  python -m simulator.cli help\n"
            "  python -m simulator.cli help run\n"
            "  python -m simulator.cli run --scenario scenarios/baseline.yaml\n"
            "  python -m simulator.cli run --scenario scenarios/baseline.yaml --format json\n"
            "  python -m simulator.cli campaign --scenario scenarios/baseline.yaml "
            "--seeds 16 --output data/campaign.json"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", required=True, metavar="command")

    command_parsers: dict[str, argparse.ArgumentParser] = {}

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
        "learn",
        "help",
    ]:
        command_parser = subparsers.add_parser(
            cmd,
            help=COMMAND_HELP[cmd],
            description=COMMAND_HELP[cmd],
        )
        command_parsers[cmd] = command_parser

        if cmd == "help":
            command_parser.add_argument(
                "topic",
                nargs="?",
                help="Optional command name to show detailed help for.",
            )
            continue

        if cmd == "learn":
            continue

        command_parser.add_argument(
            "--format",
            choices=["human", "json"],
            default="human",
            help="Output format. Use human for concise explanations or json for automation.",
        )
        command_parser.add_argument(
            "--explain",
            choices=["basic", "full"],
            default="basic",
            help="Explanation detail level for human output.",
        )
        command_parser.add_argument(
            "--report-md",
            required=False,
            help="Optional path to write a full explanatory Markdown report.",
        )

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
            command_parser.add_argument(
                "--scenario",
                required=True,
                help="Path to scenario YAML file (example: scenarios/baseline.yaml).",
            )
            command_parser.add_argument(
                "--cd-model",
                choices=["auto", "l0", "l1", "l2"],
                default="auto",
                help="Drag model level selection (default: auto).",
            )
        if cmd == "mesh-generate":
            command_parser.add_argument(
                "--scenario",
                required=True,
                help="Path to scenario YAML file.",
            )
            command_parser.add_argument(
                "--output",
                required=True,
                help="Output OBJ path for generated mesh.",
            )
            command_parser.add_argument(
                "--radial-segments",
                type=int,
                default=24,
                help="Radial mesh resolution.",
            )
            command_parser.add_argument(
                "--circum-segments",
                type=int,
                default=48,
                help="Circumferential mesh resolution.",
            )
        if cmd == "cfd-fsi-export":
            command_parser.add_argument(
                "--scenario",
                required=True,
                help="Path to scenario YAML file.",
            )
            command_parser.add_argument(
                "--mesh-output",
                required=True,
                help="Output OBJ path for generated mesh.",
            )
            command_parser.add_argument(
                "--exchange-output",
                required=True,
                help="Output JSON path for CFD/FSI exchange payload.",
            )
            command_parser.add_argument(
                "--radial-segments",
                type=int,
                default=24,
                help="Radial mesh resolution.",
            )
            command_parser.add_argument(
                "--circum-segments",
                type=int,
                default=48,
                help="Circumferential mesh resolution.",
            )
            command_parser.add_argument(
                "--cd-model",
                choices=["auto", "l0", "l1", "l2"],
                default="auto",
                help="Drag model level selection (default: auto).",
            )
        if cmd == "native-benchmark":
            command_parser.add_argument(
                "--samples",
                type=int,
                default=24,
                help="Number of benchmark samples (minimum internally enforced).",
            )
        if cmd == "native-campaign-benchmark":
            command_parser.add_argument(
                "--samples",
                type=int,
                default=20000,
                help="Number of benchmark samples (minimum internally enforced).",
            )
        if cmd == "campaign":
            command_parser.add_argument(
                "--seeds",
                type=int,
                default=16,
                help="Number of campaign seeds to evaluate.",
            )
            command_parser.add_argument(
                "--output",
                required=False,
                help="Optional JSON output file path for campaign report.",
            )
        if cmd == "drift-audit":
            command_parser.add_argument(
                "--baseline",
                required=False,
                help="Optional baseline JSON path (defaults to data/validation_baseline.json).",
            )
            command_parser.add_argument(
                "--threshold-pct",
                type=float,
                default=8.0,
                help="Allowed absolute drift percentage threshold.",
            )
        if cmd == "drift-baseline-update":
            command_parser.add_argument(
                "--output",
                required=False,
                help="Optional output path for baseline JSON.",
            )
        if cmd == "branch-coverage-gate":
            command_parser.add_argument(
                "--coverage-xml",
                default="coverage.xml",
                help="Path to coverage XML file.",
            )
        if cmd == "release-freeze-baseline":
            command_parser.add_argument(
                "--output",
                required=False,
                help="Optional output path for release baseline JSON.",
            )
        if cmd == "release-signoff":
            command_parser.add_argument(
                "--baseline",
                required=False,
                help="Optional frozen baseline path for signoff audit.",
            )
            command_parser.add_argument(
                "--output",
                required=False,
                help="Optional output path for signoff JSON.",
            )
            command_parser.add_argument(
                "--sonar-status",
                choices=["passed", "failed", "unknown"],
                default="unknown",
                help="Sonar quality gate status to be embedded in signoff package.",
            )

    args = parser.parse_args()
    if args.command == "help":
        topic = getattr(args, "topic", None)
        if topic is None:
            parser.print_help()
            return

        topic_parser = command_parsers.get(topic)
        if topic_parser is None:
            parser.error(f"Unknown help topic '{topic}'.")
        topic_parser.print_help()
        return

    if args.command == "learn":
        _print_learn_guide()
        return

    if args.command == "cd-benchmark":
        benchmark_payload = {
            "rmse_l0": cd_benchmark_rmse("l0"),
            "rmse_l1": cd_benchmark_rmse("l1"),
            "rmse_l2": cd_benchmark_rmse("l2"),
        }
        _emit_output(
            args.command,
            benchmark_payload,
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "load-benchmark":
        load_benchmark_payload = {
            "rmse_uncalibrated": opening_load_benchmark_rmse(calibrated=False),
            "rmse_calibrated": opening_load_benchmark_rmse(calibrated=True),
        }
        _emit_output(
            args.command,
            load_benchmark_payload,
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "native-benchmark":
        _emit_output(
            args.command,
            run_native_kernel_benchmark(samples=args.samples),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "native-campaign-benchmark":
        _emit_output(
            args.command,
            run_native_campaign_benchmark(samples=args.samples),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "high-fidelity-validate":
        _emit_output(
            args.command,
            run_high_fidelity_validation(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "monotonic-validate":
        _emit_output(
            args.command,
            run_monotonic_trend_validation(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "drift-audit":
        _emit_output(
            args.command,
            run_drift_audit(
                baseline_path=args.baseline,
                threshold_pct=args.threshold_pct,
            ),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "drift-baseline-update":
        _emit_output(
            args.command,
            write_validation_baseline(output_path=args.output),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "performance-budget":
        _emit_output(
            args.command,
            run_cli_performance_budget(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "memory-budget":
        _emit_output(
            args.command,
            run_memory_budget_gate(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "numerical-stability-validate":
        _emit_output(
            args.command,
            run_numerical_stability_gate(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "determinism-validate":
        _emit_output(
            args.command,
            run_determinism_gate(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "environment-fingerprint":
        _emit_output(
            args.command,
            run_environment_fingerprint_report(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "release-freeze-baseline":
        _emit_output(
            args.command,
            freeze_release_candidate_baseline(output_path=args.output),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "release-signoff":
        _emit_output(
            args.command,
            generate_release_candidate_signoff(
                baseline_path=args.baseline,
                output_path=args.output,
                sonar_status=args.sonar_status,
            ),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "branch-coverage-gate":
        _emit_output(
            args.command,
            run_branch_coverage_gate(coverage_xml_path=args.coverage_xml),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "library-requalify":
        _emit_output(
            args.command,
            run_library_requalification(),
            args.format,
            args.explain,
            report_md_path=args.report_md,
        )
        return

    if args.command == "mesh-generate":
        scenario = load_scenario(args.scenario)
        mesh_payload = generate_mesh_report(
            parachute=scenario.parachute,
            output_obj_path=str(Path(args.output)),
            radial_segments=args.radial_segments,
            circumferential_segments=args.circum_segments,
        )
        _emit_output(
            args.command,
            mesh_payload,
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=None,
        )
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
        _emit_output(
            args.command,
            exchange_report,
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
        return

    scenario = load_scenario(args.scenario)

    if args.command == "run":
        _emit_output(
            args.command,
            run_pipeline(scenario, cd_model_preference=args.cd_model),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command == "cd":
        _emit_output(
            args.command,
            estimate_cd_sprint1(scenario, model_preference=args.cd_model),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command in {"load", "line-reliability"}:
        cd = estimate_cd_sprint1(scenario, model_preference=args.cd_model)
        _emit_output(
            args.command,
            simulate_opening_load(scenario, cd),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command == "trajectory":
        cd = estimate_cd_sprint1(scenario, model_preference=args.cd_model)
        _emit_output(
            args.command,
            simulate_trajectory(scenario, cd),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command == "stability":
        _emit_output(
            args.command,
            analyze_stability(scenario),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command == "attitude":
        cd = estimate_cd_sprint1(scenario, model_preference=args.cd_model)
        trajectory = simulate_trajectory(scenario, cd)
        _emit_output(
            args.command,
            simulate_attitude_dynamics(scenario, trajectory),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command == "campaign":
        _emit_output(
            args.command,
            run_mission_campaign(
                scenario=scenario,
                seeds_evaluated=args.seeds,
                output_json_path=args.output,
            ),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command == "optimize":
        _emit_output(
            args.command,
            run_optimization(scenario),
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )
    elif args.command == "pareto":
        optimization_payload = run_optimization(scenario)
        _emit_output(
            args.command,
            {
                "seed": optimization_payload.seed,
                "pareto_front": [
                    item.model_dump() for item in optimization_payload.pareto_front
                ],
            },
            args.format,
            args.explain,
            report_md_path=args.report_md,
            scenario_payload=scenario.model_dump(),
            requested_cd_model=args.cd_model,
        )


if __name__ == "__main__":
    main()
