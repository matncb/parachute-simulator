# Parachute Recovery Simulator

Simulador físico para sistemas de recuperação por paraquedas, com foco em:

1. estimativa de `Cd` (multi-fidelidade),
2. cargas de abertura e confiabilidade de linhas,
3. trajetória/deriva sob incerteza,
4. otimização de configuração com restrições,
5. pipeline de validação e release candidate com gates obrigatórios.

## Status do projeto

- Implementação concluída até Sprint 21.
- Pipeline consolidado de release candidate implementado.
- Qualidade Docker validada (`ruff`, `mypy`, `pytest`, cobertura).
- Sonar é gate obrigatório e depende de `SONAR_TOKEN` no ambiente para execução local.

## Instalação

### Opção A: execução local (Python 3.11+)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

### Opção B: execução via Docker (recomendada)

```bash
docker compose build
```

## Uso rápido (CLI)

Exemplo base:

```bash
python -m simulator.cli run --scenario scenarios/baseline.yaml
```

Comandos principais:

- `cd`, `load`, `trajectory`, `stability`, `attitude`
- `campaign`, `optimize`, `pareto`
- `native-benchmark`, `native-campaign-benchmark`
- `high-fidelity-validate`, `monotonic-validate`, `drift-audit`
- `performance-budget`, `memory-budget`, `numerical-stability-validate`
- `determinism-validate`, `environment-fingerprint`
- `release-freeze-baseline`, `release-signoff`

## Make targets úteis

```bash
make docker-quality
make docker-release-freeze-baseline
make docker-release-signoff
```

Pipeline consolidado RC:

```bash
SONAR_TOKEN=<token> make docker-release-candidate-auto
```

Ou com script:

```bash
SONAR_TOKEN=<token> ./scripts/run_release_candidate.sh
```

## Como o projeto funciona

- `src/simulator/physics.py`: modelos físicos (`Cd`, abertura, trajetória, estabilidade).
- `src/simulator/campaign.py`: campanha Monte Carlo de missão.
- `src/simulator/native_kernel.py`: kernels C++ para hotspots com benchmark/equivalência.
- `src/simulator/optimization.py`: otimização multiobjetivo com Pareto.
- `src/simulator/quality_gates.py`: gates de cobertura, performance, memória, estabilidade numérica, determinismo e fingerprint.
- `src/simulator/release_candidate.py`: consolidação de sign-off técnico de release.

## Otimização

O módulo de otimização usa algoritmo genético com:

- população e gerações parametrizadas em cenário,
- seleção por torneio,
- crossover,
- mutação,
- filtros de factibilidade e frente de Pareto não-dominada.

## Estrutura do repositório

```text
src/simulator/      código-fonte principal
tests/              testes unitários/físicos/e2e/regressão
scenarios/          cenários YAML
data/               benchmarks e artefatos de baseline/signoff
native/             kernels C++
docs/               documentação técnica
scripts/            automações operacionais
```

## Documentação

- Visão geral: [docs/README.md](docs/README.md)
- Runbook completo: [docs/RUNBOOK.md](docs/RUNBOOK.md)
- Auditoria funcional: [docs/FEATURE_AUDIT.md](docs/FEATURE_AUDIT.md)
- Estado e prontidão: [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md)
- Checklist de release: [docs/planning/RELEASE_CANDIDATE_CHECKLIST.md](docs/planning/RELEASE_CANDIDATE_CHECKLIST.md)
- Referência mestre: [MAIN.md](MAIN.md)

## Limitações e pré-requisitos de release

- O Sonar não roda sem `SONAR_TOKEN`.
- Sem esse token, você ainda consegue validar localmente toda a parte técnica não-Sonar via `make docker-quality` e comandos de sign-off.
