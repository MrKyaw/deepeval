# DeepEval — common verification entry points.
# CI (.github/workflows/test_core.yml et al.) remains the authority;
# these targets mirror its local core equivalents.
PYTHON ?= python3

.PHONY: test lint build verify

test: ## Core test suite (needs: poetry install)
	poetry run pytest tests/test_core -q

lint: ## Ruff + format check (config in pyproject.toml)
	poetry run ruff check .
	poetry run ruff format --check .

build: ## Package build (Poetry)
	poetry build

verify: ## Mirror of CI core gates; must pass before reporting done
	poetry run ruff check deepeval tests/test_core
	poetry run ruff format --check deepeval tests/test_core
	$(PYTHON) -m compileall -q deepeval
	poetry run pytest tests/test_core/test_imports.py tests/test_bands.py -q
