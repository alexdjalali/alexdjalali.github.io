---
paths:
  - "src/**/*.py"
---

## Python in Tally

- Money is `Decimal`, never `float`. Round with `money.CENT`; shares must add up to the total.
- Every public function and class has a one-line docstring saying what it does, not how.
- Type everything; basedpyright runs in strict mode. No `Any`, no suppressions.
- An external call (HTTP, file, clock) sits behind a `Protocol` with a stub, is chosen by
  config, and has an explicit timeout. Retry only transient errors.
- Early returns over nesting; functions under 50 lines.
