kicker: Assessment kit · Day 3 · Facilitators
title: Course check and capstone rubric
sub: The capstone is the course's real assessment: a participant who leaves with a measured, gated, guarded repository of their own has the course.
---

## Check: answers

| # | Answer | Points to draw out |
|---|---|---|
| 1 | An interface at an external boundary (or for a component with two real backends), with backends chosen by config. An internal collaborator with one implementation stays concrete | Interfaces have a cost; spend it at boundaries. |
| 2 | The graph boots with zero infrastructure; tests and new checkouts work offline | The stub is production code selected by config, not a test double. |
| 3 | As decorators wrapping the interface at the composition root; never inside a backend, never doubled over an SDK that already retries | Retry only transient errors, with backoff and jitter. |
| 4 | A chain that hops models rebuilds its context on each hop | Counting context as the budget, the cheaper model wasn't the cheaper choice. |
| 5 | Specifics: which plan, story, commit, next task. The SessionStart hook on `compact` re-injects the plan's header | The window story: ~17K of room after ~150K reloaded. |
| 6 | git checks out tracked files only, and the plan is gitignored | List what your project keeps outside git. |
| 7 | They own disjoint files, and none depends on another's output | `cli.py` in L13 is the counterexample. |
| 8 | Each merge changes what the next lane builds on; the gate after each proves the combination | Rebase, gate once, merge. |
| 9 | One prompt in twenty-five was "keep going" (65 of 1,608); now the agent finishes the authorized block | Stop only for the user's decision, a destructive step, or a blocker. |
| 10 | The second: no more informative than required | A rule on a turn that doesn't need it, a lint run on unfinished code, a review of a review. |

## Capstone rubric

| Element | Meets | Partly | Not yet |
|---|---|---|---|
| Measure | always-loaded characters counted before and after | estimated | not measured |
| Instructions | under 60 lines, facts not advice; one path-scoped rule | over 60 lines, or no rule | none |
| Guard | asks for a real risk in that repository; tested both ways | untested, or denies | none |
| Gate | one command, every failure in one run, saved to a log with its exit status | stops at the first failure | none |
| Skipped check | the team's most-skipped check is now a hook or a gate step | identified, not yet enforced | not identified |

A participant completes the course with Meets on four of five capstone elements and on four of five artifacts on each of Days 1 and 2.

## Lanes: what to watch for

- Three lanes editing `cli.py` and discovering it at merge. Good. Ask what the Day 1 story should have said.
- Lane B inventing a date (today's date at export) without asking the product owner. The facilitator plays the product owner: "the date the expense happened, so you'll need to store it."
- A lane session that can't find its plan. Ask what they copied into the worktree.
