# SonarQube Setup - Parachute Recovery Simulator

**Version**: 1.0
**Status**: mandatory quality gate

---

## 1. Mandatory Quality Gate

No merge to protected branches unless all approval checks pass:

1. `make docker-quality`
2. mandatory Sonar scan with quality gate waiting

Reference command for local approval pipeline:

```bash
SONAR_TOKEN=<token> make docker-approval
```

Recommended minimum gate:

- coverage on new code >= 80%
- critical/blocker bugs = 0
- critical/blocker vulnerabilities = 0
- code smells critical/blocker = 0
- duplication on new code < 3%

---

## 2. Setup Options

1. SonarCloud (fast bootstrap)
2. self-hosted SonarQube (data control)

---

## 3. Required Steps

1. create project key
2. add `SONAR_TOKEN` to CI secrets
3. configure scanner file (`sonar-project.properties`)
4. run tests with coverage before scan
5. enforce PR quality gate check (blocking)

---

## 4. Scanner Baseline

```properties
sonar.sources=src
sonar.tests=tests
sonar.python.coverage.reportPaths=coverage.xml
sonar.qualitygate.wait=true
```

Adapt paths to final repository structure.

---

## 6. CI Enforcement

- CI has a dedicated `sonar-gate` job.
- The pipeline fails if `SONAR_TOKEN` is missing.
- Sonar is not optional for approval.

---

## 5. Physics-Specific Rule Extension

Add custom review checklist for:

- undocumented constants
- missing units in public APIs
- missing uncertainty reporting in primary outputs

These can be enforced via lints/tests and surfaced in CI even if Sonar rule coverage is limited.
