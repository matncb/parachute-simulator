# Atmosphere and Wind Models

**Version**: 1.0

---

## 1. Objective

Define atmosphere and wind representations for descent and uncertainty studies.

---

## 2. Atmosphere Baseline

Use a standard atmosphere profile (piecewise where necessary) for:

- temperature `T(h)`
- pressure `p(h)`
- density `rho(h)`

with optional measured profile overrides.

Ideal-gas closure:

$$
\rho = \frac{p}{R T}
$$

for baseline consistency checks.

---

## 3. Wind Profile

### Deterministic Baseline

Represent mean horizontal wind as function of altitude, for example power-law style approximations in valid near-ground regimes:

$$
U(h) = U_{ref}\left(\frac{h}{h_{ref}}\right)^\alpha
$$

### Stochastic Extension

Add perturbation model for gust/turbulence envelopes:

$$
\mathbf{v}_{air}(h,t)=\bar{\mathbf{v}}_{air}(h)+\mathbf{v}'(h,t)
$$

where $\mathbf{v}'$ follows chosen stochastic process consistent with target fidelity.

---

## 4. Input Hierarchy

1. measured profile (highest priority)
2. mission-specific weather model
3. standard atmosphere + parametric wind profile

---

## 5. Validation and Sanity Checks

- continuity across atmospheric layers
- non-negative density and physically plausible gradients
- wind profile bounded by scenario constraints
