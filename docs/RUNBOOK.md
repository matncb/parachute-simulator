# Runbook Operacional Completo

## 1) Objetivo

Este runbook é o guia de operação ponta-a-ponta do projeto, incluindo:

- execução local na máquina,
- execução completa em Docker,
- configuração automática do Sonar local,
- execução de pipeline de release candidate,
- interpretação dos artefatos e do comportamento do sistema após rodar.

---

## 2) Pré-requisitos

### Execução local

- Linux/macOS (ou WSL2)
- Python 3.11+
- `pip`
- `g++` (para benchmarks nativos C++)

### Execução Docker (recomendada)

- Docker Engine
- Docker Compose

---

## 3) Instalação local (máquina)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

### Validação rápida local

```bash
python -m simulator.cli run --scenario scenarios/baseline.yaml
```

### Qualidade local

```bash
ruff check .
mypy src
pytest
```

---

## 4) Instalação Docker

```bash
docker compose build
```

### Qualidade em Docker

```bash
make docker-quality
```

Esse comando roda:

- lint (`ruff`)
- type-check (`mypy`)
- testes (`pytest` + cobertura)

---

## 5) Configuração Sonar totalmente automática

## (Sem intervenção manual de token)

```bash
make sonar-bootstrap-local
```

Esse comando automatiza:

1. sobe `sonar-db` + `sonarqube`,
2. aguarda Sonar ficar `UP`,
3. gera token via API,
4. salva token em `.sonar.env`.

Depois disso, você pode rodar:

```bash
make docker-sonar-scan
```

Observações:

- o `make docker-sonar-scan` agora aceita token por:
  - variável `SONAR_TOKEN`, ou
  - arquivo `.sonar.env`.
- o arquivo `.sonar.env` está no `.gitignore`.

---

## 6) Pipeline RC completo (objetivo principal em Docker)

### Fluxo automático completo

```bash
make docker-release-candidate-auto
```

Esse alvo executa:

1. `make docker-quality`
2. `make docker-sonar-scan`
3. `make docker-release-freeze-baseline`
4. `make docker-release-signoff`

### Script equivalente

```bash
./scripts/run_release_candidate.sh
```

---

## 7) Comandos funcionais (CLI)

## Física e missão

- `run`
- `cd`
- `load`
- `trajectory`
- `stability`
- `attitude`
- `line-reliability`
- `campaign`

## Otimização

- `optimize`
- `pareto`

## Nativo C++

- `native-benchmark`
- `native-campaign-benchmark`

## V&V e hardening

- `high-fidelity-validate`
- `monotonic-validate`
- `drift-baseline-update`
- `drift-audit`
- `performance-budget`
- `memory-budget`
- `numerical-stability-validate`
- `determinism-validate`
- `environment-fingerprint`

## Release candidate

- `release-freeze-baseline`
- `release-signoff`

## Geometria e acoplamento

- `mesh-generate`
- `cfd-fsi-export`

---

## 8) O que acontece quando você executa

### Exemplo: `run`

- carrega cenário YAML,
- estima `Cd`,
- simula cargas,
- simula trajetória,
- simula estabilidade/attitude,
- retorna payload JSON consolidado.

### Exemplo: `campaign`

- faz variações Monte Carlo com seeds,
- executa física por amostra,
- agrega p50/p95, probabilidade de risco e warnings.

### Exemplo: `optimize`

- executa GA com população/gerações do cenário,
- aplica seleção por torneio, crossover e mutação,
- filtra factibilidade,
- retorna melhores candidatos + frente de Pareto não-dominada.

### Exemplo: `release-signoff`

- agrega quality/sonar/física/performance/reprodutibilidade,
- gera checklist go/no-go,
- escreve artefato final JSON de decisão.

---

## 9) Artefatos gerados

- `coverage.xml` (cobertura para Sonar)
- `data/release_candidate_validation_baseline.json`
- `data/release_candidate_signoff.json`
- `data/verification/feature_verification_summary.json`

---

## 10) Critério de pronto para release

Projeto está pronto para release quando:

- `make docker-quality` passa,
- `make docker-sonar-scan` passa,
- `make docker-release-signoff` retorna `all_passed=true`.

Esse estado é exatamente o que o pipeline consolidado `docker-release-candidate-auto` valida.
