from __future__ import annotations

from datetime import UTC, datetime
from importlib.metadata import version

from simulator.models import (
    HighFidelityValidationReport,
    LibraryQualificationReport,
    ValidationCheckReport,
)
from simulator.physics import (
    cd_benchmark_rmse,
    line_reliability_benchmark_rmse,
    load_cd_benchmark_cases,
    load_line_reliability_benchmark_cases,
    opening_load_benchmark_rmse,
)


def _check_le(name: str, measured: float, threshold: float) -> ValidationCheckReport:
    return ValidationCheckReport(
        name=name,
        measured_value=measured,
        threshold_value=threshold,
        comparator="le",
        passed=measured <= threshold,
    )


def _check_ge(name: str, measured: float, threshold: float) -> ValidationCheckReport:
    return ValidationCheckReport(
        name=name,
        measured_value=measured,
        threshold_value=threshold,
        comparator="ge",
        passed=measured >= threshold,
    )


def run_high_fidelity_validation() -> HighFidelityValidationReport:
    cd_cases = load_cd_benchmark_cases()
    line_cases = load_line_reliability_benchmark_cases()

    rmse_l1 = cd_benchmark_rmse("l1")
    rmse_l2 = cd_benchmark_rmse("l2")
    opening_uncalibrated = opening_load_benchmark_rmse(calibrated=False)
    opening_calibrated = opening_load_benchmark_rmse(calibrated=True)
    line_reliability_rmse = line_reliability_benchmark_rmse()

    checks = [
        _check_ge("cd_reference_case_count", float(len(cd_cases)), 12.0),
        _check_ge("line_reliability_reference_case_count", float(len(line_cases)), 6.0),
        _check_le("cd_l2_rmse", rmse_l2, rmse_l1),
        _check_le("opening_calibrated_rmse", opening_calibrated, opening_uncalibrated),
        _check_le("line_reliability_rmse", line_reliability_rmse, 0.20),
    ]

    all_passed = all(item.passed for item in checks)

    return HighFidelityValidationReport(
        cd_reference_cases=len(cd_cases),
        line_reliability_reference_cases=len(line_cases),
        checks=checks,
        all_passed=all_passed,
    )


def run_library_requalification() -> LibraryQualificationReport:
    validation = run_high_fidelity_validation()

    libs = {
        "pydantic": version("pydantic"),
        "PyYAML": version("PyYAML"),
    }

    warnings: list[str] = []
    if not validation.all_passed:
        warnings.append("Validation checks failed; scientific library qualification blocked.")

    return LibraryQualificationReport(
        generated_at_utc=datetime.now(UTC).isoformat(),
        libraries=libs,
        validation=validation,
        release_blocked=not validation.all_passed,
        warnings=warnings,
    )
