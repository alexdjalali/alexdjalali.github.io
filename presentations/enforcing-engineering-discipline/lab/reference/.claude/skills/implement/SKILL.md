---
name: implement
description: Implement an approved plan story by story with TDD — failing test, least code, refactor — one commit per story after the fast checks pass. Use after /plan is approved.
---

**Input:** a plan with `Status: APPROVED`. **Output:** one commit per story, then `/verify`.

1. Re-read the plan. If it isn't approved, stop and say so.
2. For each task: write the failing test and run it (it must fail because the behavior is
   missing); write the least code that passes; refactor while green. Unit tests only here.
3. Refresh every doc the story touches (docstrings, README, ADR) in the same story.
4. Story done: run `make fast` once, saving the log. Red: fix, re-run only the failing step.
5. Commit the story (`feat(<scope>): …`), record its SHA in the plan, and go on to the next.
   Don't stop between stories to report progress.
6. After the last story, hand off to `/verify`.
