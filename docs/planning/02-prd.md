# Product Requirements Document (PRD) - Parachute Recovery Simulator

**Version**: 1.0
**Last Updated**: March 20, 2026
**Development Model**: 100% LLM-assisted, Docker-mandatory, physics-first

---

## 1. Product Vision

Build an engineering simulation product that helps decide **which parachute design is safest and most robust** for a given rocket, mission, and environment.

---

## 2. Personas

### 2.1 Recovery Engineer

Needs reliable `Cd`, descent, drift, and line-load outputs with uncertainty and traceability.

### 2.2 Competition Team Technical Lead

Needs fast what-if analyses to choose canopy geometry and deployment strategy under constraints.

### 2.3 Research User

Needs transparent equations, assumptions, and reproducible computational methods.

---

## 3. Functional Requirements

### FR-CD (Highest Priority)

**FR-CD-001**: Estimate `Cd` for standard and arbitrary parachute geometries

- Inputs: geometry, porosity, spill-hole, Reynolds range, atmospheric conditions
- Outputs: `Cd` vs operating condition + confidence interval + validity status

**FR-CD-002**: Multi-fidelity `Cd` workflow

- L0 empirical, L1 reduced-order, L2 CFD and optional L3 FSI
- automatic warning when used outside model domain

### FR-LOAD (Second Priority)

**FR-LOAD-001**: Compute opening shock and transient line loads

- outputs: peak force, time history, line-wise distribution, safety margin

**FR-LOAD-002**: Include material and attachment effects

- line stiffness/damping, riser geometry, mass distribution influence

### FR-TRAJ

**FR-TRAJ-001**: Simulate trajectory with atmosphere and wind variability

- outputs: descent time, terminal velocity, drift envelope, landing dispersion

### FR-STAB

**FR-STAB-001**: Analyze stability versus spill-hole and asymmetry parameters

- outputs: stability indicators and sensitivity maps

### FR-MESH

**FR-MESH-001**: Generate 3D meshes for usual parachute families

- support parametric families and export to simulation-friendly formats

**FR-MESH-002**: Import arbitrary mesh and validate compatibility

- format checks, topology checks, scale checks, boundary tagging requirements

### FR-OPT

**FR-OPT-001**: Optimize parachute design for a rocket scenario

- objective examples: minimize peak load + satisfy touchdown and drift constraints
- algorithm: constrained GA with robust uncertainty-aware fitness

---

## 4. Non-Functional Requirements

1. Deterministic reproducibility in Dockerized runs
2. Mandatory uncertainty metadata in numerical outputs
3. Full test pipeline blocking merges
4. Traceability from output to equations and references
5. CLI-first usability, low-friction scenario execution

---

## 5. Input and Output Contracts

### Input Classes

- rocket properties (mass, inertia proxy, attachment points)
- parachute geometry (parametric or mesh)
- materials and line characteristics
- environment profile (atmosphere, wind, turbulence envelope)
- deployment conditions (event altitude, initial velocity)

### Output Classes

- scalar metrics (`Cd`, peak load, terminal velocity)
- time series (line loads, velocity, altitude)
- distributions (landing dispersion)
- structured report with assumptions, model levels, warnings, and uncertainty

---

## 6. Success Metrics

1. `Cd` error within defined benchmark tolerance for selected validation set
2. load model predicts trend-correct response under parameter sweeps
3. no silent invalid-domain execution
4. complete pass of mandatory quality gates

---

## 7. Release Constraints

No release if any of these remain unresolved:

- missing V&V traceability for active model
- failing physical consistency tests
- missing uncertainty bounds for key outputs
