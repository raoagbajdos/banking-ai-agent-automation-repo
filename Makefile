.PHONY: setup check lint format test docs-check catalogue screenshots node-test

setup:
	uv sync --locked

check: lint docs-check test node-test
	uv run python scripts/generate_schemas.py --check
	uv run banking-agent validate

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff format .

test:
	uv run pytest -q

docs-check:
	uv run python scripts/check_docs.py

catalogue:
	uv run banking-agent build-site --output dist/catalogue

screenshots:
	uv run --group browser python scripts/check_browser.py --site dist/catalogue --screenshots docs/screenshots

node-test:
	node --test packages/cli/test/*.test.mjs
