from __future__ import annotations

import math
import random
import subprocess
import time
from pathlib import Path

from simulator.models import LineMaterialType, NativeKernelBenchmarkReport, SimulationScenario
from simulator.physics import (
    LINE_MATERIAL_FACTORS,
    _inflation_factor_base,
    _opening_calibration_scale,
    canopy_projected_area_m2,
    compute_density_isa,
    estimate_cd_sprint1,
)


def _native_source_path() -> Path:
    return Path(__file__).resolve().parents[2] / "native" / "opening_load_kernel.cpp"


def _native_binary_path() -> Path:
    return Path(__file__).resolve().parents[2] / "build" / "native" / "opening_load_kernel"


def _campaign_native_source_path() -> Path:
    return Path(__file__).resolve().parents[2] / "native" / "campaign_propagation_kernel.cpp"


def _campaign_native_binary_path() -> Path:
    return Path(__file__).resolve().parents[2] / "build" / "native" / "campaign_propagation_kernel"


def build_native_opening_kernel() -> Path:
    source = _native_source_path()
    binary = _native_binary_path()
    binary.parent.mkdir(parents=True, exist_ok=True)

    rebuild = not binary.exists() or source.stat().st_mtime > binary.stat().st_mtime
    if not rebuild:
        return binary

    subprocess.run(
        ["g++", "-O3", "-std=c++17", str(source), "-o", str(binary)],
        check=True,
        text=True,
        capture_output=True,
    )
    return binary


def build_native_campaign_kernel() -> Path:
    source = _campaign_native_source_path()
    binary = _campaign_native_binary_path()
    binary.parent.mkdir(parents=True, exist_ok=True)

    rebuild = not binary.exists() or source.stat().st_mtime > binary.stat().st_mtime
    if not rebuild:
        return binary

    subprocess.run(
        ["g++", "-O3", "-std=c++17", str(source), "-o", str(binary)],
        check=True,
        text=True,
        capture_output=True,
    )
    return binary


def _opening_inputs_from_scenario(
    scenario: SimulationScenario,
    calibrated: bool,
) -> tuple[float, float, float, float, float, float, float, float, float, float]:
    density = scenario.environment.air_density_kg_m3 or compute_density_isa(
        scenario.environment.altitude_m
    )
    velocity = scenario.deployment.deploy_velocity_m_s
    area = canopy_projected_area_m2(scenario.parachute.diameter_m, scenario.parachute.vent_ratio)
    cd = estimate_cd_sprint1(scenario, model_preference="l2").cd
    reefing_ratio = scenario.deployment.reefing_ratio
    porosity = scenario.parachute.porosity

    material = LINE_MATERIAL_FACTORS[scenario.line_material.material_name]
    temp_c = scenario.environment.temperature_k - 273.15
    thermal_stiffness_scale = max(0.78, min(1.12, 1.0 - 0.0012 * (temp_c - 20.0)))

    line_stiffness = (
        scenario.line_material.line_stiffness_n_per_m
        * material["stiffness_scale"]
        * thermal_stiffness_scale
    )
    line_damping = (
        scenario.line_material.line_damping_n_s_per_m
        * material["damping_scale"]
        * (1.0 + 0.0015 * max(0.0, temp_c - 20.0))
    )

    inflation_scale = 1.0
    if calibrated:
        inflation_scale = _opening_calibration_scale(reefing_ratio)

    line_extension_m = max(0.03, 0.06 * velocity / 30.0)
    return (
        density,
        velocity,
        area,
        cd,
        reefing_ratio,
        porosity,
        line_stiffness,
        line_damping,
        inflation_scale,
        line_extension_m,
    )


def _python_peak_total(
    inputs: tuple[float, float, float, float, float, float, float, float, float, float],
) -> float:
    (
        density,
        velocity,
        area,
        cd,
        reefing_ratio,
        porosity,
        line_stiffness,
        line_damping,
        inflation_scale,
        line_extension_m,
    ) = inputs

    snatch_load = (
        line_stiffness * line_extension_m + line_damping * velocity
    ) * (1.0 + 0.3 * reefing_ratio)
    dynamic_pressure = 0.5 * density * velocity * velocity
    inflation_peak = (
        dynamic_pressure
        * area
        * cd
        * _inflation_factor_base(reefing_ratio)
        * inflation_scale
    )
    inflation_peak *= 1.0 + 0.25 * porosity
    return max(snatch_load, inflation_peak)


