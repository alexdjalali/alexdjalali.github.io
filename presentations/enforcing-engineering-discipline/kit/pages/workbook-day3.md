kicker: Participant workbook · Day 3 · Scale
title: Many agents, one discipline
sub: More agents, more repositories, more tools. Today the discipline has to be generated, portable, and cheap enough to run on every one of them.
---

[TOC]

## L11 · The rates seam {#l11}

**Goal.** Tally's exchange-rate call behind an interface, with a stub that needs no network, a real backend with a timeout, and the choice made by configuration. This is the decision from your Day 1 ADR, now in code.

1. Re-read your ADR. If the code you're about to write disagrees with it, change one of them on purpose, not by accident.
2. Plan it with `/plan` (a one-story plan is fine), approve it, and `/implement` it. The plan should end up with:
    - `RatesProvider`, a `Protocol` with `rate(currency: str) -> Decimal`;
    - `StubRates`: fixed rates from config, no I/O, the default;
    - `HttpRates`: `urllib` with an explicit timeout, the base URL from config, a clear error when the service is down or slow;
    - `RatesKind` (`stub`, `http`), a frozen `RatesConfig`, and `rates_from_config(cfg)` that fails loudly on an unknown kind;
    - `convert(amount, currency, provider)` taking the provider as a parameter.
3. Tests: `HttpRates` is tested with `urlopen` mocked where `rates` imports it (`tally.rates.urllib.request.urlopen`), including a timeout. Nothing in `tests/unit` touches the network. Time the suite: anything over a second is doing real I/O.
4. The CLI builds the provider once, from configuration, and passes it in.

<div class="write">Where does the timeout live, and what does the user see when it fires?</div>

<div class="cue done" markdown>
The gate is green with the network unplugged (try it: turn Wi-Fi off and run it); the URL isn't a module constant; an unknown kind raises.
</div>

**Other tools.** Write rules once and render each tool's format, instead of keeping four copies in step by hand. With what you've built, a script that writes `.cursor/rules/python.mdc` (frontmatter `globs`) and `.github/instructions/python.instructions.md` (frontmatter `applyTo`) from `.claude/rules/python.md` is about twenty lines. Try it if you finish early.

## L12 · Survive compaction {#l12}

**Goal.** A long session that compacts still knows which plan, which story and which commit it's on.

1. Write `.claude/hooks/compact_anchor.py`: find the newest plan in `docs/local/plans/` under `$CLAUDE_PROJECT_DIR` and print everything above its first `## ` heading. SessionStart output is added to the agent's context.
2. Wire it in `.claude/settings.json` under `SessionStart` with `"matcher": "compact|resume"`.
3. Test it with a temporary plans folder: it picks the newest plan and stops at the first second-level heading.
4. Add a `model:` line to each of your skills' frontmatter, by role: planning and review on your strongest model, mechanical work on a fast one, and implementation on the same model as planning. Why the same?
5. Mid-task, run `/compact`, then ask Claude which plan, story and commit it's on.

<div class="write">What did it remember after compaction? What did it forget?</div>

## M12 · One checkout per story (demo, follow along) {#m12}

Run these in your own repository while the demo runs on screen:

```sh
git worktree add ../tally-settle -b feat/settle-demo
ls ../tally-settle/docs/local          # the plan is missing: it's gitignored
```

git copies tracked files only. Make your own list of what Tally keeps outside git (the plan, `.venv`, any `.env`), then carry what a session needs:

```sh
mkdir -p ../tally-settle/docs && cp -R docs/local ../tally-settle/docs/
(cd ../tally-settle && uv sync -q)
```

[Worktrunk](https://worktrunk.dev) automates this (`wt step copy-ignored`) and removes a worktree's branch only once it is merged. When you're done: copy the plan back if it changed, then `git worktree remove ../tally-settle`.

<div class="write">What does my own project keep outside git that a new checkout would need?</div>

## L13 · Three lanes, one epic {#l13}

**Goal.** The three multi-currency stories built in parallel, one agent each, merged in a stated order.

In threes. Each person takes one lane, with your Day 1 stories:

| Lane | Story | Files it should own |
|---|---|---|
| A | convert amounts through the rates seam when an expense is added | `rates.py`, `cli.py` (the `add` command), their tests |
| B | export the ledger as CSV for finance | a new `export.py`, its test, `cli.py` (a new `export` command) |
| C | warn when someone's share passes their budget | a new `budget.py`, its test, `cli.py` (the `balances` output) |

1. Agree the merge order before anyone starts, and how you'll handle `cli.py`, which all three lanes touch. (Is that a gap you scored on Day 1?) And lane B's date column: what did the product owner say?
2. Each lane: a worktree (`git worktree add ../tally-<lane> -b feat/<lane>`), the plan copied in, a `claude` session there, then `/plan`, approval, `/implement`, `/verify`.
3. Keep a shared status table on the whiteboard: lane, story, status, gate SHA.
4. Merge in order. After each merge, the next lane rebases and runs its gate once.
5. Remove the worktrees.

<div class="write">What collided that we thought was disjoint? What did a lane need that git didn't carry?</div>

<div class="cue done" markdown>
`main` has all three stories, each verified with a gate SHA, and the gate is green after the last merge.
</div>

## L14 · Capstone: your own repository {#l14}

**Goal.** Leave with the start of this discipline in a repository you actually work in.

1. **Measure.** What does your agent load on every turn today? Count the characters of every always-loaded file.
2. **Write.** A `CLAUDE.md` (or `AGENTS.md`, or your tool's equivalent) under 60 lines, and one path-scoped rule for the language you write most.
3. **Enforce.** One guard, with a test that it asks and a test that it stays quiet.
4. **Gate.** One command that runs every check, reports every failure in one run, and is saved to a log.
5. **Pick one.** The check your team skips most often under a deadline (from Day 1's flip chart): make it a hook or a gate.

<div class="write">Always-loaded before: ______ characters. After: ______. The skipped check, and what now enforces it:</div>

## Monday morning

- Measure your always-loaded context, and cut it.
- Turn your most-skipped check into a gate that runs once.
- Put one dangerous command behind a guard that asks.
- Write the next decision down before the agent writes the code.

## Course check {#check}

1. What is a seam, and when should an internal collaborator *not* get one?
2. Why does the stub backend come first and act as the default?
3. Where do timeouts and retries go, and where must they not go?
4. Why keep one chain on one model, even if a cheaper model could do the implementation?
5. What does compaction lose, and how does the anchor hook restore it?
6. Why does a new git worktree arrive without the plan?
7. What makes two stories safe to run as parallel lanes?
8. Why merge lanes in a stated order and run the gate after each merge?
9. A rule told the agent to "end with one concrete next action". What did it cost, and what replaced it?
10. Grice's maxim of quantity has two halves. Which half was most of this course about?
