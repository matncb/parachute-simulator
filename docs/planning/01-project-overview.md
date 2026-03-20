# Project Overview: Parachute Simulator for Rocket Recovery

**Version**: 1.0
**Target**: Latin America Space Challenge (LASC) & General High-Power Rocketry

## 1. Executive Summary

The objective of this project is to develop a physically rigorous, comprehensive simulator for rocket recovery systems, primarily focusing on parachute design and performance validation.

## 2. Core Objectives (Prioritized)

1.  **Parachute Drag Coefficient ($C_D$)**: Accurate determination using computational fluid dynamics (CFD) and empiric data.
2.  **Impact Force on Cords**: Calculation of opening shock load (snap load) dynamically during deployment.
3.  **Terminal Velocity & Trajectory**: 6-DOF (Degrees of Freedom) simulation including wind profiles, atmospheric density variations (standard atmosphere model), and payload mass distribution.
4.  **Stability**: Geometric and aerodynamic stability, investigating factors like the spill hole diameter and shroud line length.

## 3. Advanced Features

*   **Mesh Generation**: Parameterized 3D mesh generator for standard parachute geometries (e.g., flat circular, cross, hemispherical, annular).
*   **Genetic Algorithm Optimization**: Automated optimization of parachute geometry (size, shape, porosity) for a given rocket mass and maximum deceleration constraints.
*   **Physics-First Approach**: Complete mathematical documentation explicitly deriving every method used, assuming strong mathematical background but not specific fluid mechanics expertise.

## 4. Technical Stack Decision

After evaluating Fortran, C++, Python, and Rust for rigorous physics and optimization:
*   **Core Physics & CFD Engine**: C++ using established libraries (e.g., OpenFOAM integration or custom solvers) for maximum performance and memory control.
*   **Optimization & Trajectory (ODE solvers)**: Python (NumPy, SciPy) for Runge-Kutta implementations and Genetic Algorithms (using libraries like `DEAP`).
*   **Data Structure**: HDF5 or purely parameterized JSON for configurations.

## 5. Development Workflow (LLM-Centric)
*   Fully containerized using Docker.
*   Persistent E2E testing mimicking real-world edge cases.
*   SonarQube tracking code quality.