def _native_peak_total(
    binary: Path,
    inputs: tuple[float, float, float, float, float, float, float, float, float, float],
) -> float:
    args = [str(binary), *[f"{value:.12f}" for value in inputs]]
    process = subprocess.run(args, check=True, text=True, capture_output=True)
    return float(process.stdout.strip())


def run_native_kernel_benchmark(samples: int, seed: int = 42) -> NativeKernelBenchmarkReport:
    sample_count = max(8, samples)
    binary = build_native_opening_kernel()
    rng = random.Random(seed)

    baseline = SimulationScenario.model_validate(
        {
            "rocket": {"dry_mass_kg": 13.0, "wet_mass_kg": 18.5, "reference_area_m2": 0.045},
            "parachute": {
                "canopy_type": "hemispherical",
                "diameter_m": 1.9,
                "vent_ratio": 0.08,
                "porosity": 0.05,
                "line_count": 16,
            },
            "environment": {
                "altitude_m": 500.0,
                "air_density_kg_m3": 1.15,
                "wind_speed_m_s": 4.0,
                "wind_gust_std_m_s": 1.2,
                "monte_carlo_samples": 64,
                "temperature_k": 288.0,
            },
            "deployment": {
                "deploy_velocity_m_s": 28.0,
                "inflation_time_s": 1.2,
                "reefing_ratio": 0.2,
            },
            "line_material": {
                "material_name": "nylon",
                "line_stiffness_n_per_m": 18000.0,
                "line_damping_n_s_per_m": 180.0,
                "line_allowable_load_n": 1800.0,
                "load_distribution_skew": 0.25,
                "deployment_cycles": 50,
            },
            "optimization": {"seed": 42, "population_size": 24, "generations": 8},
        }
    )

    sq_error = 0.0
    max_rel_error = 0.0
    python_elapsed = 0.0
    native_elapsed = 0.0

    materials: list[LineMaterialType] = ["nylon", "kevlar", "dyneema"]

    for _ in range(sample_count):
        trial = baseline.model_copy(deep=True)
        trial.deployment.deploy_velocity_m_s = rng.uniform(20.0, 38.0)
        trial.deployment.reefing_ratio = rng.uniform(0.05, 0.55)
        trial.parachute.porosity = rng.uniform(0.01, 0.16)
        trial.parachute.vent_ratio = rng.uniform(0.02, 0.24)
        trial.environment.temperature_k = rng.uniform(263.0, 313.0)
        trial.line_material.material_name = rng.choice(materials)

        inputs = _opening_inputs_from_scenario(trial, calibrated=True)

        t0 = time.perf_counter()
        python_peak = _python_peak_total(inputs)
        python_elapsed += time.perf_counter() - t0

        t1 = time.perf_counter()
        native_peak = _native_peak_total(binary, inputs)
        native_elapsed += time.perf_counter() - t1

        error = native_peak - python_peak
        sq_error += error * error
        rel_error = abs(error) / max(1e-9, abs(python_peak))
        max_rel_error = max(max_rel_error, rel_error)

    rmse = math.sqrt(sq_error / sample_count)
    speedup = python_elapsed / max(1e-9, native_elapsed)
    max_rel_error_pct = 100.0 * max_rel_error
    target_pct = 1.0
    speedup_target = 1.05

    warnings: list[str] = []
    if max_rel_error_pct > target_pct:
        warnings.append("Native kernel exceeded relative error target envelope.")
    if speedup < speedup_target:
        warnings.append("Native kernel speedup is below expected threshold.")

    return NativeKernelBenchmarkReport(
        kernel_name="opening_load_kernel",
        samples=sample_count,
        rmse_n=rmse,
        max_relative_error_pct=max_rel_error_pct,
        speedup_ratio=speedup,
        speedup_target_ratio=speedup_target,
        meets_accuracy_target=max_rel_error_pct <= target_pct,
        meets_speedup_target=speedup >= speedup_target,
        accuracy_target_relative_error_pct=target_pct,
        warnings=warnings,
    )


def _lcg_next(state: int) -> int:
    return (6364136223846793005 * state + 1442695040888963407) % (2**64)


def _lcg_unit(state: int) -> float:
    return state / float(2**64)


