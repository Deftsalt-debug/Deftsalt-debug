.PHONY: verify lint typecheck test build
verify: lint typecheck test build
lint:
	python -m ruff check .
	python -m ruff format --check .
typecheck:
	python -m mypy --strict .
test:
	python -m unittest -v
build:
	python preview.py
