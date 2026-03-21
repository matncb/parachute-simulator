from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Literal, cast

from simulator.models import (
    AttitudeReport,
    CdModelPreference,
    CdReport,
    LineMaterialType,
    LoadReport,
    SimulationScenario,
    StabilityReport,
    TrajectoryReport,
)

SEA_LEVEL_DENSITY = 1.225
SUTHERLAND_DYNAMIC_VISCOSITY = 1.8e-5

BASE_CD_BY_CANOPY: dict[str, float] = {
    "hemispherical": 1.50,
    "conical": 1.35,
    "cruciform": 1.10,
    "ring_slot": 1.60,
    "ribbon": 1.25,
}

LINE_MATERIAL_FACTORS: dict[str, dict[str, float]] = {
    "nylon": {
        "stiffness_scale": 1.00,
        "damping_scale": 1.00,
        "strength_scale": 1.00,
        "fatigue_reference_cycles": 1200.0,
    },
    "kevlar": {
        "stiffness_scale": 1.20,
        "damping_scale": 0.90,
        "strength_scale": 1.15,
        "fatigue_reference_cycles": 2000.0,
    },
    "dyneema": {
        "stiffness_scale": 1.10,
        "damping_scale": 0.85,
        "strength_scale": 1.08,
        "fatigue_reference_cycles": 2400.0,
    },
}


def _opening_benchmark_file_path() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "opening_load_benchmark.json"


def load_opening_load_benchmark_cases() -> list[dict[str, float]]:
    file_path = _opening_benchmark_file_path()
    raw = json.loads(file_path.read_text(encoding="utf-8"))
    return list(raw)


def _benchmark_file_path() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "cd_benchmark.json"


def _extended_benchmark_file_path() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "cd_benchmark_extended.json"


def _line_reliability_benchmark_file_path() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "line_reliability_benchmark.json"


def load_cd_benchmark_cases() -> list[dict[str, float | str]]:
    base_file = _benchmark_file_path()
    extended_file = _extended_benchmark_file_path()
    base_raw = json.loads(base_file.read_text(encoding="utf-8"))
    cases = list(base_raw)

    if extended_file.exists():
        extended_raw = json.loads(extended_file.read_text(encoding="utf-8"))
        cases.extend(list(extended_raw))

    return cases


def load_line_reliability_benchmark_cases() -> list[dict[str, float | str]]:
    file_path = _line_reliability_benchmark_file_path()
    raw = json.loads(file_path.read_text(encoding="utf-8"))
    return list(raw)


def _l0_cd_value(canopy_type: str, vent_ratio: float, porosity: float) -> float:
    base_cd = BASE_CD_BY_CANOPY[canopy_type]
    vent_correction = 1.0 - 0.35 * vent_ratio
    porosity_correction = 1.0 - 0.45 * porosity
    return base_cd * vent_correction * porosity_correction


def _l1_bias_by_canopy() -> dict[str, float]:
    cases = load_cd_benchmark_cases()
    numerator: dict[str, float] = {}
    denominator: dict[str, int] = {}

    for case in cases:
        canopy = str(case["canopy_type"])
        predicted = _l0_cd_value(
            canopy_type=canopy,
            vent_ratio=float(case["vent_ratio"]),
            porosity=float(case["porosity"]),
        )
        observed = float(case["observed_cd"])
        ratio = observed / max(1e-9, predicted)
        numerator[canopy] = numerator.get(canopy, 0.0) + ratio
        denominator[canopy] = denominator.get(canopy, 0) + 1

    return {
        canopy: numerator[canopy] / denominator[canopy]
        for canopy in numerator
        if denominator[canopy] > 0
    }


def _l2_reynolds_correction(canopy_type: str, reynolds_number: float) -> float:
    cases = load_cd_benchmark_cases()
    l1_bias = _l1_bias_by_canopy()

    ratios: list[tuple[float, float]] = []
    for case in cases:
        canopy = str(case["canopy_type"])
        if canopy != canopy_type:
            continue

        l0_value = _l0_cd_value(
            canopy_type=canopy,
            vent_ratio=float(case["vent_ratio"]),
            porosity=float(case["porosity"]),
        )
        l1_value = l0_value * l1_bias.get(canopy, 1.0)
        observed = float(case["observed_cd"])
        case_re = float(case["reynolds_number"])
        correction_ratio = observed / max(1e-9, l1_value)

        distance = abs(math.log(max(1.0, case_re)) - math.log(max(1.0, reynolds_number)))
        weight = 1.0 / (1.0 + 8.0 * distance)
        ratios.append((correction_ratio, weight))

    if not ratios:
        return 1.0

    weighted_num = sum(ratio * weight for ratio, weight in ratios)
    weighted_den = sum(weight for _, weight in ratios)
    return weighted_num / max(1e-9, weighted_den)


