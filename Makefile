PYTHON=.venv/bin/python

.PHONY: install lint type test quality run-baseline docker-quality sonar-up sonar-down sonar-logs sonar-bootstrap-local docker-sonar-scan docker-approval docker-native-benchmark docker-native-campaign-benchmark docker-high-fidelity-validate docker-monotonic-validate docker-drift-audit docker-drift-baseline-update docker-performance-budget docker-memory-budget docker-numerical-stability-validate docker-determinism-validate docker-environment-fingerprint docker-release-freeze-baseline docker-release-signoff docker-release-candidate docker-release-candidate-auto docker-branch-coverage-gate docker-library-requalify

install:
	$(PYTHON) -m pip install -e .[dev]

lint:
	$(PYTHON) -m ruff check .

type:
	$(PYTHON) -m mypy src

test:
	$(PYTHON) -m pytest

quality: lint type test

run-baseline:
	$(PYTHON) -m simulator.cli run --scenario scenarios/baseline.yaml

docker-quality:
	docker compose run --rm quality

sonar-up:
	docker compose up -d sonar-db sonarqube

sonar-down:
	docker compose stop sonarqube sonar-db

sonar-logs:
	docker compose logs --tail=80 sonarqube

sonar-bootstrap-local:
	./scripts/setup_sonar_local.sh

docker-sonar-scan:
	@TOKEN="$$SONAR_TOKEN"; \
	if [ -z "$$TOKEN" ] && [ -f .sonar.env ]; then \
		TOKEN=$$(grep '^SONAR_TOKEN=' .sonar.env | head -n1 | cut -d '=' -f2-); \
	fi; \
	if [ -z "$$TOKEN" ]; then \
		echo "ERROR: SONAR_TOKEN is required for docker-sonar-scan (env var or .sonar.env)"; \
		exit 2; \
	fi; \
	docker compose run --rm -e SONAR_TOKEN="$$TOKEN" sonar-scanner

docker-approval: docker-quality docker-sonar-scan

docker-native-benchmark:
	docker compose run --rm sim-core python -m simulator.cli native-benchmark --samples 48

docker-native-campaign-benchmark:
	docker compose run --rm sim-core python -m simulator.cli native-campaign-benchmark --samples 50000

docker-high-fidelity-validate:
	docker compose run --rm sim-core python -m simulator.cli high-fidelity-validate

docker-monotonic-validate:
	docker compose run --rm sim-core python -m simulator.cli monotonic-validate

docker-drift-audit:
	docker compose run --rm sim-core python -m simulator.cli drift-audit

docker-drift-baseline-update:
	docker compose run --rm sim-core python -m simulator.cli drift-baseline-update

docker-performance-budget:
	docker compose run --rm sim-core python -m simulator.cli performance-budget

docker-memory-budget:
	docker compose run --rm sim-core python -m simulator.cli memory-budget

docker-numerical-stability-validate:
	docker compose run --rm sim-core python -m simulator.cli numerical-stability-validate

docker-determinism-validate:
	docker compose run --rm sim-core python -m simulator.cli determinism-validate

docker-environment-fingerprint:
	docker compose run --rm sim-core python -m simulator.cli environment-fingerprint

docker-release-freeze-baseline:
	docker compose run --rm sim-core python -m simulator.cli release-freeze-baseline --output data/release_candidate_validation_baseline.json

docker-release-signoff:
	docker compose run --rm sim-core python -m simulator.cli release-signoff --baseline data/release_candidate_validation_baseline.json --output data/release_candidate_signoff.json --sonar-status passed

docker-release-candidate: docker-quality docker-sonar-scan docker-release-freeze-baseline docker-release-signoff

docker-release-candidate-auto:
	@if [ -z "$$SONAR_TOKEN" ] && [ ! -f .sonar.env ]; then \
		echo "ERROR: configure Sonar token first (run make sonar-bootstrap-local)"; \
		exit 2; \
	fi
	$(MAKE) docker-release-candidate

docker-branch-coverage-gate:
	docker compose run --rm sim-core python -m simulator.cli branch-coverage-gate --coverage-xml coverage.xml

docker-library-requalify:
	docker compose run --rm sim-core python -m simulator.cli library-requalify
