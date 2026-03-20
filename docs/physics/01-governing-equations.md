# Governing Equations

**Version**: 1.0

---

## 1. Scope

Define baseline equations and notation used across modules.

---

## 2. Reference Frames and States

Let inertial frame be `I` and body/parachute reference frame be `B`.

Primary state for descent baseline:

- position `r(t)`
- velocity `v(t)`
- optional attitude state for extended models

---

## 3. Force Balance (Baseline)

For total mass `m`:

$$
 m\,\frac{d\mathbf{v}}{dt} = \mathbf{F}_g + \mathbf{F}_a + \mathbf{F}_w + \mathbf{F}_{line}
$$

where:

- $\mathbf{F}_g = m\mathbf{g}$
- $\mathbf{F}_a$ is aerodynamic force
- $\mathbf{F}_w$ captures wind-relative effects in modeling convention
- $\mathbf{F}_{line}$ is structural coupling force (when explicit)

---

## 4. Aerodynamic Force Decomposition

Using relative velocity $\mathbf{v}_{rel} = \mathbf{v} - \mathbf{v}_{air}$:

$$
\mathbf{F}_D = -\frac{1}{2}\rho \|\mathbf{v}_{rel}\|^2 C_D A_{ref}\, \hat{\mathbf{v}}_{rel}
$$

Lift and moment terms are included when required by fidelity level.

---

## 5. Terminal Velocity Condition

In 1D simplified descent with dominant drag:

$$
mg = \frac{1}{2}\rho V_t^2 C_D A_{ref}
$$

thus

$$
V_t = \sqrt{\frac{2mg}{\rho C_D A_{ref}}}
$$

This relation is valid only when assumptions hold; all departures must be documented.

---

## 6. Line Dynamics (Reduced Form)

For a representative line element with extension $x$:

$$
m_l\ddot{x} + c_l\dot{x} + k_l x = F_{ext}(t)
$$

Use multi-line vector form in implementation when line distribution is modeled explicitly.

---

## 7. Dimensionless Groups (Minimum)

- Reynolds number: $Re = \rho V L / \mu$
- Froude number (trajectory context): $Fr = V/\sqrt{gL}$
- Strouhal or reduced frequency indicators where unsteady effects matter

Dimensionless analysis is mandatory for scaling arguments.