def cd_benchmark_rmse(model_preference: Literal["l0", "l1", "l2"]) -> float:
    cases = load_cd_benchmark_cases()
    bias = _l1_bias_by_canopy()
    sq_error_sum = 0.0

    for case in cases:
        canopy = str(case["canopy_type"])
        l0 = _l0_cd_value(
            canopy_type=canopy,
            vent_ratio=float(case["vent_ratio"]),
            porosity=float(case["porosity"]),
        )
        predicted = l0
        if model_preference in {"l1", "l2"}:
            predicted *= bias.get(canopy, 1.0)
        if model_preference == "l2":
            predicted *= _l2_reynolds_correction(
                canopy_type=canopy,
                reynolds_number=float(case["reynolds_number"]),
            )

        observed = float(case["observed_cd"])
        sq_error_sum += (predicted - observed) ** 2

    return math.sqrt(sq_error_sum / max(1, len(cases)))


def compute_density_isa(altitude_m: float) -> float:
    exponent = 4.25588
    base = max(0.02, 1.0 - 2.25577e-5 * altitude_m)
    return float(SEA_LEVEL_DENSITY * (base**exponent))


def compute_temperature_isa(altitude_m: float) -> float:
    return max(180.0, 288.15 - 0.0065 * altitude_m)


def resolve_air_density(scenario: SimulationScenario) -> float:
    if scenario.environment.air_density_kg_m3 is not None:
        return scenario.environment.air_density_kg_m3

    isa_density = compute_density_isa(scenario.environment.altitude_m)
    if scenario.environment.density_model == "isa":
        return isa_density

    standard_temperature = compute_temperature_isa(scenario.environment.altitude_m)
    temperature_ratio = standard_temperature / max(1e-9, scenario.environment.temperature_k)
    return max(0.05, isa_density * temperature_ratio)


def canopy_projected_area_m2(diameter_m: float, vent_ratio: float) -> float:
    radius = diameter_m / 2.0
    gross = math.pi * radius * radius
    vent_area = gross * vent_ratio * vent_ratio
    return max(1e-9, gross - vent_area)


def _inflation_factor_base(reefing_ratio: float) -> float:
    return 1.65 + 0.35 * (1.0 - reefing_ratio)


def _opening_calibration_scale(reefing_ratio: float) -> float:
    cases = load_opening_load_benchmark_cases()

    near_cases = [
        case
        for case in cases
        if abs(float(case["reefing_ratio"]) - reefing_ratio) <= 0.15
    ]
    selected = near_cases if near_cases else cases

    ratios: list[float] = []
    for case in selected:
        case_reefing = float(case["reefing_ratio"])
        observed = float(case["observed_peak_total_load_n"])
        predicted_proxy = 0.5 * float(case["deploy_velocity_m_s"]) ** 2
        predicted_proxy *= _inflation_factor_base(case_reefing)
        ratios.append(observed / max(1e-9, predicted_proxy))

    if not ratios:
        return 1.0

    mean_ratio = sum(ratios) / len(ratios)
    baseline_ratio = 2.15
    return mean_ratio / baseline_ratio


