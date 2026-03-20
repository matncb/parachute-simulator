# Architecture & Language Selection

## 1. Programming Languages Strategy

The requirement dictates extreme physical accuracy coupled with computational efficiency.

### Core Physics & Fluid Solver: C++
*   **Why**: C++ provides the highest degree of optimization for Finite Element Methods (FEM) and computational fluid dynamics (CFD) compared to Python or standard Fortran wrappers.
*   **Libraries**:
    *   **Eigen / Blaze**: For heavily optimized matrix/tensor math.
    *   **OpenFOAM** (optional integration) or lightweight custom Lattice Boltzmann Method (LBM) solver.

### Higher-Level Logic, GA, and Mesh Gen: Python
*   **Why**: Quick manipulation, ecosystem for Genetic Algorithms, and data visualization.
*   **Libraries**:
    *   `scipy.integrate` (RK45/Radau) for rigid-body trajectory.
    *   `numpy` / `matplotlib` for analysis.
    *   `trimesh` or `gmsh` API for programmatic 3D mesh building.

### Interaction: Pybind11 / C-types
Python wrapper driving the underlying C++ physics engine to keep tests scriptable but execution highly parallelized.

## 2. Docker & Containerization Environment

*   A `Dockerfile` creating an Ubuntu-based environment containing GNU GCC compiler, Python 3.10+, and required testing frameworks.
*   `docker-compose.yml` to orchestrate tests and analysis modules simultaneously.
