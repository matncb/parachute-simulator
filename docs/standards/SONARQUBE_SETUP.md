# SonarQube & Quality Gate Profile

## 1. Requirement
SonarQube validation is mandatory. For the LASC Rocket Simulator, we cannot afford mathematical bugs.

## 2. Thresholds
*   **Coverage**: Minimum 90% (new code). Focus on mathematical modules must be 100%.
*   **Vulnerabilities/Bugs**: 0 Critical, 0 Blocker.
*   **Cognitive Complexity**: Physics code can be inherently complex. Exclude pure ODE derivation blocks from strict cognitive complexity rules, but enforce heavy documentation.

## 3. CI/CD Integration
Configured via GitHub Actions parsing `sonar-project.properties`.
```properties
sonar.projectKey=lasc_parachute_simulator
sonar.organization=your_org
sonar.sources=src
sonar.tests=tests
sonar.python.coverage.reportPaths=coverage.xml
sonar.cfamily.build-wrapper-output=build_wrapper_output_directory
```
