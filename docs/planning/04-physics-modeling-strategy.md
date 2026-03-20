# Physics Modeling Strategy

**Version**: 1.0
**Date**: March 20, 2026

---

## 1. Purpose

Define physically rigorous model hierarchy and selection rules for each target quantity.

---

## 2. Target Quantities

1. `Cd` (priority 1)
2. opening peak loads and line time-history (priority 2)
3. terminal velocity and trajectory
4. stability metrics

---

## 3. Aerodynamic (`Cd`) Strategy

### Level A - Empirical Baseline

- canonical parachute drag equations
- Knacke-calibrated correlations and correction factors
- porosity and spill-hole correction terms

Use for rapid screening and optimization pre-pass.

### Level B - Reduced-Order Physics

- parameterized wake and pressure-distribution surrogates
- calibration against benchmark data

Use for design space exploration with tighter uncertainty than Level A.

### Level C - CFD-Assisted

- RANS/URANS for complex geometry effects and non-trivial flow interactions
- optional coupling to deformation estimates

Use selectively for critical candidates or where lower-level disagreement is large.

---

## 4. Opening Shock and Line Load Strategy

### Baseline

- inflation phase model with load transfer dynamics
- line elasticity and damping in time-domain
- riser/attachment geometry influence

### High-Fidelity Escalation

- FSI-informed transient for mission-critical or high-risk configurations

---

## 5. Trajectory and Atmosphere Strategy

- 3-DoF descent model as baseline
- atmosphere profile with altitude dependency
- wind profile with shear and stochastic perturbations

Output includes deterministic and probabilistic landing footprint.

---

## 6. Stability Strategy

- use aerodynamic moment proxies and geometry sensitivity
- sweep spill-hole ratio, vent placement, asymmetry, and line layout
- classify likely stable / marginal / unstable regimes

---

## 7. Uncertainty Policy

Every primary result must provide:

- uncertainty interval
- dominant uncertainty contributors
- model validity note

If uncertainty cannot be estimated, output must be flagged as exploratory.

---

## 8. Model Promotion Criteria

A model can be promoted to default only when:

1. benchmark validation target met
2. numerical convergence documented
3. uncertainty behavior characterized
4. runtime acceptable for intended workflow
