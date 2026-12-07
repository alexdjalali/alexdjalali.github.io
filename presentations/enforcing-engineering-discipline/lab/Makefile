# Tally's checks. `make gate` is the full gate: run it before you push.
.PHONY: fmt lint types test gate

fmt:
	uv run ruff format --check .

lint:
	uv run ruff check .

types:
	uv run basedpyright

test:
	uv run pytest -q

gate:
	uv run ruff format --check . && uv run ruff check . && uv run basedpyright && uv run pytest -q
