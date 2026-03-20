from __future__ import annotations

import math
from typing import Literal

from simulator.models import CdReport, LoadReport, SimulationScenario, TrajectoryReport

SEA_LEVEL_DENSITY = 1.225
SUTHERLAND_DYNAMIC_VISCOSITY = 1.8e-5

BASE_CD_BY_CANOPY: dict[str, float] = {
    "hemispherical": 1.50,
    "conical": 1.35,
    "cruciform": 1.10,
    "ring_slot": 1.60,
    "ribbon": 1.25,
}


def compute_density_isa(altitude_m: float) -> float:
    exponent = 4.25588
    base = max(0.02, 1.0 - 2.25577e-5 * altitude_m)
    return float(SEA_LEVEL_DENSITY * (base**exponent))


def canopy_projected_area_m2(diameter_m: float, vent_ratio: float) -> float:
    radius = diameter_m / 2.0
    gross = math.pi * radius * radius
    vent_area = gross * vent_ratio * vent_ratio
    return max(1e-9, gross - vent_area)


def estimate_cd(scenario: SimulationScenario) -> CdReport:
    density = (
        scenario.environment.air_density_kg_m3
        or compute_density_isa(scenario.environment.altitude_m)
    )
    velocity = scenario.deployment.deploy_velocity_m_s
    diameter = scenario.parachute.diameter_m

    base_cd = BASE_CD_BY_CANOPY[scenario.parachute.canopy_type]
    vent_correction = 1.0 - 0.35 * scenario.parachute.vent_ratio
    porosity_correction = 1.0 - 0.45 * scenario.parachute.porosity
    cd = base_cd * vent_correction * porosity_correction

    reynolds = density * velocity * diameter / SUTHERLAND_DYNAMIC_VISCOSITY
    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    uncertainty = 12.0

    if reynolds < 5e4 or reynolds > 2e6:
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


def simulate_opening_load(scenario: SimulationScenario, cd: CdReport) -> LoadReport:
    density = (
        scenario.environment.air_density_kg_m3
        or compute_density_isa(scenario.environment.altitude_m)
    )
    velocity = scenario.deployment.deploy_velocity_m_s
    area = canopy_projected_area_m2(scenario.parachute.diameter_m, scenario.parachute.vent_ratio)

    dynamic_pressure = 0.5 * density * velocity * velocity
    opening_factor = 1.8
    peak_total = dynamic_pressure * area * cd.cd * opening_factor
    peak_total *= 1.0 + 0.3 * scenario.parachute.porosity
    peak_line = 1.25 * peak_total / scenario.parachute.line_count

    time_history = [0.0, 0.2, 0.4, 0.8, 1.2, 2.0]
    load_history = [
        0.0,
        0.65 * peak_total,
        peak_total,
        0.72 * peak_total,
        0.55 * peak_total,
        0.40 * peak_total,
    ]

    warnings: list[str] = []
    confidence_class: Literal["A", "B"] = "A"
    uncertainty = 18.0
    if cd.confidence_class == "B":
        confidence_class = "B"
        uncertainty = 24.0
        warnings.append("Load confidence downgraded due to Cd model domain warning.")

    return LoadReport(
        peak_total_load_n=peak_total,
        peak_line_load_n=peak_line,
        time_history_s=time_history,
        load_history_n=load_history,
        confidence_class=confidence_class,
        uncertainty_pct=uncertainty,
        warnings=warnings,
    )


def simulate_trajectory(scenario: SimulationScenario, cd: CdReport) -> TrajectoryReport:
    density = (
        scenario.environment.air_density_kg_m3
        or compute_density_isa(scenario.environment.altitude_m)
    )
    area = canopy_projected_area_m2(
        scenario.parachute.diameter_m,
        scenario.parachute.vent_ratio,
    )
    mass = scenario.rocket.wet_mass_kg

    terminal_velocity = math.sqrt((2.0 * mass * 9.80665) / (density * max(1e-9, cd.cd * area)))
    descent_time = scenario.environment.altitude_m / max(1e-6, 0.85 * terminal_velocity)
    drift_distance = scenario.environment.wind_speed_m_s * descent_time
    landing_dispersion = 5.0 + 0.2 * drift_distance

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
        landing_dispersion_radius_m=landing_dispersion,
        stability_index=stability_index,
        confidence_class=confidence_class,
        uncertainty_pct=uncertainty,
        warnings=warnings,
    )
