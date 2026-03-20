# Testing Protocol for Physical Accuracy

## 1. Zero Tolerance for Physical Inconsistencies

Due to the nature of simulation predicting failure models of rocket recovery, **every unit test must assert conservation of energy and momentum**.

## 2. Testing Levels

1.  **Analytical Verification (Unit Tests)**: 
    *   Compare numerical output of Python/C++ code against exact analytical solutions for simplified cases (e.g., constant gravity, zero air resistance).
2.  **Empirical Validation (Integration Tests)**:
    *   Using *Knacke's Parachute Recovery Systems Design Manual* standard dataset. Run $C_d$ calculator against empirical values. Allowable error margin strictly defined (e.g., $\le 5\%$).
3.  **End-to-End Simulation Tests**:
    *   Compute full trajectory with extreme parameters (density variations, extreme temperature) expecting the code to raise physical exceptions rather than producing NaN outputs.

## 3. Persistent Test Protocol
If a single physical test fails, the CI/CD pipeline triggers an automatic lockdown. No commits may progress until the underlying math is validated. Re-run *all* tests upon failure.

## 4. Automation Tools
*   `pytest` for Python logic.
*   `GoogleTest` for C++ physics core.
*   SonarQube integration verifying branch coverage > 95%.
