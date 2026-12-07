kicker: Participant workbook · Day 2 · Build & Ship
title: Checks that run once
sub: Today the agent writes code. Every check you add has to earn its running cost, and every claim of "done" needs evidence from this session.
---

[TOC]

## Before the first lab

Start from yesterday's repository: your `CLAUDE.md`, two rules, the ADR, the stories, and the approved plan in `docs/local/plans/`. If your plan didn't get approved, take `reference/docs/plans/TEMPLATE.md` and the settle-up stories from the share-out, and finish it in the first ten minutes.

## L6 · Fix the lost cent {#l6}

**Goal.** A bug fixed at its root cause, pinned by a test that is proven to catch it.

1. Reproduce it yourself first:

    ```sh
    export TALLY_FILE=/tmp/tally-l6.json; rm -f $TALLY_FILE
    uv run tally add ana 100 ana ben cal
    uv run tally balances
    ```

    Add the balances up. They should sum to zero. Do they?
2. Write `.claude/skills/fix/SKILL.md`: reproduce; state the root cause in one sentence (or one hypothesis, tested one change at a time); the smallest fix; then the test that fails because the bug existed; then the revert proof; then `make fast` (or your tests and linters) once.
3. Run `/fix` with the symptom from step 1. Don't tell it the cause.
4. Watch the revert proof. The agent must undo its fix by editing, run the test and see it fail, then redo the fix and see it pass. A test that passes with the fix reverted pins nothing. (It must not use `git stash` for this; why not?)
5. Second bug, same skill: `src/tally/store.py` has a `# type: ignore`. Remove it and ask the agent what it was hiding. Hint: compare an `Expense` you build in code with one loaded back from the file.

<div class="write">Root cause of the lost cent, in one sentence. What did the type: ignore hide?</div>

<div class="cue done" markdown>
Shares always sum to the total; a test fails with the fix reverted and passes with it; the suppression is gone and the loaded expense equals the saved one.
</div>

## L7 · Build settle-up {#l7}

**Goal.** Yesterday's approved plan, implemented story by story, test-first, one commit per story.

1. Write `.claude/skills/implement/SKILL.md`. It refuses an unapproved plan. Per task: failing test, run it, see it fail for the right reason; least code; refactor while green. Docs the story touches change in the same story. Per story: fast checks once, then a commit with a conventional message, the SHA recorded in the plan. No stopping between stories to report.
2. Run `/implement docs/local/plans/settle-up.md`.
3. Don't interrupt it. Instead, note every moment you wanted to, and why.
4. When it's done, run the program yourself with three or four people and uneven amounts, and check the payments by hand.

<div class="write">Where I wanted to interrupt, and whether I should have:</div>

<div class="write">My hand-checked case: inputs, expected payments, actual payments.</div>

## L8 · One gate, every failure {#l8}

**Goal.** A gate that reports every failure in one run, and an edit hook that formats and does nothing else.

1. Restore the original gate if you changed it, then run it once, saving everything:

    ```sh
    make gate > /tmp/gate.log 2>&1; echo "exit $?" >> /tmp/gate.log
    ```

    Read the log. How many problems does it report? Now run each check by hand (`uv run ruff format --check .`, `uv run ruff check .`, `uv run basedpyright`, `uv run pytest -q`). How many problems are there really?
2. Rewrite the `gate` target so independent checks never stop each other (`;` and a status variable, not `&&`), keeping format first. Add a `fast` target with lint, types and tests, for each story's commit.
3. Write `.claude/hooks/format_on_edit.py`, a PostToolUse hook for `Edit|Write`. It reads the hook's JSON on stdin, formats the edited `.py` file with ruff, and exits. If the edit added a `print(` outside `cli.py`, it says so on stderr and exits 2, which shows the message to the agent. It never runs the linter.
4. Wire it in `.claude/settings.json` (the reference shows the shape) and make one edit through Claude to see it fire.
5. Run the new gate once, saved to a log. Fix what it reports; then re-run only the step that failed, and the full gate once more at the end.

<div class="write">Problems the old gate showed: ____. Problems that existed: ____. Why does a per-edit lint make an agent slower?</div>

<div class="cue done" markdown>
`make gate` reports every failing check in one run and exits non-zero if any failed; the edit hook formats without linting; the gate is green.
</div>

## L9 · Two guards, tested both ways {#l9}

**Goal.** Hooks that put a decision in front of a person, and tests that prove they fire.

1. Write `.claude/hooks/guard_bash.py`, a PreToolUse hook for `Bash`. When the command force-pushes, skips hooks (`--no-verify`, and any prefix of it git accepts, such as `--no-veri`), resets hard, discards changes with `checkout --`, or deletes `~` or `/` recursively, print:

    ```json
    {"hookSpecificOutput": {"hookEventName": "PreToolUse",
      "permissionDecision": "ask", "permissionDecisionReason": "guard_bash: <why>"}}
    ```

    Otherwise print nothing. Split the command the way the shell does (Python's `shlex`), so `make fast; git push --force` is caught and `echo "git push --force"` isn't.
2. Write `.claude/hooks/guard_suppressions.py` for `Edit|Write`: ask when the new text has more `# noqa`, `type: ignore` or `pyright: ignore` markers than the text it replaces.
3. Tests in `tests/hooks/`: each guard asks for every case it should, stays quiet for ordinary commands, and one end-to-end test pipes JSON in and reads the decision out.
4. Wire both and try to trip them through Claude. Approve one, decline one.
5. Compare with `reference/.claude/hooks/` and `tests/hooks/`.

<div class="write">A case our first version got wrong:</div>

## L10 · Review and verify settle-up {#l10}

**Goal.** One review over the whole settle-up chain, fixes in one commit, a real run, and the full gate once, last.

1. Write `.claude/skills/review/SKILL.md`: read the diff and the plan; check that it does what the plan says, that each behavior is pinned by a test, that docs are current, that no rule is broken. Findings as `tier · file:line · problem · fix`, tiers `must_fix`, `should_fix`, `suggestion`. "No findings" is an allowed answer.
2. Write `.claude/skills/verify/SKILL.md`: cite a test or command for every acceptance criterion; run `/review` once over all the plan's commits; fix every finding in one commit, checked against the findings and never re-reviewed; run the program on a real case; run the gate once; record `Full gate: green @ <sha>` in the plan.
3. Run `/verify docs/local/plans/settle-up.md`.
4. Does the README still promise anything Tally doesn't do?

<div class="write">Findings by tier, and the SHA the gate passed on:</div>

<div class="cue done" markdown>
The plan reads `Status: VERIFIED` with a gate SHA; the settle-up branch has one commit per story plus at most one review-fix commit; the README is true.
</div>

## Day 2 check {#check}

1. In TDD with an agent, why does "verify it fails" matter as much as "make it pass"?
2. For a bug fix, when is the test written, and how do you prove it pins the bug?
3. A unit test of `rates.py` should mock what, and where?
4. Name the five rows of the cadence table and when each runs.
5. Why does a format-only edit hook beat a lint-on-every-edit hook?
6. What's wrong with `make test | tail` followed by running `make test` again?
7. Why `a; b; c` instead of `a && b && c` in a gate?
8. A guard can deny or ask. Why ask?
9. How do you know a guard isn't silently broken?
10. Why are review fixes never reviewed again?
