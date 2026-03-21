from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

CanopyType = Literal["hemispherical", "conical", "cruciform", "ring_slot", "ribbon"]
CdModelPreference = Literal["auto", "l0", "l1", "l2"]
LineMaterialType = Literal["nylon", "kevlar", "dyneema"]
DensityModelType = Literal["isa", "isa_temperature_adjusted"]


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
    density_model: DensityModelType = "isa"
    air_density_kg_m3: float | None = Field(default=None, gt=0)
    wind_speed_m_s: float = Field(ge=0)
    wind_gust_std_m_s: float = Field(default=1.0, ge=0)
    monte_carlo_samples: int = Field(default=64, ge=8, le=1024)
    temperature_k: float = Field(default=288.15, gt=0)


class DeploymentProfile(BaseModel):
    deploy_velocity_m_s: float = Field(gt=0)
    inflation_time_s: float = Field(default=1.2, gt=0)
    reefing_ratio: float = Field(default=0.2, ge=0, le=0.8)


class LineMaterialProfile(BaseModel):
    material_name: LineMaterialType = "nylon"
    line_stiffness_n_per_m: float = Field(default=18000.0, gt=0)
    line_damping_n_s_per_m: float = Field(default=180.0, gt=0)
    line_allowable_load_n: float = Field(default=1800.0, gt=0)
    load_distribution_skew: float = Field(default=0.25, ge=0, le=0.8)
    deployment_cycles: int = Field(default=1, ge=1, le=1_000_000)


class OptimizationConfig(BaseModel):
    seed: int = 42
    population_size: int = Field(default=24, ge=8, le=512)
    generations: int = Field(default=8, ge=1, le=200)


class CdCalibrationConfig(BaseModel):
    l0_min_reynolds: float = Field(default=5.0e4, gt=0)
    l0_max_reynolds: float = Field(default=2.0e6, gt=0)
    l1_min_reynolds: float = Field(default=8.0e4, gt=0)
    l1_max_reynolds: float = Field(default=1.5e6, gt=0)
    l2_min_reynolds: float = Field(default=1.0e5, gt=0)
    l2_max_reynolds: float = Field(default=8.0e5, gt=0)


class SimulationScenario(BaseModel):
    rocket: RocketConfig
    parachute: ParachuteGeometry
    environment: EnvironmentProfile
    deployment: DeploymentProfile
    line_material: LineMaterialProfile = LineMaterialProfile()
    optimization: OptimizationConfig = OptimizationConfig()
    cd_calibration: CdCalibrationConfig = CdCalibrationConfig()


class CdReport(BaseModel):
    cd: float
    reynolds_number: float
    model_level: Literal["L0", "L1", "L2"]
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class LoadReport(BaseModel):
    snatch_load_n: float
    inflation_peak_load_n: float
    peak_total_load_n: float
    opening_impulse_n_s: float
    opening_shock_index: float
    fatigue_damage_index: float
    reliability_index: float
    effective_line_allowable_load_n: float
    peak_line_load_n: float
    critical_line_load_n: float
    line_loads_n: list[float]
    structural_margin_ratio: float
    time_history_s: list[float]
    load_history_n: list[float]
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class TrajectoryReport(BaseModel):
    terminal_velocity_m_s: float
    descent_time_s: float
    drift_distance_m: float
    drift_distance_p90_m: float
    landing_dispersion_radius_m: float
    touchdown_velocity_p95_m_s: float
    stability_index: float
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class StabilityReport(BaseModel):
    baseline_stability_index: float
    min_stability_index: float
    max_stability_index: float
    recommended_vent_ratio: float
    vent_ratio_grid: list[float]
    stability_grid: list[float]
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class AttitudeReport(BaseModel):
    natural_frequency_hz: float
    damping_ratio: float
    settling_time_s: float
    max_swing_angle_deg: float
    yaw_rate_p95_deg_s: float
    confidence_class: Literal["A", "B"]
    uncertainty_pct: float
    warnings: list[str]


class CandidateReport(BaseModel):
    diameter_m: float
    vent_ratio: float
    porosity: float
    line_count: int
    objective_score: float


class ParetoCandidateReport(BaseModel):
    diameter_m: float
    vent_ratio: float
    porosity: float
    line_count: int
    critical_line_load_n: float
    touchdown_velocity_p95_m_s: float
    drift_distance_p90_m: float
    structural_margin_ratio: float
    weighted_score: float


class OptimizationReport(BaseModel):
    seed: int
    feasible_candidates: list[CandidateReport]
    pareto_front: list[ParetoCandidateReport] = []


class MeshQualityReport(BaseModel):
    min_triangle_angle_deg: float
    max_aspect_ratio: float
    boundary_edges: int
    non_manifold_edges: int
    cfd_ready: bool
    warnings: list[str]


class MeshGenerationReport(BaseModel):
    canopy_type: CanopyType
    radial_segments: int
    circumferential_segments: int
    vertex_count: int
    face_count: int
    obj_path: str
    quality: MeshQualityReport


class CfdFsiExchangeReport(BaseModel):
    mesh_obj_path: str
    exchange_json_path: str
    cd_model_level: Literal["L0", "L1", "L2"]
    reference_cd: float
    reynolds_number: float
    line_stiffness_n_per_m: float
    line_damping_n_s_per_m: float
    inflation_time_s: float
    warnings: list[str]


