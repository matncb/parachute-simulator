# Docker Guide - Parachute Recovery Simulator

**Version**: 1.0
**Status**: mandatory for all development

---

## 1. Why Docker Is Mandatory

- reproducible scientific runs
- stable dependency versions
- consistent CI/local parity
- easier LLM automation

---

## 2. Minimum Stack

- `sim-core`: Python runtime and CLI
- `quality`: lint/test tools
- optional `cfd` profile for OpenFOAM/SU2 adapters

---

## 3. Quick Start

```bash
# Build image(s)
docker compose build

# Run test suite
docker compose run --rm sim-core pytest

# Run sample scenario
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml
```

---

## 4. Suggested docker-compose Services

1. `sim-core`: main environment
2. `sonarqube`: local quality gate server (optional local)
3. `sonar-db`: postgres backing sonar
4. `docs`: optional docs build/check service

---

## 5. Reproducibility Rules

- pin image tags and Python dependency versions
- do not rely on host-installed tools for official results
- scenario outputs must store image hash and dependency lock hash

---

## 6. Troubleshooting

### Non-reproducible Results

- verify seeds
- verify pinned dependencies
- verify same Docker image digest

### Performance Issues

- profile first
- use optional performance profile with native extensions only after correctness baseline
