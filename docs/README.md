# Documentation - Parachute Recovery Simulator

**Version**: 2.0
**Date**: March 20, 2026
**Status**: Active implementation delivered through Sprint 21

---

## Index

### High-Level

- [../MAIN.md](../MAIN.md) - Master technical reference
- [../DEVELOPMENT_WORKFLOW.md](../DEVELOPMENT_WORKFLOW.md) - Execution workflow
- [../README.md](../README.md) - installation, operation modes, and main commands
- [EXECUTIVE_OVERVIEW.md](EXECUTIVE_OVERVIEW.md) - Product and engineering overview
- [planning/EXECUTIVE_SUMMARY.md](planning/EXECUTIVE_SUMMARY.md) - Executive planning summary
- [PROJECT_STATUS.md](PROJECT_STATUS.md) - current status, delivered features, and readiness
- [RUNBOOK.md](RUNBOOK.md) - complete operational runbook (Docker-first)
- [USER_GUIDE.md](USER_GUIDE.md) - practical step-by-step usage examples
- [SCENARIO_REFERENCE.md](SCENARIO_REFERENCE.md) - input schema and where to specify parameters
- [FEATURE_AUDIT.md](FEATURE_AUDIT.md) - implementation matrix and verification evidence
- [references/knacke.pdf](references/knacke.pdf) - primary reference document
- [../data/README.md](../data/README.md) - benchmark and artifact provenance

### Planning

- [planning/README.md](planning/README.md)
- [planning/01-literature-review.md](planning/01-literature-review.md)
- [planning/02-prd.md](planning/02-prd.md)
- [planning/03-architecture-and-stack.md](planning/03-architecture-and-stack.md)
- [planning/04-physics-modeling-strategy.md](planning/04-physics-modeling-strategy.md)
- [planning/05-mesh-and-geometry-strategy.md](planning/05-mesh-and-geometry-strategy.md)
- [planning/06-optimization-strategy.md](planning/06-optimization-strategy.md)
- [planning/07-vnv-and-error-budget.md](planning/07-vnv-and-error-budget.md)
- [planning/SPRINT_2_SUMMARY.md](planning/SPRINT_2_SUMMARY.md)
- [planning/SPRINT_3_SUMMARY.md](planning/SPRINT_3_SUMMARY.md)
- [planning/SPRINT_4_SUMMARY.md](planning/SPRINT_4_SUMMARY.md)
- [planning/SPRINT_5_SUMMARY.md](planning/SPRINT_5_SUMMARY.md)
- [planning/SPRINT_6_SUMMARY.md](planning/SPRINT_6_SUMMARY.md)
- [planning/SPRINT_7_SUMMARY.md](planning/SPRINT_7_SUMMARY.md)
- [planning/SPRINT_8_SUMMARY.md](planning/SPRINT_8_SUMMARY.md)
- [planning/SPRINT_9_SUMMARY.md](planning/SPRINT_9_SUMMARY.md)
- [planning/SPRINT_10_SUMMARY.md](planning/SPRINT_10_SUMMARY.md)
- [planning/SPRINT_11_SUMMARY.md](planning/SPRINT_11_SUMMARY.md)
- [planning/SPRINT_12_SUMMARY.md](planning/SPRINT_12_SUMMARY.md)
- [planning/SPRINT_13_SUMMARY.md](planning/SPRINT_13_SUMMARY.md)
- [planning/SPRINT_14_SUMMARY.md](planning/SPRINT_14_SUMMARY.md)
- [planning/SPRINT_15_SUMMARY.md](planning/SPRINT_15_SUMMARY.md)
- [planning/SPRINT_16_SUMMARY.md](planning/SPRINT_16_SUMMARY.md)
- [planning/SPRINT_17_SUMMARY.md](planning/SPRINT_17_SUMMARY.md)
- [planning/SPRINT_18_SUMMARY.md](planning/SPRINT_18_SUMMARY.md)
- [planning/SPRINT_19_SUMMARY.md](planning/SPRINT_19_SUMMARY.md)
- [planning/SPRINT_20_SUMMARY.md](planning/SPRINT_20_SUMMARY.md)
- [planning/SPRINT_21_SUMMARY.md](planning/SPRINT_21_SUMMARY.md)
- [planning/RELEASE_CANDIDATE_CHECKLIST.md](planning/RELEASE_CANDIDATE_CHECKLIST.md)
- [planning/FUTURE_SPRINTS.md](planning/FUTURE_SPRINTS.md)

### Physics and Mathematics

- [physics/README.md](physics/README.md)
- [physics/01-governing-equations.md](physics/01-governing-equations.md)
- [physics/02-atmosphere-and-wind-models.md](physics/02-atmosphere-and-wind-models.md)
- [physics/03-parachute-aerodynamics.md](physics/03-parachute-aerodynamics.md)
- [physics/04-fluid-structure-and-lines.md](physics/04-fluid-structure-and-lines.md)
- [physics/05-trajectory-and-numerics.md](physics/05-trajectory-and-numerics.md)
- [physics/06-uncertainty-and-error-estimation.md](physics/06-uncertainty-and-error-estimation.md)

### Standards

- [standards/CODING_STANDARDS.md](standards/CODING_STANDARDS.md)
- [standards/DOCKER.md](standards/DOCKER.md)
- [standards/TESTING_PROTOCOL.md](standards/TESTING_PROTOCOL.md)
- [standards/E2E_TESTING_GUIDE.md](standards/E2E_TESTING_GUIDE.md)
- [standards/SONARQUBE_SETUP.md](standards/SONARQUBE_SETUP.md)
- [standards/LLM_AGENTS_GUIDE.md](standards/LLM_AGENTS_GUIDE.md)
- [standards/MCP_SETUP.md](standards/MCP_SETUP.md)
- [standards/LIBRARY_VERIFICATION_PROTOCOL.md](standards/LIBRARY_VERIFICATION_PROTOCOL.md)

---

## Documentation Policy

- Planning files define scope, architecture, and lifecycle.
- Physics files define equations, assumptions, and validity ranges.
- Standards files define coding, testing, CI/CD, and reproducibility requirements.

No implementation is accepted without corresponding updates in all applicable tracks.

## Suggested Reading Order

1. [../README.md](../README.md)
2. [PROJECT_STATUS.md](PROJECT_STATUS.md)
3. [planning/RELEASE_CANDIDATE_CHECKLIST.md](planning/RELEASE_CANDIDATE_CHECKLIST.md)
4. [physics/README.md](physics/README.md)