def opening_load_benchmark_rmse(calibrated: bool) -> float:
    cases = load_opening_load_benchmark_cases()
    sq_error_sum = 0.0

    scenario = SimulationScenario.model_validate(
        {
            "rocket": {"dry_mass_kg": 14.0, "wet_mass_kg": 18.0, "reference_area_m2": 0.045},
            "parachute": {
                "canopy_type": "hemispherical",
                "diameter_m": 1.9,
                "vent_ratio": 0.08,
                "porosity": 0.05,
                "line_count": 16,
            },
            "environment": {
                "altitude_m": 450.0,
                "air_density_kg_m3": 1.17,
                "wind_speed_m_s": 4.0,
                "wind_gust_std_m_s": 1.2,
                "monte_carlo_samples": 64,
                "temperature_k": 286.0,
            },
            "deployment": {
                "deploy_velocity_m_s": 28.0,
                "inflation_time_s": 1.25,
                "reefing_ratio": 0.2,
            },
            "line_material": {
                "line_stiffness_n_per_m": 18000.0,
                "line_damping_n_s_per_m": 180.0,
                "line_allowable_load_n": 1800.0,
                "load_distribution_skew": 0.25,
            },
            "optimization": {"seed": 42, "population_size": 24, "generations": 8},
        }
    )

    cd = estimate_cd_sprint1(scenario, model_preference="l2")

    for case in cases:
        trial = scenario.model_copy(deep=True)
        trial.deployment.reefing_ratio = float(case["reefing_ratio"])
        trial.deployment.deploy_velocity_m_s = float(case["deploy_velocity_m_s"])

        report = simulate_opening_load(trial, cd, calibrated=calibrated)
        observed = float(case["observed_peak_total_load_n"])
        sq_error_sum += (report.peak_total_load_n - observed) ** 2

    return math.sqrt(sq_error_sum / max(1, len(cases)))


def line_reliability_benchmark_rmse() -> float:
    cases = load_line_reliability_benchmark_cases()
    sq_error_sum = 0.0

    scenario = SimulationScenario.model_validate(
        {
            "rocket": {"dry_mass_kg": 14.0, "wet_mass_kg": 18.0, "reference_area_m2": 0.045},
            "parachute": {
                "canopy_type": "hemispherical",
                "diameter_m": 1.9,
                "vent_ratio": 0.08,
                "porosity": 0.05,
                "line_count": 16,
            },
            "environment": {
                "altitude_m": 450.0,
                "air_density_kg_m3": 1.17,
                "wind_speed_m_s": 4.0,
                "wind_gust_std_m_s": 1.2,
                "monte_carlo_samples": 64,
                "temperature_k": 286.0,
            },
            "deployment": {
                "deploy_velocity_m_s": 28.0,
                "inflation_time_s": 1.25,
                "reefing_ratio": 0.2,
            },
            "line_material": {
                "line_stiffness_n_per_m": 18000.0,
                "line_damping_n_s_per_m": 180.0,
                "line_allowable_load_n": 1800.0,
                "load_distribution_skew": 0.25,
            },
            "optimization": {"seed": 42, "population_size": 24, "generations": 8},
        }
    )

    for case in cases:
        trial = scenario.model_copy(deep=True)
        trial.line_material.material_name = cast(LineMaterialType, str(case["material_name"]))
        trial.line_material.deployment_cycles = int(case["deployment_cycles"])
        trial.line_material.line_allowable_load_n = float(case["line_allowable_load_n"])
        trial.deployment.deploy_velocity_m_s = float(case["deploy_velocity_m_s"])
        trial.deployment.reefing_ratio = float(case["reefing_ratio"])
        trial.environment.temperature_k = float(case["temperature_k"])

        cd = estimate_cd_sprint1(trial, model_preference="l2")
        report = simulate_opening_load(trial, cd)
        observed = float(case["observed_reliability_index"])
        sq_error_sum += (report.reliability_index - observed) ** 2

    return math.sqrt(sq_error_sum / max(1, len(cases)))


def estimate_cd(scenario: SimulationScenario) -> CdReport:
    density = resolve_air_density(scenario)
    velocity = scenario.deployment.deploy_velocity_m_s
    diameter = scenario.parachute.diameter_m
    calibration = scenario.cd_calibration

    cd = _l0_cd_value(
        canopy_type=scenario.parachute.canopy_type,
        vent_ratio=scenario.parachute.vent_ratio,
        porosity=scenario.parachute.porosity,
    )

    reynolds = density * velocity * diameter / SUTHERLAND_DYNAMIC_VISCOSITY
    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    uncertainty = 12.0

    if reynolds < calibration.l0_min_reynolds or reynolds > calibration.l0_max_reynolds:
        warnings.append("Reynolds number outside preferred L0 empirical calibration range.")
        confidence_class = "B"
        uncertainty = 20.0

    return CdReport(
        cd=cd,
        reynolds_number=reynolds,
        model_level="L0",
        confidence_class=confidence_class,
        uncertainty_pct=uncertainty,
        warnings=warnings,
    )


