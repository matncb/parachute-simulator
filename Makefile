PYTHON=.venv/bin/python

.PHONY: install lint type test quality run-baseline docker-quality sonar-up sonar-down sonar-logs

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
