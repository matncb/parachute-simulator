# MAIN - Parachute Recovery Simulator Master Reference

**Version**: 1.0
**Last Updated**: March 20, 2026
**Status**: Implementação ativa consolidada até Sprint 21 (release candidate pipeline disponível)

---

## 1. Purpose

This is the master reference for the parachute simulator project. It consolidates all mandatory decisions for modeling, software architecture, quality gates, and validation.

**When in doubt, this file has priority.**

---

## 2. Mission and Scope

### 2.1 Mission

Deliver a physically rigorous simulation framework for rocket recovery by parachute, suitable for engineering decisions in competition contexts such as LASC.

### 2.2 Ordered Priorities

1. Accurate and validated **drag coefficient (`Cd`) estimation** across geometry and Reynolds regime
2. Accurate and validated **line loads / opening shock** estimates
3. Trajectory and terminal descent prediction under atmosphere + wind profile
4. Stability analysis (spill hole, porosity, geometric asymmetry, suspension layout)

### 2.3 Out-of-Scope for MVP

- Advanced GUI and polished frontend
- Real-time 3D rendering engine
- Hardware-in-the-loop telemetry integration

CLI-first is mandatory until physics and V&V maturity are reached.

---

## 3. Scientific and Engineering Principles

1. **Physics-first, not software-first**
2. **Traceability**: every implemented model must map to a source, assumptions, and validity range
3. **Uncertainty-aware outputs**: no single deterministic number without confidence interval/error estimate
4. **Model hierarchy**: start with validated reduced-order models, escalate to CFD/FSI only where sensitivity justifies cost
5. **Conservative reporting**: if model range is violated, output must fail-safe or warn explicitly

---

## 4. Modeling Strategy (Multi-Fidelity)

### 4.1 Fidelity Levels

- **L0 Empirical**: Knacke tables/correlations + canonical parachute equations
- **L1 Semi-empirical / Reduced-order**: panel or surrogate aerodynamic models calibrated by known datasets
- **L2 CFD RANS/URANS**: canopy + wake behavior with simplified structure coupling
- **L3 FSI high fidelity**: transient canopy inflation and line dynamics where needed

### 4.2 Decision Rule

Use the lowest fidelity that satisfies the target uncertainty for the current engineering decision.

- If uncertainty target is missed, move one level up.
- If high-fidelity cost is prohibitive, constrain design domain and improve calibration at lower fidelity.

---

## 5. Core Physics Blocks

1. Atmosphere: density, pressure, temperature profiles vs altitude
2. Wind: shear, gust, turbulence envelopes, directional variability
3. Aerodynamics: canopy drag/lift/moment, porosity, vent/spill-hole effects
4. Flight dynamics: 3-DoF baseline, 6-DoF extension hooks
5. Structural dynamics: risers/lines with transient tension and damping
6. Deployment/inflation transients: reefing/opening force models

All blocks must declare assumptions and validity ranges.

---

## 6. Numerical Methods Policy

- ODE integration: adaptive Runge-Kutta for baseline; implicit schemes when stiffness demands
- PDE/CFD: finite volume (primary), finite element for structural coupling where required
- Optimization: constrained genetic algorithm + local refinement stage
- UQ: Monte Carlo / Latin Hypercube + global sensitivity (Sobol where feasible)

No method is accepted without convergence and stability checks documented in V&V.

---

## 7. Programming Language and Stack Decision

### 7.1 Final Decision

- **Core numerical and optimization engine**: Python-first (`numpy`, `scipy`, `jax` optional, `pydantic` for contracts)
- **High-performance kernels**: C++ modules exposed to Python (`pybind11`) when profiling justifies
- **CFD/FSI ecosystem**: OpenFOAM / SU2 integrations via reproducible scripts
- **Optional Fortran**: allowed for specific legacy aero kernels if benchmarked superior and wrapped consistently

### 7.2 Rationale

- Python maximizes iteration speed and research reproducibility
- C++ gives deterministic performance for bottlenecks
- Open-source CFD tools preserve transparency and verifiability

---

## 8. 3D Geometry and Mesh Policy

### 8.1 Accepted Input Formats

- Surface meshes: `.stl`, `.obj`, `.ply`
- Volumetric / simulation meshes: `.msh` (Gmsh), OpenFOAM polyMesh conversion pipeline
- Parametric definitions: JSON/YAML schema for canonical parachutes

### 8.2 Mesh Generator Scope

Provide procedural generators for common parachute families:

- Hemispherical
- Conical
- Cruciform
- Ring-slot / annular approximations
- Ribbon-derived simplified families

Each generator must expose geometric parameters (diameter, gore count, vent radius, porosity map, skirt geometry, line attach points).

---

## 9. Optimization Strategy

Primary objective: select parachute configuration maximizing safety and mission constraints.

Typical optimization targets:

- minimize peak opening load
- satisfy touchdown velocity bounds
- minimize drift radius under wind uncertainty
- enforce structural margins

Method: genetic algorithm with constrained feasibility + surrogate acceleration + uncertainty-robust objective.

---

## 10. Quality and Testing Policy

Quality gate is blocking. No merge without passing:

1. Unit + integration + regression tests
2. Physics consistency tests (dimensional checks, limits, monotonic trends)
3. Reference dataset validation (Knacke/literature/wind-tunnel where available)
4. Uncertainty budget checks
5. CLI scenario acceptance suite
6. Lint/type/static analysis

If any test fails, full pipeline reruns after fix (persistent protocol).

---

## 11. Documentation Policy

Two mandatory tracks:

- **Engineering planning docs** in `docs/planning/`
- **Physics and mathematics derivation docs** in `docs/physics/`

Every implemented equation must be linked to symbols and assumptions in `docs/physics/`.

---

## 12. Sprint 0 Acceptance Criteria

- Docker stack operational
- CI configured with mandatory gates
- Sonar quality gate configured and blocking
- Initial CLI scaffold running deterministic demo scenario
- V&V matrix template created
- Literature traceability matrix started (Knacke-first)

---

## 13. Non-Negotiable Rules

1. All technical identifiers in code are in English
2. No hardcoded "magic" constants without documented source
3. No physics result without uncertainty statement
4. No release candidate if validation matrix has unresolved critical gaps

---

## 14. Primary Navigation

- [README.md](README.md)
- [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md)
- [docs/README.md](docs/README.md)
- [docs/planning/EXECUTIVE_SUMMARY.md](docs/planning/EXECUTIVE_SUMMARY.md)
- [docs/physics/README.md](docs/physics/README.md)
