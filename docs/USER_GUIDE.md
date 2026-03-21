# User Guide (How to Actually Use the Simulator)

## 1. Which mode should you follow?

### Mode A — Use Mode (recommended)

Use this mode if your goal is to run the simulator and generate decision artifacts.

- Runtime: Docker only
- Includes official gates and reproducibility checks
- This is the official operational path

### Mode B — Development Mode (optional)

Use this mode only if you are editing code.

- Runtime: local Python + tooling
- Faster iteration for developers
- Not the official release approval path

---

## 2. Use Mode (Docker-only) — step by step

## What you must specify (and where)

To run the simulator, the required input is a **scenario YAML file**.

Where you specify it:

- in `scenarios/*.yaml` files,
- passed through `--scenario` argument in command line.

Examples:

- `--scenario scenarios/baseline.yaml`
- `--scenario scenarios/my_mission.yaml`

Scenario field reference:

- `docs/SCENARIO_REFERENCE.md`

## Step 1 — Build containers

```bash
docker compose build
```

## Step 2 — Bootstrap Sonar automatically

```bash
make sonar-bootstrap-local
```

What this does:

1. Starts Sonar DB and SonarQube
2. Waits until SonarQube is `UP`
3. Generates token via API
4. Saves token in `.sonar.env`

## Step 3 — Run full release-candidate pipeline

```bash
make docker-release-candidate-auto
```

This command runs all required checks and artifact generation:

1. `make docker-quality`
2. `make docker-sonar-scan`
3. `make docker-release-freeze-baseline`
4. `make docker-release-signoff`

## Step 4 — Validate final result

Open and inspect:

- `data/release_candidate_signoff.json`

Release-ready means:

- `all_passed` is `true`

---

## 3. Practical command examples (Use Mode)

All commands below run inside Docker.

Output behavior (new default):

- Human-readable + metric explanation by default
- `--explain full` for more detailed human output
- `--format json` for machine-readable automation
- `--report-md <path>` for a full structured markdown report

Quick onboarding command:

```bash
docker compose run --rm sim-core python -m simulator.cli learn
```

## Quick day-to-day recipes

### Recipe A — "I want a full simulation report"

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml
```

Need JSON for script parsing?

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml --format json
```

Need a complete technical report in markdown?

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml --report-md reports/run_report.md
```

### Recipe B — "I want mission risk summary"

```bash
docker compose run --rm sim-core python -m simulator.cli campaign --scenario scenarios/baseline.yaml --seeds 16 --output data/campaign_report.json
```

### Recipe C — "I want optimized design candidates"

```bash
docker compose run --rm sim-core python -m simulator.cli optimize --scenario scenarios/baseline.yaml
```

### Recipe D — "I want release decision (go/no-go)"

```bash
make docker-release-candidate-auto
```

## Core physics summary

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml
```

Expected output highlights:

- `cd`
- `loads`
- `trajectory`
- `stability`
- `attitude`

## Drag coefficient only

```bash
docker compose run --rm sim-core python -m simulator.cli cd --scenario scenarios/baseline.yaml
```

Output highlights:

- `cd`
- `model_level`
- `reynolds_number`
- `uncertainty_pct`

## Opening load only

```bash
docker compose run --rm sim-core python -m simulator.cli load --scenario scenarios/baseline.yaml
```

Output highlights:

- `peak_total_load_n`
- `critical_line_load_n`
- `reliability_index`
- `structural_margin_ratio`

## Trajectory only

```bash
docker compose run --rm sim-core python -m simulator.cli trajectory --scenario scenarios/baseline.yaml
```

Output highlights:

- `terminal_velocity_m_s`
- `descent_time_s`
- `drift_distance_p90_m`
- `touchdown_velocity_p95_m_s`

## Mission campaign

```bash
docker compose run --rm sim-core python -m simulator.cli campaign --scenario scenarios/baseline.yaml --seeds 16 --output data/campaign_report.json
```

Output highlights:

- `risk_summary`
- `overload_risk_probability`
- `hard_touchdown_risk_probability`

Generated file:

- `data/campaign_report.json`

## Optimization (genetic algorithm)

```bash
docker compose run --rm sim-core python -m simulator.cli optimize --scenario scenarios/baseline.yaml
```

Output highlights:

- `feasible_candidates`
- `pareto_front`

Pareto-only view:

```bash
docker compose run --rm sim-core python -m simulator.cli pareto --scenario scenarios/baseline.yaml
```

## Validation and hardening checks

```bash
docker compose run --rm sim-core python -m simulator.cli high-fidelity-validate
docker compose run --rm sim-core python -m simulator.cli monotonic-validate
docker compose run --rm sim-core python -m simulator.cli performance-budget
docker compose run --rm sim-core python -m simulator.cli memory-budget
docker compose run --rm sim-core python -m simulator.cli numerical-stability-validate
docker compose run --rm sim-core python -m simulator.cli determinism-validate
docker compose run --rm sim-core python -m simulator.cli environment-fingerprint
```

## Release artifacts directly

```bash
docker compose run --rm sim-core python -m simulator.cli release-freeze-baseline --output data/release_candidate_validation_baseline.json
docker compose run --rm sim-core python -m simulator.cli release-signoff --baseline data/release_candidate_validation_baseline.json --output data/release_candidate_signoff.json --sonar-status passed
```

---

## 4. What happens internally when you run commands?

### `run`

- Loads scenario (`scenarios/*.yaml`)
- Computes `Cd` (auto-selects model level)
- Computes opening loads and line metrics
- Computes trajectory and drift metrics
- Computes stability and attitude outputs
- Returns one consolidated report (human by default, JSON with `--format json`)

### `optimize`

- Initializes GA population
- Evaluates fitness under constraints
- Evolves with selection/crossover/mutation
- Keeps elite candidates
- Returns feasible candidates + non-dominated Pareto front

### `release-signoff`

- Reads frozen baseline
- Runs all mandatory gates
- Aggregates gate status into checklist
- Writes machine-readable go/no-go report

---

## 5. Benchmark data and Knacke question

Current benchmark files are operational fixtures in `data/` and are used by tests/validation logic.

- They are Knacke-guided at methodology level,
- but they are not yet fully row-tagged with explicit citation metadata.

For strict traceability policy, see:

- `data/README.md`

Additional references:

- `README.md`
- `docs/SCENARIO_REFERENCE.md`

---

## 6. Development Mode (optional)

Use only if you are changing code.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
ruff check .
mypy src
pytest
```

Again: this mode is for development convenience only; official run/approval is Docker-first.
