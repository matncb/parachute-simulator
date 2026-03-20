# Aerodynamics & Mathematics Reference

## 1. Drag Coefficient ($C_d$)

The drag coefficient must not be a static assumption but calculated continuously:
$$ F_d = \frac{1}{2} \rho v^2 C_d A $$

**Methodology**:
We define Navier-Stokes models for separated fluid flows around a bluff body (the canopy). To prevent arbitrary output generation, error margins will be bounded against empirical tables explicitly derived from *Knacke, T.W. (1992). Parachute Recovery Systems Design Manual.*

## 2. Dynamic Opening Shock

During inflation, the projected area $A(t)$ changes. To ensure no physical impossibilities:
Pflanz's opening shock method or a coupled Fluid-Structure Interaction (FSI):
$$ F_x = m \cdot \frac{dv}{dt} $$
The apparent mass of the fluid accelerated along with the canopy is incorporated explicitly (added mass effect).

## 3. Ordinary Differential Equations (ODE) Solver

The 6-DOF system involves:
*   Translation: $ \sum \vec{F} = m \vec{a} $
*   Rotation: $ \sum \vec{M} = I \vec{\alpha} + \vec{\omega} \times (I \vec{\omega}) $

**Chosen algorithm**: Runge-Kutta 4th Order (RK4) or Dormand-Prince (RK45) with adaptive step size.

*   *Note*: A complete derivation of tensor transformations mapping body frame to earth frame will be added to further documentation files.
