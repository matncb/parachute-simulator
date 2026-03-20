# Literature Review and Evidence Strategy

**Version**: 1.0
**Date**: March 20, 2026
**Status**: initial curated review for model selection

---

## 1. Objective

Define a literature-backed, traceable, and physics-rigorous basis for all simulator models, with priority on:

1. `Cd` modeling for parachute geometries
2. opening shock and line load prediction

---

## 2. Primary Evidence Anchor

### 2.1 Knacke Manual (DTIC)

Role in this project:

- primary empirical design and recovery-system reference
- baseline for opening shock factors, drag expectations, and design heuristics
- first source for validation case selection and engineering reasonableness ranges

Policy:

- every Knacke-derived formula/table used in code must be traceable in documentation
- extrapolation beyond stated domains must be explicitly marked

---

## 3. Complementary Literature Domains

### 3.1 Parachute Aerodynamics

- bluff-body and separated-flow drag fundamentals
- vent/spill-hole effects on pressure distribution and wake
- porosity and permeability effects on effective drag
- Reynolds number and geometric scaling implications

### 3.2 Inflation and Opening Shock

- transient inflation stages and snatch/load transfer
- line dynamics and local peak amplification
- reefing and staged deployment effects

### 3.3 Fluid-Structure Interaction

- canopy deformation under flow loading
- coupling strategies (one-way, partitioned, monolithic)
- computational cost vs accuracy envelopes

### 3.4 Atmospheric and Wind Modeling

- standard atmosphere reference models
- boundary layer wind profile models
- turbulence/gust envelopes for Monte Carlo descent analysis

### 3.5 Numerical and Verification Methods

- convergence and discretization error theory
- uncertainty quantification and sensitivity methods
- benchmark-driven validation frameworks

---

## 4. Model Selection Criteria

A model is accepted only when all are documented:

1. governing assumptions
2. input domain and validity range
3. computational complexity
4. expected uncertainty
5. available validation references
6. fallback behavior out of domain

---

## 5. Planned Validation Dataset Types

1. Canonical analytical checks (limiting and dimensional behavior)
2. Published benchmark parachute cases (where open data exists)
3. Knacke-derived engineering checkpoints
4. Internal synthetic regressions for non-regression control

---

## 6. Gap Management

Known risks in parachute literature availability:

- many high-quality datasets are proprietary or sparse
- full FSI high-fidelity validation data is often limited

Mitigation:

- maintain explicit confidence classes (`high`, `medium`, `exploratory`)
- avoid overclaiming when data support is weak
- expose error bars and limitation notes in all outputs

---

## 7. Traceability Matrix Format (Mandatory)

Each implemented model must register:

- model id
- equation set
- source reference
- code module path
- validation test ids
- known failure modes

Matrix location: `docs/planning/07-vnv-and-error-budget.md`
