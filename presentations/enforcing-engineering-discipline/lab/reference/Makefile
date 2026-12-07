# Tally's checks, as the course leaves them. Independent checks never stop each other:
# `;` not `&&`, so one run reports every failure. Save the output once and read the log:
#   make gate > /tmp/gate.log 2>&1; echo "exit $?" >> /tmp/gate.log
.PHONY: fmt lint types test fast gate

fmt:
	uv run ruff format --check .

lint:
	uv run ruff check .

types:
	uv run basedpyright

test:
	uv run pytest -q

# Per story, before its commit.
fast:
	@status=0; \
	uv run ruff check . || status=1; \
	uv run basedpyright || status=1; \
	uv run pytest -q || status=1; \
	exit $$status

# Once, after the last commit. Format runs first because lint depends on it.
gate:
	@status=0; \
	uv run ruff format --check . || status=1; \
	uv run ruff check . || status=1; \
	uv run basedpyright || status=1; \
	uv run pytest -q || status=1; \
	exit $$status
