# Parachute Recovery Simulator - Planning v1.0 (LLM-First, Physics-First)

**Status**: ✅ Planning Baseline Complete (Ready for Sprint 0)
**Date**: March 20, 2026
**Branch Focus**: physically rigorous recovery-system simulator (LASC-oriented)
**Development Model**: 100% LLM-assisted development + mandatory reproducibility in Docker

---

## Project Goal

Build a **physically rigorous and verifiable simulator** for rocket parachute recovery systems, prioritizing:

1. **Drag coefficient modeling (`Cd`)** for arbitrary parachute geometries (**highest priority**)
2. **Line loads / impact force on cords** (opening shock + transient loads)
3. Terminal velocity and trajectory under atmosphere/wind uncertainty
4. Stability analysis (spill hole and geometric/mass asymmetry effects)

This branch is planning-first and replaces older non-rigorous modeling attempts.

---

## Core Deliverables

- Deterministic and uncertainty-aware physics engine
- Multi-fidelity aerodynamic pipeline (empirical → reduced-order → CFD/FSI)
- 3D parachute mesh generator for common families + import pipeline for arbitrary CAD/mesh
- Trajectory and descent simulator with atmospheric profiles and wind shear
- Structural load estimation on lines/risers (time-domain)
- Design optimization module (genetic algorithm + constraints)
- Strict V&V framework with literature and Knacke traceability
- Terminal-first workflow (UI optional, low priority)

---

## Read First

1. [MAIN.md](MAIN.md) - Master planning reference
2. [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md) - How to execute the plan with LLM agents
3. [docs/planning/EXECUTIVE_SUMMARY.md](docs/planning/EXECUTIVE_SUMMARY.md) - Executive technical summary
4. [docs/physics/README.md](docs/physics/README.md) - Math and physics derivations index

---

## Documentation Structure

```text
parachute-simulator/
├── MAIN.md
├── README.md
├── DEVELOPMENT_WORKFLOW.md
└── docs/
    ├── README.md
    ├── EXECUTIVE_OVERVIEW.md
    ├── planning/
    │   ├── EXECUTIVE_SUMMARY.md
    │   ├── 01-literature-review.md
    │   ├── 02-prd.md
    │   ├── 03-architecture-and-stack.md
    │   ├── 04-physics-modeling-strategy.md
    │   ├── 05-mesh-and-geometry-strategy.md
    │   ├── 06-optimization-strategy.md
    │   └── 07-vnv-and-error-budget.md
    ├── physics/
    │   ├── README.md
    │   ├── 01-governing-equations.md
    │   ├── 02-atmosphere-and-wind-models.md
    │   ├── 03-parachute-aerodynamics.md
    │   ├── 04-fluid-structure-and-lines.md
    │   ├── 05-trajectory-and-numerics.md
    │   └── 06-uncertainty-and-error-estimation.md
    └── standards/
        ├── CODING_STANDARDS.md
        ├── DOCKER.md
        ├── TESTING_PROTOCOL.md
        ├── E2E_TESTING_GUIDE.md
        ├── SONARQUBE_SETUP.md
        └── LLM_AGENTS_GUIDE.md
```

---

## Technical Positioning

- **Primary empirical reference**: Knacke, *Parachute Recovery Systems Design Manual (DTIC)*
- **Primary simulation philosophy**: multi-fidelity and validation-driven
- **Primary risk control**: never output high-confidence numbers without uncertainty bounds and model validity range

---

## Immediate Next Step

Use [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md) Sprint 0 checklist to initialize toolchain, Docker stack, and V&V gates before implementing any solver code.
