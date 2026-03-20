from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

CanopyType = Literal["hemispherical", "conical", "cruciform", "ring_slot", "ribbon"]
CdModelPreference = Literal["auto", "l0", "l1"]


class RocketConfig(BaseModel):
    dry_mass_kg: float = Field(gt=0)
    wet_mass_kg: float = Field(gt=0)
    reference_area_m2: float = Field(gt=0)


class ParachuteGeometry(BaseModel):
    canopy_type: CanopyType
    diameter_m: float = Field(gt=0)
    vent_ratio: float = Field(ge=0, le=0.6)
    porosity: float = Field(ge=0, le=0.5)
    line_count: int = Field(ge=3, le=64)


class EnvironmentProfile(BaseModel):
    altitude_m: float = Field(ge=0)
    air_density_kg_m3: float | None = Field(default=None, gt=0)
    wind_speed_m_s: float = Field(ge=0)
    temperature_k: float = Field(default=288.15, gt=0)


class DeploymentProfile(BaseModel):
    deploy_velocity_m_s: float = Field(gt=0)


class OptimizationConfig(BaseModel):
    seed: int = 42
    population_size: int = Field(default=24, ge=8, le=512)
    generations: int = Field(default=8, ge=1, le=200)


class SimulationScenario(BaseModel):
    rocket: RocketConfig
    parachute: ParachuteGeometry
    environment: EnvironmentProfile
    deployment: DeploymentProfile
    optimization: OptimizationConfig = OptimizationConfig()


class CdReport(BaseModel):
    cd: float
    reynolds_number: float
    model_level: Literal["L0", "L1"]
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class LoadReport(BaseModel):
    peak_total_load_n: float
    peak_line_load_n: float
    time_history_s: list[float]
    load_history_n: list[float]
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class TrajectoryReport(BaseModel):
    terminal_velocity_m_s: float
    descent_time_s: float
    drift_distance_m: float
    landing_dispersion_radius_m: float
    stability_index: float
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class CandidateReport(BaseModel):
    diameter_m: float
    vent_ratio: float
    porosity: float
    line_count: int
    objective_score: float


class OptimizationReport(BaseModel):
    seed: int
    feasible_candidates: list[CandidateReport]


class PipelineReport(BaseModel):
    cd: CdReport
    loads: LoadReport
    trajectory: TrajectoryReport
    optimization: OptimizationReport
