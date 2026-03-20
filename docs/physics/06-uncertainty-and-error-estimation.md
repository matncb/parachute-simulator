# Uncertainty Quantification and Error Estimation

**Version**: 1.0

---

## 1. Objective

Quantify confidence in outputs and prevent false certainty.

---

## 2. Uncertainty Categories

1. model-form uncertainty
2. parameter uncertainty
3. environment uncertainty
4. numerical/discretization uncertainty

---

## 3. Recommended UQ Methods

### Local Sensitivity

Gradient-like perturbation for quick screening.

### Global Sensitivity

Variance-based methods (for example Sobol-type analyses) where feasible.

### Propagation

Monte Carlo and/or Latin Hypercube sampling for scenario-level distributions.

---

## 4. Output Requirements

For P0 outputs (`Cd`, peak line load):

- central estimate
- uncertainty interval
- confidence class
- dominant uncertainty drivers

---

## 5. Error Budget Table (Mandatory)

Each scenario report should include a budget split, for example:

- model-form contribution
- input/environment contribution
- numerical contribution

Where precise decomposition is unavailable, report conservative envelope with explicit note.

---

## 6. Communication Policy

If uncertainty exceeds acceptable engineering threshold, report must state:

- decision risk is high
- additional data or fidelity escalation is required

No pass/fail decision should be auto-issued under unresolved high uncertainty.