class NativeKernelBenchmarkReport(BaseModel):
    kernel_name: str
    samples: int
    rmse_n: float
    max_relative_error_pct: float
    speedup_ratio: float
    speedup_target_ratio: float
    meets_accuracy_target: bool
    meets_speedup_target: bool
    accuracy_target_relative_error_pct: float
    warnings: list[str]


class CampaignSampleReport(BaseModel):
    seed: int
    peak_total_load_n: float
    structural_margin_ratio: float
    drift_distance_p90_m: float
    touchdown_velocity_p95_m_s: float
    reliability_index: float
    confidence_class: Literal["A", "B"]


class MissionRiskSummaryReport(BaseModel):
    sample_count: int
    p50_peak_total_load_n: float
    p95_peak_total_load_n: float
    p95_drift_distance_m: float
    p95_touchdown_velocity_m_s: float
    mean_structural_margin_ratio: float
    mean_reliability_index: float
    overload_risk_probability: float
    hard_touchdown_risk_probability: float
    confidence_class: Literal["A", "B"]
    warnings: list[str]


class MissionCampaignReport(BaseModel):
    baseline_seed: int
    seeds_evaluated: int
    samples: list[CampaignSampleReport]
    risk_summary: MissionRiskSummaryReport
    output_json_path: str | None = None


class ValidationCheckReport(BaseModel):
    name: str
    measured_value: float
    threshold_value: float
    comparator: Literal["le", "ge"]
    passed: bool


class HighFidelityValidationReport(BaseModel):
    cd_reference_cases: int
    line_reliability_reference_cases: int
    checks: list[ValidationCheckReport]
    all_passed: bool


class LibraryQualificationReport(BaseModel):
    generated_at_utc: str
    libraries: dict[str, str]
    validation: HighFidelityValidationReport
    release_blocked: bool
    warnings: list[str]


class MonotonicValidationReport(BaseModel):
    checks: list[ValidationCheckReport]
    all_passed: bool


class DriftMetricReport(BaseModel):
    name: str
    baseline_value: float
    current_value: float
    absolute_drift_pct: float
    threshold_pct: float
    passed: bool


class DriftAuditReport(BaseModel):
    baseline_path: str
    metrics: list[DriftMetricReport]
    all_passed: bool
    warnings: list[str]


class ValidationBaselineReport(BaseModel):
    baseline_path: str
    metrics: dict[str, float]


class CommandBudgetReport(BaseModel):
    command_name: str
    duration_s: float
    threshold_s: float
    passed: bool


class CliPerformanceBudgetReport(BaseModel):
    checks: list[CommandBudgetReport]
    all_passed: bool


class BranchCoverageItemReport(BaseModel):
    file_path: str
    branch_coverage_pct: float
    threshold_pct: float
    passed: bool


class BranchCoverageGateReport(BaseModel):
    coverage_xml_path: str
    checks: list[BranchCoverageItemReport]
    all_passed: bool
    warnings: list[str]


class MemoryBudgetItemReport(BaseModel):
    check_name: str
    peak_memory_mb: float
    threshold_mb: float
    passed: bool


class MemoryBudgetGateReport(BaseModel):
    checks: list[MemoryBudgetItemReport]
    all_passed: bool


class NumericalStabilityItemReport(BaseModel):
    scenario_name: str
    all_finite: bool
    within_bounds: bool
    passed: bool
    warnings: list[str]


class NumericalStabilityGateReport(BaseModel):
    checks: list[NumericalStabilityItemReport]
    all_passed: bool


class DeterminismItemReport(BaseModel):
    check_name: str
    max_relative_drift: float
    tolerance: float
    passed: bool
    warnings: list[str]


class DeterminismGateReport(BaseModel):
    checks: list[DeterminismItemReport]
    all_passed: bool


class EnvironmentFingerprintReport(BaseModel):
    generated_at_utc: str
    python_version: str
    python_executable: str
    python_implementation: str
    platform: str
    machine: str
    container_runtime: str
    container_image: str
    dependencies: dict[str, str]


class GoNoGoItemReport(BaseModel):
    item_name: str
    passed: bool
    details: str


class ReleaseCandidateSignoffReport(BaseModel):
    generated_at_utc: str
    frozen_baseline_path: str
    output_path: str
    quality_gate_passed: bool
    sonar_gate_passed: bool
    physics_gate_passed: bool
    performance_gate_passed: bool
    reproducibility_gate_passed: bool
    all_passed: bool
    checklist: list[GoNoGoItemReport]
    branch_coverage: BranchCoverageGateReport
    high_fidelity_validation: HighFidelityValidationReport
    monotonic_validation: MonotonicValidationReport
    drift_audit: DriftAuditReport
    cli_performance: CliPerformanceBudgetReport
    memory_budget: MemoryBudgetGateReport
    numerical_stability: NumericalStabilityGateReport
    determinism: DeterminismGateReport
    environment_fingerprint: EnvironmentFingerprintReport
    warnings: list[str]


class PipelineReport(BaseModel):
    cd: CdReport
    loads: LoadReport
    trajectory: TrajectoryReport
    stability: StabilityReport
    attitude: AttitudeReport
    optimization: OptimizationReport
