# Trajectory and Numerical Methods

**Version**: 1.0

---

## 1. Objective

Define trajectory equations and numerical integration policy for reliable descent simulation.

---

## 2. Baseline Trajectory Model

Use 3-DoF translational dynamics with atmosphere and wind-dependent aerodynamic forces:

$$
\dot{\mathbf{r}} = \mathbf{v}, \quad
m\dot{\mathbf{v}} = m\mathbf{g} + \mathbf{F}_a(\mathbf{v}_{rel},\rho, C_D,\ldots)
$$

Extension hooks for 6-DoF are planned but not mandatory for initial MVP.

---

## 3. Time Integration Policy

### Baseline Integrator

Adaptive Runge-Kutta for non-stiff regimes.

### Stiff/Transient Cases

Implicit or semi-implicit methods where deployment transients produce stiffness.

### Step-Size Control

- local truncation error thresholds
- hard limits for event-rich transients

---

## 4. Event Handling

Required events:

- parachute deployment trigger
- inflation completion transition
- touchdown detection

Event handling must avoid missed transitions and numerical overshoot.

---

## 5. Numerical Verification

- time-step refinement studies
- deterministic replay consistency with fixed seeds
- benchmark against simplified closed-form limits where available

---

## 6. Performance and Robustness

- fail-safe for non-physical states (`rho < 0`, exploding states)
- bounded retry strategy with diagnostic output
- report integrator status and warning flags in final result
