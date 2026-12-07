# Tally

Split shared expenses and see who owes whom. Python 3.12, uv, stdlib only at runtime.
Read `README.md` and `docs/adr/` before the code; a doc that disagrees with the code is a bug.

## Layout

- `src/tally/` the package: `money` (splitting) → `ledger` (balances) → `store` (JSON file) → `cli`.
  Imports go downward only. `rates` is an external boundary (HTTP).
- `tests/unit/` one test file per module. `docs/adr/` decisions. `docs/local/plans/` plans (gitignored).

## Lifecycle

Decide → plan → implement → verify. Unclear what to build: ask. Structural change: `/adr` first.
Feature or behavior change: `/plan`, wait for approval, then `/implement`, then `/verify`.
A contained bug: `/fix`. Any diff before commit: `/review`, once.

## Checks

| Check | When |
|---|---|
| Format | every edit (the format hook) |
| Unit tests | each red → green |
| `make fast` (lint, types, tests) | once per story, before its commit |
| `make gate` | once, after the last commit, before push |

Run a check once, saving its output: `make gate > /tmp/gate.log 2>&1; echo "exit $?" >> /tmp/gate.log`.
Read the log; never re-run a check to see more of its output. Fix every failure, "pre-existing" included.
Satisfy a check, never silence it: no `# noqa`, no `type: ignore`, no skipped test.

## Working

- Once asked for a piece of work, finish it. Stop only for a decision that is the user's,
  a destructive or outward-facing step, or a blocker. Ask one question at a time.
- Git writes (commit, push, reset) only when asked. Conventional commits: `feat(ledger): …`.
- Never invent a value (a URL, an env var, a rate). Read it, run it, or ask.
