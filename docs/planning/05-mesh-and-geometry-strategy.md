# Mesh and Geometry Strategy

**Version**: 1.0
**Date**: March 20, 2026

---

## 1. Objective

Support both:

1. procedural generation for common parachute families
2. arbitrary user mesh import with robust compatibility validation

---

## 2. Geometry Families for Procedural Generator

- Hemispherical canopy
- Conical canopy
- Cruciform canopy
- Ring-slot style approximation
- Ribbon-style simplified canopy

Each family must expose a parameter schema with defaults and bounds.

---

## 3. Parameter Set (Minimum)

- nominal diameter
- gore/panel count
- vent/spill-hole diameter ratio
- skirt geometry and cut
- porosity distribution descriptor
- suspension line count and attach pattern
- line length distribution

---

## 4. Supported Formats

### Input

- `.stl`, `.obj`, `.ply` (surface)
- `.msh` (volumetric or converted)

### Output

- standardized mesh package for simulator modules
- export pipeline for OpenFOAM/SU2 pre-processing

---

## 5. Compatibility Validation Pipeline

1. unit/scale sanity check
2. manifold/topology integrity checks
3. normal orientation consistency
4. mesh quality metrics (aspect ratio, skewness proxies)
5. boundary/region tagging for solver coupling

Invalid mesh must fail with actionable diagnostics.

---

## 6. Mesh Quality Targets

Define geometry-dependent thresholds for:

- element quality
- local refinement near vent, skirt, and attachment zones
- global element budget for practical runtime

---

## 7. Progressive Refinement Workflow

1. coarse screening mesh for quick `Cd` estimates
2. medium mesh for reduced-order calibration
3. fine mesh for selected high-fidelity confirmation

This avoids full-CFD cost during early optimization loops.

---

## 8. Deliverables

- mesh generator CLI commands
- example templates per parachute family
- mesh validation report format
- conversion scripts for CFD ecosystem
