# Architecture and Stack Decision

**Version**: 1.0
**Date**: March 20, 2026

---

## 1. Goal

Define the software architecture and language/tooling decisions balancing:

- physical rigor
- reproducibility
- implementation speed
- computational performance

---

## 2. Architecture Overview

```text
CLI / Scenario Runner
        |
        v
Model Orchestrator (workflow + fidelity manager)
        |
        +--> Geometry/Mesh Module
        +--> Atmosphere/Wind Module
        +--> Aerodynamic Module (Cd)
        +--> Line/Structure Load Module
        +--> Trajectory Module
        +--> Optimization Module (GA)
        |
        v
Validation + Uncertainty Reporter
```

---

## 3. Language Decision

### Final Recommendation

- **Primary orchestration layer**: Python
- **Native kernel layer for critical physics**: C++ (mandatory when thresholds are exceeded)
- **CFD/FSI external ecosystem**: OpenFOAM or SU2 via adapters

### Why Not Fortran-First

Fortran remains strong in HPC numerics, but for this project Python + optional C++ provides better ecosystem integration, testing automation, LLM productivity, and maintainability while preserving performance for hotspots.

### When Fortran Is Allowed

Only for specific kernels where benchmark evidence shows clear advantage and maintainability remains acceptable via wrappers and tests.

### Python vs C++ Policy (Non-negotiable)

Python is not the final authority for numerical throughput or long-horizon campaign execution.

Native C++ kernels become mandatory for modules that satisfy any condition below:

1. runtime contribution > 35% in representative mission profile,
2. numerical stiffness requiring tighter deterministic control,
3. Monte Carlo campaign scale where Python-only runtime violates budget.

Every C++ kernel must expose a Python interface and pass numerical equivalence tests against the validated reference model.

---

## 4. Candidate Libraries

### Core Scientific

- `numpy`, `scipy`
- `pandas` (scenario/result tables)
- `pydantic` (strict data contracts)

### Differential Equations and Optimization

- `scipy.integrate` (baseline ODE)
- `deap` or `pymoo` (genetic algorithms)
- `nevergrad` (optional robust optimization experiments)

### Geometry and Mesh

- `trimesh`
- `meshio`
- `gmsh` python API
- optional `pyvista` for debugging visualization

### Uncertainty and Sensitivity

- `SALib`
- `chaospy` (optional)

### Testing and Quality

- `pytest`, `hypothesis`
- `ruff`, `mypy`, `pre-commit`

---

## 5. Data and Scenario Contracts

Use typed schemas:

- `rocket_config`
- `parachute_geometry`
- `line_materials`
- `environment_profile`
- `deployment_profile`

Each run outputs machine-readable report + human summary.

---

## 6. Module Interfaces (MVP)

1. `estimate_cd(scenario) -> CdReport`
2. `simulate_opening_load(scenario) -> LoadReport`
3. `simulate_descent(scenario) -> TrajectoryReport`
4. `run_optimization(problem) -> OptimizationReport`

All reports include model level, assumptions, warnings, and uncertainty estimates.

---

## 7. Reproducibility Requirements

- all runs in Docker
- seeded random generators for stochastic methods
- version-pinned dependencies
- scenario checksum in output reports

---

## 8. Performance Strategy

1. establish correctness baseline first
2. profile real workloads
3. optimize only proven bottlenecks
4. preserve reference tests and numerical equivalence envelopes

### 8.1 Native Kernel Acceptance Criteria

- max relative error between Python reference and C++ kernel <= 1.0% on validation envelope,
- conservation/monotonicity checks unchanged,
- runtime speedup >= 3x on representative benchmark,
- deterministic repeatability demonstrated with fixed seeds.