def estimate_cd_sprint1(
    scenario: SimulationScenario,
    model_preference: CdModelPreference = "auto",
) -> CdReport:
    l0_report = estimate_cd(scenario)
    reynolds = l0_report.reynolds_number
    calibration = scenario.cd_calibration

    warnings = list(l0_report.warnings)
    in_l1_domain = calibration.l1_min_reynolds <= reynolds <= calibration.l1_max_reynolds
    in_l2_domain = calibration.l2_min_reynolds <= reynolds <= calibration.l2_max_reynolds
    prefer_l1_or_l2 = model_preference in {"auto", "l1", "l2"}

    if not prefer_l1_or_l2:
        return l0_report

    if model_preference == "l1" and not in_l1_domain:
        warnings.append("Forced L1 request outside calibration Reynolds band.")
    if model_preference == "l2" and not in_l2_domain:
        warnings.append("Forced L2 request outside calibration Reynolds band.")

    if not in_l1_domain:
        return l0_report.model_copy(update={"warnings": warnings})

    bias = _l1_bias_by_canopy()
    canopy = scenario.parachute.canopy_type
    calibrated_cd = l0_report.cd * bias.get(canopy, 1.0)

    if canopy not in bias:
        warnings.append("No L1 calibration found for canopy type; fallback to L0 value.")
        return l0_report.model_copy(update={"warnings": warnings})

    wants_l2 = model_preference in {"auto", "l2"}
    if wants_l2 and in_l2_domain:
        l2_correction = _l2_reynolds_correction(canopy, reynolds)
        return CdReport(
            cd=calibrated_cd * l2_correction,
            reynolds_number=l0_report.reynolds_number,
            model_level="L2",
            confidence_class="A",
            uncertainty_pct=6.0,
            warnings=warnings,
        )

    return CdReport(
        cd=calibrated_cd,
        reynolds_number=l0_report.reynolds_number,
        model_level="L1",
        confidence_class="A",
        uncertainty_pct=9.0,
        warnings=warnings,
    )