def _python_campaign_loop(
    *,
    seed: int,
    samples: int,
    base_wind: float,
    base_gust: float,
    base_velocity: float,
    descent_time: float,
) -> tuple[float, float, float]:
    state = seed % (2**64)
    peak_drift = 0.0
    peak_touchdown = 0.0
    accum_velocity = 0.0

    for _ in range(samples):
        state = _lcg_next(state)
        r1 = _lcg_unit(state)
        state = _lcg_next(state)
        r2 = _lcg_unit(state)
        state = _lcg_next(state)
        r3 = _lcg_unit(state)

        wind_factor = 0.88 + 0.27 * r1
        gust_factor = 0.82 + 0.40 * r2
        velocity_factor = 0.91 + 0.20 * r3

        sample_wind = max(0.0, base_wind * wind_factor + 0.35 * base_gust * gust_factor)
        sample_velocity = max(0.05, base_velocity * velocity_factor)
        sample_drift = sample_wind * descent_time
        touchdown = 0.82 * sample_velocity

        peak_drift = max(peak_drift, sample_drift)
        peak_touchdown = max(peak_touchdown, touchdown)
        accum_velocity += sample_velocity

    mean_velocity = accum_velocity / max(1, samples)
    return peak_drift, peak_touchdown, mean_velocity


def _native_campaign_loop(
    *,
    binary: Path,
    seed: int,
    samples: int,
    base_wind: float,
    base_gust: float,
    base_velocity: float,
    descent_time: float,
) -> tuple[float, float, float]:
    args = [
        str(binary),
        str(seed),
        str(samples),
        f"{base_wind:.12f}",
        f"{base_gust:.12f}",
        f"{base_velocity:.12f}",
        f"{descent_time:.12f}",
    ]
    process = subprocess.run(args, check=True, text=True, capture_output=True)
    values = process.stdout.strip().split()
    return float(values[0]), float(values[1]), float(values[2])


def run_native_campaign_benchmark(samples: int, seed: int = 42) -> NativeKernelBenchmarkReport:
    sample_count = max(10_000, samples)
    base_wind = 4.2
    base_gust = 1.3
    base_velocity = 6.4
    descent_time = 52.0

    binary = build_native_campaign_kernel()

    t0 = time.perf_counter()
    py_drift, py_touchdown, py_mean_v = _python_campaign_loop(
        seed=seed,
        samples=sample_count,
        base_wind=base_wind,
        base_gust=base_gust,
        base_velocity=base_velocity,
        descent_time=descent_time,
    )
    python_elapsed = time.perf_counter() - t0

    t1 = time.perf_counter()
    nat_drift, nat_touchdown, nat_mean_v = _native_campaign_loop(
        binary=binary,
        seed=seed,
        samples=sample_count,
        base_wind=base_wind,
        base_gust=base_gust,
        base_velocity=base_velocity,
        descent_time=descent_time,
    )
    native_elapsed = time.perf_counter() - t1

    diffs = [
        nat_drift - py_drift,
        nat_touchdown - py_touchdown,
        nat_mean_v - py_mean_v,
    ]
    refs = [max(1e-9, abs(py_drift)), max(1e-9, abs(py_touchdown)), max(1e-9, abs(py_mean_v))]

    rmse = math.sqrt(sum(value * value for value in diffs) / len(diffs))
    max_rel_error_pct = 100.0 * max(
        abs(delta) / ref for delta, ref in zip(diffs, refs, strict=False)
    )
    speedup = python_elapsed / max(1e-9, native_elapsed)
    accuracy_target = 1.0
    speedup_target = 1.20

    warnings: list[str] = []
    if max_rel_error_pct > accuracy_target:
        warnings.append("Campaign native kernel exceeded relative error target envelope.")
    if speedup < speedup_target:
        warnings.append("Campaign native kernel speedup is below required threshold.")

    return NativeKernelBenchmarkReport(
        kernel_name="campaign_propagation_kernel",
        samples=sample_count,
        rmse_n=rmse,
        max_relative_error_pct=max_rel_error_pct,
        speedup_ratio=speedup,
        speedup_target_ratio=speedup_target,
        meets_accuracy_target=max_rel_error_pct <= accuracy_target,
        meets_speedup_target=speedup >= speedup_target,
        accuracy_target_relative_error_pct=accuracy_target,
        warnings=warnings,
    )
