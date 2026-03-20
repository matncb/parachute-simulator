# Coding Standards - Parachute Recovery Simulator

**Version**: 1.0
**Status**: mandatory

---

## 0. Critical Rule: English-Only Technical Identifiers

All code identifiers, file names, schema names, and API/CLI keys must be in English.

Portuguese is allowed only for user-facing text or project communication docs.

---

## 1. Naming

- modules/files: `snake_case` (Python), `kebab-case` for docs/scripts when needed
- classes: `PascalCase`
- functions/variables: `snake_case` (Python)
- constants: `UPPER_SNAKE_CASE`

---

## 2. Code Principles

1. Explicit over implicit
2. No hidden global state in physics calculations
3. No hardcoded constants without source annotation in docs/physics
4. Deterministic behavior for seeded stochastic routines
5. Strict input validation with typed schemas

---

## 3. Documentation in Code

Public functions must include:

- purpose
- inputs and units
- outputs and units
- assumptions and validity notes

---

## 4. Error Handling

- never silently clip physically invalid inputs
- raise typed errors with actionable message
- attach scenario id/context in errors

---

## 5. Testing Requirement

Any new physics method must include:

- unit tests
- dimensional consistency tests
- at least one regression/benchmark test

---

## 6. Quality Tooling

- formatting: `ruff format` or equivalent
- linting: `ruff`
- typing: `mypy`
- tests: `pytest`

No merge on red checks.
