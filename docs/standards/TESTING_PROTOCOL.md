# Testing Protocol - Parachute Recovery Simulator

**Version**: 1.0
**Status**: mandatory and release-blocking

---

## 1. Critical Rule

If any required test fails, the pipeline is considered failed.
After fixing, rerun the full mandatory suite.

---

## 2. Test Layers

1. Unit tests (math functions, parsers, contracts)
2. Integration tests (module coupling)
3. Regression tests (historical bugs + reference scenarios)
4. Physics sanity tests (limits, monotonic trends, dimension checks)
5. Validation tests (benchmark cases)
6. CLI acceptance tests
7. Performance budget checks (runtime bounds for key scenarios)

---

## 3. Priority Validation Requirements

### For `Cd` module

- benchmark error must meet predefined tolerance
- report confidence class and uncertainty interval
- must fail/warn on out-of-domain usage

### For line-load module

- trend checks for deployment speed/mass variations
- peak load consistency checks under controlled sweeps

---

## 4. Anti-False-Confidence Checks

- block outputs that omit uncertainty metadata for P0 metrics
- block outputs with invalid units or missing reference area declaration
- block outputs from unconverged numerical runs

---

## 5. Persistent Protocol

On any failure:

1. root-cause analysis
2. fix and add regression test if applicable
3. rerun full mandatory suite
4. only then allow merge

---

## 6. Minimum Coverage Targets

- line coverage >= 85%
- branch coverage >= 80%
- mutation testing for critical physics kernels (target threshold defined per module)

---

## 7. Benchmark Policy

Maintain versioned benchmark set with:

- source reference
- scenario definition
- expected range
- tolerance rationale

No tolerance may be changed without documented justification.
