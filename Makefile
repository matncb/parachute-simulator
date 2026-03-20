PYTHON=.venv/bin/python

.PHONY: install lint type test quality run-baseline docker-quality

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
