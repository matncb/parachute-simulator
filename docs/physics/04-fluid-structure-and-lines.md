# Fluid-Structure Interaction and Line Loads

**Version**: 1.0

---

## 1. Objective

Model transient loading from deployment and canopy inflation to estimate line and attachment forces with conservative safety margins.

---

## 2. Phenomena of Interest

1. snatch force at line extension
2. inflation growth and transient pressure loading
3. load redistribution among lines
4. damping and oscillatory decay

---

## 3. Reduced-Order Line Model

For line vector state $\mathbf{x}$:

$$
\mathbf{M}\ddot{\mathbf{x}} + \mathbf{C}\dot{\mathbf{x}} + \mathbf{K}\mathbf{x} = \mathbf{f}_{aero}(t) + \mathbf{f}_{grav}(t)
$$

where model parameters derive from material and geometric data.

---

## 4. Opening Shock Modeling

Use staged deployment/inflation representation:

- pre-tension phase
- snatch event
- inflation growth
- quasi-steady descent transition

Outputs:

- peak load and timestamp
- line-wise maxima
- impulse and equivalent static load ratio

---

## 5. Material Model Policy

Minimum supported properties:

- elastic modulus / effective stiffness
- damping coefficient estimate
- allowable load and safety factor
- optional rate dependency for advanced models

All defaults must be explicitly marked as assumed.

---

## 6. FSI Escalation Criteria

Use higher-fidelity FSI only when reduced-order model uncertainty exceeds allowable bound for critical design decisions.

---

## 7. Validation Requirements

- trend checks for mass and velocity scaling
- consistency with known opening shock ranges from references
- sensitivity checks for line stiffness and deployment timing
