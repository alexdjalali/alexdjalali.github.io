kicker: Assessment kit · Day 1 · Facilitators
title: Day 1 check and artifact rubric
sub: The check is formative: participants mark their own and the room discusses the misses. The rubric is for the facilitator's walk-round during L5 and for any certificate of completion.
---

## Check: answers

| # | Answer | Points to draw out |
|---|---|---|
| 1 | CLAUDE.md | Rules load by path, skills when invoked, templates when a skill reads them. |
| 2 | About twenty times | Each always-loaded line is paid on every turn; scoped, it's paid only on the turns that need it. |
| 3 | Any of: style a linter enforces, tutorials, motivational prose, material only some sessions need | "Read on every turn, checked against reality never" is how text rots. |
| 4 | A hook | Instructions are followed usually; a hook runs every time. Rules for judgment, hooks for must-hold. |
| 5 | Standard library, a dependency already in the repo, the shared library | Order matters: the cheapest thing to own comes first. |
| 6 | Release in the last 12 months, compatible license, real production adopters, no open critical advisory | Stars measure attention, not maintenance or fitness. Evidence is checked on the day, never from memory. |
| 7 | Agents made typing cheap; decisions, novelty and what breaks stay expensive | Print what the score means next to the number. |
| 8 | It names no file or decision and doesn't end in a question, task or evidence | Rewrite: "`settle` on 500 people: is O(n log n) fine? checked: 500 balances settle in 2 ms." |
| 9 | `docs/local/plans/`, gitignored | Plans are working notes for the agent, not a deliverable; this is also why worktrees arrive without them (Day 3). |
| 10 | Only for a decision that's the user's, a destructive or outward-facing step, or a blocker | Not to report progress, and never to ask "should I continue?" |

## Artifact rubric

Score each artifact Meets, Partly or Not yet. A participant completes Day 1 with Meets on four of the five.

| Artifact | Meets | Partly | Not yet |
|---|---|---|---|
| `CLAUDE.md` | under 60 lines; layout, commands, cadence, working rules; says what to do when docs and code disagree | over 60 lines or carries style advice | missing, or a pasted generic template |
| Rules | two path-scoped rules with correct `paths:`; standards moved out of CLAUDE.md, not copied | one rule, or rules duplicated in CLAUDE.md | none |
| ADR | two or more options, one stdlib; dated evidence for any library; decision by a person; timeout and failure behavior stated | options without evidence, or a decision the agent made | none |
| Stories | each one commit with testable criteria; five scores with reasons; gaps ending in a question, task or evidence; the missing date found | scores without reasons, or generic gaps | requests copied, not decomposed |
| Plan | `Status: APPROVED`; gaps answered; tasks test-first; at least one agent decision pushed back on | approved without reading, or tasks code-first | no plan |

## What to watch for during the labs

- A 200-line CLAUDE.md "because more context is better". Ask what each line costs on a turn that doesn't need it.
- Rules without frontmatter, which load always and save nothing.
- An ADR where the agent filled in Decision. Ask who will defend it in six months.
- Nobody notices that the CSV request wants a date and `Expense` has none. If no pair finds it by 2:30, ask the room what columns finance asked for.
- Plans approved in under a minute. Ask the pair to read one task aloud.
