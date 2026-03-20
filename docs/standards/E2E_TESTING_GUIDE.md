# E2E Testing Guide - Physics Simulator

**Version**: 1.0
**Status**: mandatory

---

## 1. Why E2E Matters Here

A simulator can pass unit tests and still fail in realistic use due to:

- inconsistent scenario parsing
- invalid model fallback chains
- hidden numerical instability
- missing uncertainty output

E2E tests must run complete user-like CLI flows with real module integrations.

---

## 2. Critical E2E Flows

### Flow A: `Cd` Estimation

1. load scenario with parametric canopy
2. run `Cd` pipeline
3. verify output contains value, confidence class, uncertainty interval, model level

### Flow B: Opening Load Analysis

1. load deployment scenario
2. run line-load simulation
3. verify peak load and time-series are produced
4. verify safety margin summary appears

### Flow C: Trajectory with Wind Uncertainty

1. run stochastic trajectory scenario
2. verify landing dispersion and convergence status

### Flow D: Optimization Run

1. run constrained GA for bounded iterations
2. verify feasible solutions and Pareto report

---

## 3. E2E Data Policy

- no mocks for core physics modules
- controlled seeded randomness for reproducibility
- benchmark scenarios versioned and immutable per release cycle

---

## 4. Failure Conditions

Fail E2E if:

- missing required report fields
- unconverged solver without warning
- invalid units metadata
- absent uncertainty for P0 outputs

---

## 5. CI Integration

Run critical E2E flows on every pull request and nightly full suite for extended scenarios.

Any failure blocks merge.