def simulate_opening_load(
    scenario: SimulationScenario,
    cd: CdReport,
    calibrated: bool = True,
) -> LoadReport:
    density = resolve_air_density(scenario)
    velocity = scenario.deployment.deploy_velocity_m_s
    area = canopy_projected_area_m2(scenario.parachute.diameter_m, scenario.parachute.vent_ratio)

    dynamic_pressure = 0.5 * density * velocity * velocity
    material_name = scenario.line_material.material_name
    material_factors = LINE_MATERIAL_FACTORS.get(material_name, LINE_MATERIAL_FACTORS["nylon"])
    temp_c = scenario.environment.temperature_k - 273.15
    strain_rate_scale = 1.0 + 0.06 * math.log1p(max(0.0, velocity) / 15.0)
    thermal_strength_scale = max(0.72, min(1.08, 1.0 - 0.0018 * abs(temp_c - 20.0)))
    thermal_stiffness_scale = max(0.78, min(1.12, 1.0 - 0.0012 * (temp_c - 20.0)))

    line_stiffness = (
        scenario.line_material.line_stiffness_n_per_m
        * material_factors["stiffness_scale"]
        * thermal_stiffness_scale
    )
    line_damping = (
        scenario.line_material.line_damping_n_s_per_m
        * material_factors["damping_scale"]
        * (1.0 + 0.0015 * max(0.0, temp_c - 20.0))
    )
    allowable_line = (
        scenario.line_material.line_allowable_load_n
        * material_factors["strength_scale"]
        * thermal_strength_scale
        * strain_rate_scale
    )
    skew = scenario.line_material.load_distribution_skew

    line_extension_m = max(0.03, 0.06 * velocity / 30.0)
    snatch_load = (
        line_stiffness * line_extension_m
        + line_damping * velocity
    ) * (1.0 + 0.3 * scenario.deployment.reefing_ratio)

    inflation_factor = _inflation_factor_base(scenario.deployment.reefing_ratio)
    if calibrated:
        inflation_factor *= _opening_calibration_scale(scenario.deployment.reefing_ratio)
    inflation_peak = dynamic_pressure * area * cd.cd * inflation_factor
    inflation_peak *= 1.0 + 0.25 * scenario.parachute.porosity

    peak_total = max(snatch_load, inflation_peak)
    peak_line_avg = peak_total / scenario.parachute.line_count

    critical_line = peak_line_avg * (1.0 + skew)
    if scenario.parachute.line_count == 1:
        line_loads = [peak_total]
        critical_line = peak_total
    else:
        non_critical = (
            peak_total - critical_line
        ) / (scenario.parachute.line_count - 1)
        line_loads = [critical_line] + [non_critical] * (scenario.parachute.line_count - 1)

    total_duration = max(2.5, 2.0 + scenario.deployment.inflation_time_s)
    time_history = [
        0.0,
        0.15,
        0.35,
        0.35 + 0.5 * scenario.deployment.inflation_time_s,
        0.35 + scenario.deployment.inflation_time_s,
        total_duration,
    ]
    load_history = [
        0.0,
        snatch_load,
        0.75 * peak_total,
        inflation_peak,
        0.65 * peak_total,
        0.42 * peak_total,
    ]

    opening_impulse = 0.0
    for idx in range(1, len(time_history)):
        dt = time_history[idx] - time_history[idx - 1]
        opening_impulse += 0.5 * dt * (load_history[idx] + load_history[idx - 1])

    baseline_force = scenario.rocket.wet_mass_kg * 9.80665
    opening_shock_index = peak_total / max(1e-9, baseline_force)

    structural_margin = allowable_line / max(1e-9, critical_line)

    normalized_load = critical_line / max(1e-9, allowable_line)
    fatigue_reference_cycles = material_factors["fatigue_reference_cycles"]
    cycles_to_failure = fatigue_reference_cycles * max(0.12, normalized_load) ** -3.1
    fatigue_damage = scenario.line_material.deployment_cycles / max(1e-9, cycles_to_failure)
    reliability_index = math.exp(-fatigue_damage)

    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    uncertainty = 14.0
    if cd.confidence_class == "B":
        confidence_class = "B"
        uncertainty = 20.0
        warnings.append("Load confidence downgraded due to Cd model domain warning.")
    if structural_margin < 1.0:
        warnings.append("Structural margin below 1.0: line overload risk.")
        confidence_class = "B"
        uncertainty = max(uncertainty, 24.0)
    if fatigue_damage > 0.25:
        warnings.append("Fatigue damage index indicates elevated reuse risk.")
        confidence_class = "B"
        uncertainty = max(uncertainty, 22.0)

    return LoadReport(
        snatch_load_n=snatch_load,
        inflation_peak_load_n=inflation_peak,
        peak_total_load_n=peak_total,
        opening_impulse_n_s=opening_impulse,
        opening_shock_index=opening_shock_index,
        fatigue_damage_index=fatigue_damage,
        reliability_index=reliability_index,
        effective_line_allowable_load_n=allowable_line,
        peak_line_load_n=peak_line_avg,
        critical_line_load_n=critical_line,
        line_loads_n=line_loads,
        structural_margin_ratio=structural_margin,
        time_history_s=time_history,
        load_history_n=load_history,
        confidence_class=confidence_class,
        uncertainty_pct=uncertainty,
        warnings=warnings,
    )


def simulate_trajectory(scenario: SimulationScenario, cd: CdReport) -> TrajectoryReport:
    density = resolve_air_density(scenario)
    area = canopy_projected_area_m2(
        scenario.parachute.diameter_m,
        scenario.parachute.vent_ratio,
    )
    mass = scenario.rocket.wet_mass_kg

    terminal_velocity = math.sqrt((2.0 * mass * 9.80665) / (density * max(1e-9, cd.cd * area)))
    descent_time = scenario.environment.altitude_m / max(1e-6, 0.85 * terminal_velocity)
    drift_distance = scenario.environment.wind_speed_m_s * descent_time

    rng = random.Random(scenario.optimization.seed + 300)
    sample_drifts: list[float] = []
    sample_touchdown_velocities: list[float] = []
    for _ in range(scenario.environment.monte_carlo_samples):
        gust = rng.gauss(0.0, scenario.environment.wind_gust_std_m_s)
        sample_wind = max(0.0, scenario.environment.wind_speed_m_s + gust)
        sample_drifts.append(sample_wind * descent_time)
        touchdown_noise = rng.gauss(0.0, 0.04 * terminal_velocity)
        sample_touchdown_velocities.append(max(0.1, terminal_velocity + touchdown_noise))

    sample_drifts.sort()
    sample_touchdown_velocities.sort()

    p90_index = int(0.9 * (len(sample_drifts) - 1))
    p95_touchdown_index = int(0.95 * (len(sample_touchdown_velocities) - 1))
    drift_p90 = sample_drifts[p90_index]
    touchdown_p95 = sample_touchdown_velocities[p95_touchdown_index]

    landing_dispersion = 5.0 + 0.2 * drift_p90

    stability_index = 1.0 - (
        0.9 * scenario.parachute.vent_ratio + 0.4 * scenario.parachute.porosity
    )
    stability_index = max(0.0, min(1.0, stability_index))

    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    uncertainty = 15.0
    if stability_index < 0.35:
        warnings.append("Low stability index: investigate vent and porosity configuration.")
    if cd.confidence_class == "B":
        confidence_class = "B"
        uncertainty = 22.0

    return TrajectoryReport(
        terminal_velocity_m_s=terminal_velocity,
        descent_time_s=descent_time,
        drift_distance_m=drift_distance,
        drift_distance_p90_m=drift_p90,
        landing_dispersion_radius_m=landing_dispersion,
        touchdown_velocity_p95_m_s=touchdown_p95,
        stability_index=stability_index,
        confidence_class=confidence_class,
        uncertainty_pct=uncertainty,
        warnings=warnings,
    )


