# Full Operational Runbook (Docker-First)

## Mode separation (important)

### Use Mode (official)

- Docker-only
- This is the path for production-like execution and approval

### Development Mode (optional)

- Local Python commands for code iteration/debugging
- Not the official release approval path

For hands-on command examples, see [USER_GUIDE.md](USER_GUIDE.md).

## 1) Purpose

This runbook describes the full operational path for the project with Docker as the primary runtime:

- full quality and Sonar setup,
- release-candidate pipeline,
- command-level behavior,
- generated artifacts and go/no-go criteria.

Local Python execution is optional and intended only for debugging/development.

---

## 2) Prerequisites

- Docker Engine
- Docker Compose

Optional (for local-only debugging):

- Python 3.11+
- `g++`

---

## 3) Bootstrap and first full run

```bash
docker compose build
make sonar-bootstrap-local
make docker-release-candidate-auto
```

What this does:

1. builds images,
2. starts SonarQube and database,
3. auto-generates local Sonar token,
4. runs quality + Sonar + release freeze + release sign-off.

---

## 4) Sonar automation details

### Automatic setup

```bash
make sonar-bootstrap-local
```

This runs `scripts/setup_sonar_local.sh`, which:

1. starts `sonar-db` and `sonarqube`,
2. waits until Sonar status is `UP`,
3. calls Sonar API to generate a token,
4. writes token into `.sonar.env`.

### Scan command

```bash
make docker-sonar-scan
```

Token resolution order:

1. `SONAR_TOKEN` env var,
2. `.sonar.env` file.

---

## 5) Full release-candidate pipeline

### Single command

```bash
make docker-release-candidate-auto
```

### Expanded sequence

1. `make docker-quality`
2. `make docker-sonar-scan`
3. `make docker-release-freeze-baseline`
4. `make docker-release-signoff`

### Equivalent shell script

```bash
./scripts/run_release_candidate.sh
```

---

## 6) Functional command map

### Physics core

- `run`
- `cd`
- `load`
- `trajectory`
- `stability`
- `attitude`
- `line-reliability`

### Mission and optimization

- `campaign`
- `optimize`
- `pareto`

### Native acceleration

- `native-benchmark`
- `native-campaign-benchmark`

### Validation and quality gates

- `high-fidelity-validate`
- `monotonic-validate`
- `drift-baseline-update`
- `drift-audit`
- `performance-budget`
- `memory-budget`
- `numerical-stability-validate`
- `determinism-validate`
- `environment-fingerprint`

### Release-candidate operations

- `release-freeze-baseline`
- `release-signoff`

### Geometry and coupling

- `mesh-generate`
- `cfd-fsi-export`

---

## 7) Runtime behavior after execution

### `run`

- loads scenario YAML,
- computes drag,
- computes opening loads,
- computes trajectory,
- computes stability/attitude outputs,
- returns a consolidated JSON report.

### `campaign`

- executes seed-based Monte Carlo sampling,
- computes mission risk aggregates (p50/p95 and risk probabilities),
- emits warnings for high-risk envelopes.

### `optimize`

- executes GA operators (selection/crossover/mutation/elitism),
- applies feasibility constraints,
- emits feasible candidate set and non-dominated Pareto front.

### `release-signoff`

- aggregates quality, Sonar, physics, performance, and reproducibility gates,
- emits machine-readable go/no-go package.

---

## 8) Generated artifacts

- `coverage.xml`
- `data/release_candidate_validation_baseline.json`
- `data/release_candidate_signoff.json`
- optional verification outputs under `data/verification/`

---

## 9) Release readiness criteria

Release is ready only when:

- `docker-quality` passes,
- `docker-sonar-scan` passes,
- `release-signoff` returns `all_passed=true`.

---

## 10) Optional local execution (debug only)

If needed:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
python -m simulator.cli run --scenario scenarios/baseline.yaml
```

This path is not the official approval path.
