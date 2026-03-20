# LLM Agents Guide - Parachute Recovery Simulator

**Version**: 1.0
**Status**: mandatory for project workflow

---

## 1. Development Model

This repository is designed for 100% LLM-assisted implementation with strict human validation of physics assumptions and outputs.

---

## 2. Required Context for Most Tasks

Load before coding:

1. `MAIN.md`
2. `docs/planning/02-prd.md`
3. `docs/planning/07-vnv-and-error-budget.md`
4. relevant file in `docs/physics/`
5. `docs/standards/CODING_STANDARDS.md`
6. `docs/standards/TESTING_PROTOCOL.md`

---

## 3. Prompting Pattern

Use this pattern:

1. objective and constraints
2. expected equations/methods
3. acceptance tests required
4. uncertainty/reporting requirements

Example objective:

- "Implement `Cd` estimator with model-level metadata and out-of-domain warning behavior"

---

## 4. MCP and Tooling Policy

Use MCP and local tooling for:

- structured codebase search
- controlled file edits
- deterministic test execution
- traceability updates

Agents must never skip required tests after touching physics modules.

---

## 5. Safety Rules for LLM-Generated Physics Code

1. do not invent constants without source trace
2. do not suppress warnings to pass tests
3. do not claim validation without benchmark evidence
4. always include units and assumptions

---

## 6. Review Checklist Before Merge

- equations documented in `docs/physics`
- V&V matrix entry updated
- tests and quality gates pass
- uncertainty output present for P0 metrics

---

## 7. Recommended Operational Loop

1. small scoped change
2. run targeted tests
3. run full required suite
4. update docs and traceability
5. merge only when all gates are green
