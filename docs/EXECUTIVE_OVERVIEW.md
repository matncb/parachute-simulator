# Executive Overview - Parachute Recovery Simulator

**Date**: March 20, 2026
**Version**: 1.0
**Status**: implementation delivered through Sprint 21

---

## What This Project Is

A simulation framework for rocket recovery parachutes, designed for **engineering-grade decisions** instead of approximate hobby predictions.

The framework must predict, with uncertainty bounds:

1. Drag coefficient (`Cd`) for arbitrary parachute geometry (highest priority)
2. Peak and transient line loads during deployment/opening (second highest)
3. Descent trajectory and terminal behavior under realistic atmosphere and wind
4. Stability behavior with spill-hole and geometric/suspension variations

---

## Why It Matters for LASC-like Contexts

Recovery system design is often under-modeled. Small modeling mistakes in `Cd`, inflation dynamics, or line load concentration can produce major safety and mission risk:

- touchdown speed outside safe limits
- excessive drift and loss of vehicle
- line or attachment failure during opening shock
- unstable canopy behavior in turbulent wind

This project prioritizes physically conservative and verifiable estimates over optimistic performance.

---

## Product Philosophy

- CLI-first (mandatory)
- Evidence-first (every model tied to source + validity range)
- Multi-fidelity (empirical, reduced-order, CFD/FSI when justified)
- Validation-driven (no result accepted without physics sanity + benchmark checks)
- Uncertainty-aware output (confidence intervals and assumptions always shown)

---

## Core User Workflows

### 1. Evaluate a Candidate Parachute

Input:

- parachute geometry (parametric or imported mesh)
- material and porosity assumptions
- rocket mass properties and attachment geometry
- environmental scenario

Output:

- `Cd` estimate with uncertainty and confidence notes
- descent rate and trajectory envelope
- stability indicators
- opening and peak line loads

### 2. Compare Design Options

Input:

- design matrix of canopy families and parameters

Output:

- ranked candidates by safety objective and mission constraints
- Pareto tradeoffs (`peak_load`, `touchdown_velocity`, `drift_radius`, margin)

### 3. Optimize Parachute Parameters

Input:

- rocket and mission constraints
- design bounds and constraints

Output:

- optimized parameter set + robustness score under atmosphere/wind uncertainty

---

## Scientific Grounding

Primary empirical anchor:

- Knacke, *Parachute Recovery Systems Design Manual* (DTIC)

Additional literature channels in planning:

- canonical compressible/incompressible fluid dynamics texts
- parachute inflation and opening shock papers
- FSI and textile canopy modeling studies
- atmospheric and turbulence standards for engineering simulation

---

## Delivery Roadmap

1. Sprint 0: tooling, Docker, quality gates, V&V scaffold
2. Sprint 1: `Cd` pipeline and baseline validation
3. Sprint 2: opening shock + line load module
4. Sprint 3: trajectory + stability module
5. Sprint 4: optimization + mesh generation and full regression suite

---

## Non-Negotiable Acceptance Rule

No module is accepted if it can return physically plausible-looking but non-validated numbers without warning.
