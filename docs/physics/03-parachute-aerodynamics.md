# Parachute Aerodynamics (`Cd` Priority Module)

**Version**: 1.0

---

## 1. Objective

Define the aerodynamic modeling strategy centered on accurate `Cd` estimation for varying geometry and flow regime.

---

## 2. Drag Coefficient Definition

$$
C_D = \frac{2F_D}{\rho V^2 A_{ref}}
$$

`A_ref` convention must be explicit (projected, nominal, or effective area) and consistent across comparisons.

---

## 3. Contributors to Effective `Cd`

- canopy geometry family
- vent/spill-hole size and location
- porosity/permeability
- Reynolds regime
- deformation state/inflation stage
- suspension-line interference effects

---

## 4. Multi-Fidelity `Cd` Estimation

### L0 Empirical

Use Knacke-guided correlations and canonical correction factors for fast baseline estimates.

### L1 Reduced-Order

Use calibrated surrogate terms for geometry-sensitive corrections.

### L2 CFD

Use RANS/URANS to resolve separated flow and wake effects in selected high-impact cases.

### L3 FSI

Use only where deformation coupling is required for target uncertainty.

---

## 5. Reporting Requirements

Every `Cd` output must include:

1. model level (`L0..L3`)
2. reference area definition
3. confidence class
4. uncertainty interval
5. out-of-domain warnings

---

## 6. Stability-Relevant Aerodynamic Indicators

Along with `Cd`, report when available:

- effective center-of-pressure trend
- moment tendency proxies under perturbation
- sensitivity to spill-hole ratio

---

## 7. Validation Expectations

- trend consistency across diameter and vent ratio sweeps
- benchmark comparison vs selected references
- cross-level consistency checks (`L0/L1/L2`) on common cases
