# Library Verification Protocol

**Status**: mandatory for scientific/numerical dependencies

## 1. Purpose

Prevent false confidence from black-box library usage in critical physics paths.

## 2. Qualification Checklist

For each library used in core physics, record:

1. algorithm family (ODE solver, optimizer, interpolation, etc.),
2. numerical assumptions and stability constraints,
3. known failure modes and boundary conditions,
4. precision limits (float32/float64 behavior where relevant).

## 3. Acceptance Criteria

A library is accepted for production only if:

- analytical or benchmark comparison is documented,
- error envelope is explicitly quantified,
- stress tests include edge-case regimes,
- version is pinned and reproducible in Docker.

## 4. Requalification Triggers

Mandatory requalification on:

- major/minor version updates,
- changed solver backend defaults,
- changed numerical tolerances in implementation.

Operational workflow: run `python -m simulator.cli library-requalify` (or `make docker-library-requalify`) and archive the generated report per release candidate.

## 5. Release Blocking Rule

If a P0 module (`Cd`, opening load, line reliability) depends on unqualified library behavior, release is blocked.
