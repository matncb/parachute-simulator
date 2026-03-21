# Parachute Recovery Simulator

Physics-oriented parachute recovery simulator with:

1. multi-fidelity drag modeling (`Cd`),
2. opening-load and line reliability estimation,
3. descent trajectory and drift under uncertainty,
4. constrained optimization with Pareto output,
5. release-candidate approval gates (quality, Sonar, physics, performance, reproducibility).

## Execution policy (clear separation)

### Use Mode (official)

- Docker-only
- Required for operational runs and release decisions

### Development Mode (optional)

- Local Python tooling
- Allowed only for coding/debugging
- Not the official approval path

## Current status

- Implemented through Sprint 21.
- Consolidated release-candidate pipeline is available.
- Docker quality and Sonar pipeline are automated.

## Quick start (Docker-first)

```bash
docker compose build
make sonar-bootstrap-local
make docker-release-candidate-auto
```

This runs the full approval path:

1. Docker quality (`ruff`, `mypy`, `pytest`, coverage),
2. Sonar scan + quality gate,
3. release baseline freeze,
4. consolidated release sign-off package.

## Daily use (practical)

1. Choose or create a scenario YAML under `scenarios/`.
2. Run one or more CLI commands with `--scenario`.
3. Inspect JSON output (stdout or `--output` files).

Example daily loop:

```bash
cp scenarios/baseline.yaml scenarios/my_mission.yaml
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/my_mission.yaml
docker compose run --rm sim-core python -m simulator.cli campaign --scenario scenarios/my_mission.yaml --seeds 16 --output data/my_campaign.json
docker compose run --rm sim-core python -m simulator.cli optimize --scenario scenarios/my_mission.yaml
```

If you are unsure about a command:

```bash
python -m simulator.cli help
python -m simulator.cli help run
python -m simulator.cli help campaign
```

For detailed practical usage examples, see:

- [docs/USER_GUIDE.md](docs/USER_GUIDE.md)

## Core Docker commands

```bash
make docker-quality
make docker-sonar-scan
make docker-release-freeze-baseline
make docker-release-signoff
make docker-release-candidate-auto
```

## Main CLI capabilities

- Core physics: `run`, `cd`, `load`, `trajectory`, `stability`, `attitude`, `line-reliability`
- Mission campaign: `campaign`
- Optimization: `optimize`, `pareto`
- Native kernels: `native-benchmark`, `native-campaign-benchmark`
- Validation and hardening:
	- `high-fidelity-validate`, `monotonic-validate`, `drift-baseline-update`, `drift-audit`
	- `performance-budget`, `memory-budget`, `numerical-stability-validate`
	- `determinism-validate`, `environment-fingerprint`
- Release candidate: `release-freeze-baseline`, `release-signoff`
- Geometry/coupling: `mesh-generate`, `cfd-fsi-export`

## Optimization method

The optimizer currently uses an explicit genetic algorithm workflow in `src/simulator/optimization.py`:

- population + generations from scenario config,
- tournament selection,
- crossover,
- mutation,
- elitism,
- feasibility filtering,
- non-dominated Pareto extraction.

## Repository layout

```text
src/simulator/      core implementation
tests/              unit, physics, e2e, regression tests
scenarios/          YAML scenarios
data/               benchmark data and release artifacts
native/             C++ kernels
docs/               technical documentation
scripts/            operational automation scripts
```

## Documentation index

- Overview: [docs/README.md](docs/README.md)
- Detailed usage guide: [docs/USER_GUIDE.md](docs/USER_GUIDE.md)
- Scenario input reference: [docs/SCENARIO_REFERENCE.md](docs/SCENARIO_REFERENCE.md)
- Full runbook: [docs/RUNBOOK.md](docs/RUNBOOK.md)
- Feature audit: [docs/FEATURE_AUDIT.md](docs/FEATURE_AUDIT.md)
- Project status/readiness: [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md)
- RC checklist: [docs/planning/RELEASE_CANDIDATE_CHECKLIST.md](docs/planning/RELEASE_CANDIDATE_CHECKLIST.md)
- Master technical reference: [MAIN.md](MAIN.md)
- Data provenance: [data/README.md](data/README.md)

## Notes about Sonar

- `make sonar-bootstrap-local` creates a local token automatically and writes it to `.sonar.env`.
- `make docker-sonar-scan` reads token from `SONAR_TOKEN` or `.sonar.env`.
