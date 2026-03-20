# Development Workflow - Parachute Recovery Simulator

**Version**: 1.0
**Last Updated**: March 20, 2026
**Purpose**: operational workflow for 100% LLM-assisted implementation with physics rigor

---

## 1. Quick Start Checklist

### First Setup (once)

1. Read [MAIN.md](MAIN.md)
2. Read [docs/planning/02-prd.md](docs/planning/02-prd.md)
3. Read [docs/physics/01-governing-equations.md](docs/physics/01-governing-equations.md)
4. Start Docker stack from [docs/standards/DOCKER.md](docs/standards/DOCKER.md)
5. Configure quality gates from [docs/standards/SONARQUBE_SETUP.md](docs/standards/SONARQUBE_SETUP.md)
6. Run baseline test protocol from [docs/standards/TESTING_PROTOCOL.md](docs/standards/TESTING_PROTOCOL.md)

### Every Work Session

1. Pull latest branch changes
2. Run quick regression subset
3. Load relevant planning + physics docs into LLM context
4. Implement one bounded scope change
5. Run full mandatory checks for touched modules
6. Commit only if all checks pass

---

## 2. Context Loading Strategy for LLMs

Always load:

- [MAIN.md](MAIN.md)
- [docs/standards/CODING_STANDARDS.md](docs/standards/CODING_STANDARDS.md)
- [docs/standards/TESTING_PROTOCOL.md](docs/standards/TESTING_PROTOCOL.md)

For drag-related tasks, also load:

- [docs/planning/04-physics-modeling-strategy.md](docs/planning/04-physics-modeling-strategy.md)
- [docs/physics/03-parachute-aerodynamics.md](docs/physics/03-parachute-aerodynamics.md)

For line-load tasks, also load:

- [docs/physics/04-fluid-structure-and-lines.md](docs/physics/04-fluid-structure-and-lines.md)

For optimization tasks, also load:

- [docs/planning/06-optimization-strategy.md](docs/planning/06-optimization-strategy.md)

---

## 3. Sprint Plan

### Sprint 0 - Foundation and Guardrails

- Dockerized dev environment
- Lint/type/test/coverage pipeline
- Sonar quality gate
- Scenario configuration schema
- Initial CLI executable

### Sprint 1 - Drag Coefficient Pipeline (Priority #1)

- Canonical geometry parameterization
- Empirical `Cd` baseline models
- Calibration hooks + uncertainty bounds
- Initial validation against reference cases

### Sprint 2 - Opening Shock and Line Loads (Priority #2)

- Inflation transient model
- Line dynamics model
- Peak and time-history load outputs
- Structural margin report

### Sprint 3 - Trajectory and Stability

- Atmosphere + wind model integration
- 3-DoF descent trajectory
- Stability metrics with spill-hole and asymmetry sweeps

### Sprint 4 - Optimization + Mesh Generator

- GA engine with constraint handling
- Procedural mesh generator for standard canopies
- Multi-objective scenario examples

---

## 4. Definition of Done (Per Feature)

A feature is done only if:

1. Equations and assumptions documented in `docs/physics`
2. Unit + integration tests pass
3. Physics sanity tests pass
4. Validation against at least one reference case is recorded
5. Error budget and limitations are updated
6. CLI output includes confidence/uncertainty information

---

## 5. Fail-Fast and Retry Protocol

- Any failed test blocks progression
- After fix, run full required suite (not only failed test)
- If physical inconsistency is found, freeze feature delivery and open root-cause investigation

---

## 6. Release Gate

No release candidate unless:

- all mandatory quality checks are green
- no unresolved critical physics risks remain in V&V matrix
- reference comparison report is updated
