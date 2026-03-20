# Verification, Validation, and Error Budget (V&V)

**Version**: 1.0
**Date**: March 20, 2026

---

## 1. Purpose

Guarantee that no physically misleading result is delivered as reliable output.

---

## 2. Verification vs Validation

- **Verification**: solving equations right
- **Validation**: solving the right equations for the target phenomenon

Both are mandatory.

---

## 3. V&V Matrix Structure (Mandatory)

For each model component:

- Model ID
- Equation set
- Assumptions
- Numerical method
- Code module
- Verification tests
- Validation references
- Validity domain
- Known failure modes
- Current confidence class

---

## 4. Error Sources to Track

1. model-form error
2. parameter uncertainty
3. numerical discretization/integration error
4. geometry/mesh approximation error
5. input uncertainty (wind, atmosphere, mass properties)

Total uncertainty reporting must at least provide conservative bounds.

---

## 5. Verification Procedures

1. dimensional consistency checks
2. limiting-case tests
3. conservation or monotonicity checks where applicable
4. convergence studies (time-step, mesh where relevant)

---

## 6. Validation Procedures

1. compare with Knacke-based reference cases
2. compare with selected open literature datasets
3. trend validation under parametric sweeps
4. cross-fidelity consistency checks

---

## 7. Confidence Classes

- **Class A**: validated within target domain with stable uncertainty behavior
- **Class B**: partially validated, acceptable for preliminary design only
- **Class C**: exploratory, not for safety-critical conclusions

Outputs must include class label.

---

## 8. Release-Blocking Rules

Block release when any of the following occurs:

- missing validation for a P0 module (`Cd`, line load)
- unresolved convergence failure in production configuration
- uncertainty report unavailable for primary outputs
- failed regression or physical sanity tests

---

## 9. Persistent Retest Protocol

If any mandatory test fails:

1. fix root cause
2. rerun full mandatory suite
3. update regression set to prevent recurrence

No exceptions.
