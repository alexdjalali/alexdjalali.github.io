---
name: plan
description: Plan a feature or behavior change before any code — read the docs and code, list gaps and unknowns, split the work into stories (one commit each) with tasks, and write the plan to docs/local/plans/. Use when asked to build, add or change behavior.
---

**Input:** a request (a file in `docs/requests/` or a sentence). **Output:** a plan file and a request for approval. No code.

1. Read `CLAUDE.md`, `README.md`, `docs/adr/`, then the modules the request touches.
2. Write **Gaps & Unknowns**: each item names a file or decision and ends in a question for
   the user, a task, or `checked: <evidence>`. Ask the questions one at a time, now.
3. Split into stories. Each story is one commit, independently testable, and scored 1–3 on
   decisions, novelty, operational surface, blast radius and context cost.
4. Per story, list tasks: the failing test first, then the code, then the docs it changes.
5. Write `docs/local/plans/<slug>.md` from `docs/plans/TEMPLATE.md` with `Status: PENDING`.
6. Show the plan and stop. Approval is the only gate; on approval set `Status: APPROVED` and
   hand off to `/implement`.