def analyze_stability(scenario: SimulationScenario) -> StabilityReport:
    vent_grid = [0.0, 0.04, 0.08, 0.12, 0.16, 0.20, 0.24, 0.28, 0.32]
    stability_values: list[float] = []

    for vent_ratio in vent_grid:
        value = 1.0 - (0.9 * vent_ratio + 0.4 * scenario.parachute.porosity)
        stability_values.append(max(0.0, min(1.0, value)))

    baseline = 1.0 - (
        0.9 * scenario.parachute.vent_ratio + 0.4 * scenario.parachute.porosity
    )
    baseline = max(0.0, min(1.0, baseline))

    min_stability = min(stability_values)
    max_stability = max(stability_values)

    target = 0.55
    best_index = min(
        range(len(vent_grid)),
        key=lambda idx: abs(stability_values[idx] - target),
    )
    recommended_vent = vent_grid[best_index]

    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    uncertainty = 14.0

    if baseline < 0.35:
        warnings.append("Baseline stability is low for current vent and porosity settings.")
        confidence_class = "B"
        uncertainty = 20.0

    return StabilityReport(
        baseline_stability_index=baseline,
        min_stability_index=min_stability,
        max_stability_index=max_stability,
        recommended_vent_ratio=recommended_vent,
        vent_ratio_grid=vent_grid,
        stability_grid=stability_values,
        confidence_class=confidence_class,
        uncertainty_pct=uncertainty,
        warnings=warnings,
    )


def simulate_attitude_dynamics(
    scenario: SimulationScenario,
    trajectory: TrajectoryReport,
) -> AttitudeReport:
    vent = scenario.parachute.vent_ratio
    porosity = scenario.parachute.porosity
    gust_std = scenario.environment.wind_gust_std_m_s
    wind = scenario.environment.wind_speed_m_s

    natural_frequency_hz = 0.45 + 0.85 * (1.0 - vent) - 0.25 * porosity
    natural_frequency_hz = max(0.15, natural_frequency_hz)

    damping_ratio = 0.20 + 0.55 * vent + 0.20 * porosity
    damping_ratio = max(0.08, min(1.10, damping_ratio))

    settling_time_s = 4.0 / max(1e-6, damping_ratio * 2.0 * math.pi * natural_frequency_hz)

    gust_factor = gust_std / max(1.0, wind + 0.6)
    max_swing_angle = 4.0 + 42.0 * gust_factor / (1.0 + 2.2 * damping_ratio)
    max_swing_angle = min(35.0, max(1.0, max_swing_angle))

    yaw_rate_p95 = 2.2 * max_swing_angle / max(0.2, settling_time_s)

    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    uncertainty = 16.0

    if trajectory.stability_index < 0.35:
        warnings.append("Low stability index may amplify attitude excursions.")
        confidence_class = "B"
        uncertainty = 24.0
    if gust_std > 4.0:
        warnings.append("High gust standard deviation increases attitude uncertainty.")
        uncertainty = max(uncertainty, 22.0)

    return AttitudeReport(
        natural_frequency_hz=natural_frequency_hz,
        damping_ratio=damping_ratio,
        settling_time_s=settling_time_s,
        max_swing_angle_deg=max_swing_angle,
        yaw_rate_p95_deg_s=yaw_rate_p95,
        confidence_class=confidence_class,
        uncertainty_pct=uncertainty,
        warnings=warnings,
    )
