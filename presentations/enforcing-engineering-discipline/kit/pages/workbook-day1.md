kicker: Participant workbook · Day 1 · Decide
title: The lifecycle, written down
sub: Five labs in the Tally repository. Work in pairs, one keyboard, swap at each lab. Boxes are for your notes; the check at the end is for you, not a grade.
---

[TOC]

## Before the first lab

You set up Tally before the course ([setup](setup.html)). Open a terminal in `tally-lab`, start `claude`, and keep a second terminal for running commands yourself. Read `README.md` and `src/tally/` before you ask the agent anything. Every lab today produces a file you'll use tomorrow, so commit at the end of each one:

```sh
git add -A && git commit -m "docs: L1 CLAUDE.md"     # your own message per lab
```

Two rules for the whole day. Don't fix Tally's code yet: today is decisions, and the gaps you find go in your notes. And don't open `reference/` until a lab says to; it's the answer, and reading it first teaches you nothing.

<div class="write">Gaps I noticed in Tally while reading (file and what's wrong):</div>

## L1 · Write the always-loaded file {#l1}

**Goal.** A `CLAUDE.md` at the repository root that tells any agent what Tally is and how to work in it, in under 60 lines. It loads on every turn of every session, so every line has to earn its place.

1. Ask Claude to draft it:

    ```text
    Read README.md, pyproject.toml, Makefile and src/tally/. Draft a CLAUDE.md for this
    repository: what it is, its layout and which way imports go, the commands to run its
    checks, and how you should work here. Don't write style advice the linter already
    enforces. Show me the draft; don't write the file yet.
    ```

2. Read the draft as its next reader will, an agent with no other context. Cut anything that is advice rather than fact, anything a linter enforces, and anything only some sessions need (those become rules in L2).
3. Add a line about the README. It promises `tally settle`, which doesn't exist. What should an agent do when a doc and the code disagree?
4. Write the file and measure it: `wc -lc CLAUDE.md`.
5. Now open `reference/CLAUDE.md` and compare. Note one thing you have that it doesn't, and one thing it has that you'd take.

<div class="write">Lines and characters: ______ / ______. One thing I'd take from the reference:</div>

<div class="cue done" markdown>
`CLAUDE.md` exists, is under 60 lines, names the check commands, and says what to do when docs and code disagree.
</div>

## L2 · Scope the rules {#l2}

**Goal.** Standards that only matter for some files load only for those files.

1. Create `.claude/rules/python.md` with frontmatter scoping it to source files:

    ```markdown
    ---
    paths:
      - "src/**/*.py"
    ---

    ## Python in Tally
    ```

    Move into it every Python standard from your CLAUDE.md, and add the two that Tally most needs: money is `Decimal` and shares must add up to the total; an external call sits behind an interface, chosen by configuration, with an explicit timeout.
2. Create `.claude/rules/testing.md` scoped to `tests/**/*.py`: failing test first; for bug fixes, the test comes after the fix and is proven by a revert; unit tests mock only external boundaries; every test says why it matters and what it tests.
3. Measure `CLAUDE.md` again.
4. Start a new `claude` session, ask it to open `tests/unit/test_money.py`, then ask which project rules it has loaded and what they say. Do the same with `README.md` open instead.

<div class="write">CLAUDE.md before / after (characters): ______ / ______. What loaded with the test file open? With only the README?</div>

**Other tools.** Cursor reads `.cursor/rules/*.mdc` with `globs:`; GitHub Copilot reads `.github/instructions/*.instructions.md` with `applyTo:`, plus `.github/copilot-instructions.md` and `AGENTS.md`. Same idea, different frontmatter.

## L3 · An ADR for the rates client {#l3}

**Goal.** A decision record for how Tally gets exchange rates, written before anyone touches `rates.py`.

1. Read `src/tally/rates.py`, `tests/unit/test_rates.py` and `docs/requests/multi-currency.md`. Run `uv run pytest -q tests/unit/test_rates.py` and read the failure.
2. Write `docs/adr/0001-<title>.md` from `reference/docs/adr/0000-template.md`, yourself or with the agent:

    ```text
    Draft an ADR for how Tally should fetch exchange rates. Read rates.py, its test and
    docs/requests/multi-currency.md first. Give at least two options, one of them the
    Python standard library. For any third-party library, check today and record: its last
    release date, its license, who uses it in production, and any open security advisory.
    Recommend one option and leave the Decision section for me.
    ```

3. Check every fact it recorded about a library: open the project's release page and its license yourself. Anything it couldn't verify must say so.
4. Make the decision and write it in. Include what the client does when the service is slow or down.

<div class="write">Our decision, in one sentence. What happens when the rates service hangs?</div>

<div class="cue done" markdown>
The ADR has two or more options with evidence and a date, a decision made by a person, and a stated timeout and failure behavior.
</div>

## L4 · Stories and scores {#l4}

**Goal.** Both product requests turned into stories an agent can finish, scored on what's actually expensive.

1. Read `docs/requests/settle-up.md` and `docs/requests/multi-currency.md`.
2. Split each into stories: one commit each, testable on its own, with acceptance criteria someone could check. Use `reference/docs/stories/TEMPLATE.md`.
3. Score each story 1 to 3 on each axis, with a short reason:

    | Axis | 1 | 3 |
    |---|---|---|
    | Decisions | none open | several, a person must make them |
    | Novelty | done before in this repo | nothing like it here |
    | Operational surface | code only | config, data format, deploy, permissions |
    | Blast radius | one command misbehaves | every balance could be wrong |
    | Context cost | one module | most of the repo |

4. List gaps and unknowns. Each names a file or decision and ends in a question for the product owner, a task, or `checked: <evidence>`. Read the requests closely: at least one asks for something Tally doesn't store.
5. For the multi-currency stories, write down which files each one owns. Could three people work on them at once without touching the same file?

<div class="write">Our hardest gap, and the question it ends in:</div>

<div class="write">Multi-currency stories and the files each owns:</div>

## L5 · Write /plan, then use it {#l5}

**Goal.** A planning skill, and an approved plan for settle-up that the agent will implement tomorrow.

1. Create `.claude/skills/plan/SKILL.md`. The frontmatter needs a `name` and a `description`; the description decides when the skill fires, so say what it does and when to use it. The body is numbered steps: read docs then code; write gaps and ask them one at a time; split into scored stories; tasks test-first; write `docs/local/plans/<slug>.md`; show it and stop.
2. Copy `reference/docs/plans/TEMPLATE.md` to `docs/plans/TEMPLATE.md` and point the skill at it.
3. Run `/plan docs/requests/settle-up.md`. Answer its questions. If it decided something that was yours to decide ("fewest payments" has more than one reading), push back.
4. Read the plan. Approve it, or send it back with one specific change. On approval, set `Status: APPROVED`.
5. Compare your skill with `reference/.claude/skills/plan/SKILL.md`.

<div class="write">One thing the agent decided that should have been ours:</div>

<div class="cue done" markdown>
`docs/local/plans/settle-up.md` exists with `Status: APPROVED`, gaps answered, stories scored, and test-first tasks. Keep it: `/implement` runs it at 10:45 tomorrow.
</div>

## Day 1 check {#check}

Five minutes, on your own. Answers are discussed in the room.

1. Which loads on every turn: CLAUDE.md, a path-scoped rule, a skill body, or a template?
2. A rule is relevant on 1 turn in 20. Roughly how much cheaper is it as a path-scoped rule than as a line in CLAUDE.md?
3. Name one thing that should never go in CLAUDE.md.
4. Something must hold every time, such as no force-push to main. Rule or hook? Why?
5. In adopt-before-build, what comes before "a well-regarded third-party tool"?
6. Name two pieces of evidence you check before adopting a library. Why aren't GitHub stars one of them?
7. Why score stories on decisions and blast radius instead of in story points?
8. A gap reads "performance might be an issue". What's wrong with it?
9. Where does the plan live, and why is that folder gitignored?
10. After the plan is approved, when may the agent stop and ask you something?
