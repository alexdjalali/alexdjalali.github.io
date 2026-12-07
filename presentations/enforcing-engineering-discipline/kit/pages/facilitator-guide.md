kicker: Facilitator guide · All three days
title: Teaching Enforcing Engineering Discipline with AI
sub: Timings, what to say, what to do, what to watch for, and the answer key for every planted gap in Tally. Read it once end to end before Day 1, then use the day sections in the room.
---

[TOC]

## How the course works

Three days, one phase of the lifecycle each, all in one repository. The talks are short (15 to 30 minutes) and the labs are long; roughly two thirds of each day is keyboard time. Participants work in pairs on Days 1 and 2, one keyboard, swapping at each lab, and in threes for the Day 3 lanes.

Two habits carry the course, and you have to model them. The first is that the agent works from what's written down, so when it does something wrong the question is "what should the instructions have said?", not "what should you have typed?". The second is that every check has a running cost: when a participant adds a rule or a hook, ask when it fires and what it costs on the turns that don't need it.

The `reference/` folder in Tally is the answer to most labs. Participants open it after a lab, never before. If a pair is stuck for more than ten minutes, let them read the one file they need from it and move on.

## Before the course

**Two weeks out.** Send participants the [setup page](setup.html). Ask each for one repository they're allowed to use with an AI assistant for the Day 3 capstone. Confirm with the client who provides Claude Code accounts.

**One week out.** Ask for a screenshot of `make gate` failing on formatting from each participant; that proves Claude Code, uv, make and the zip all work. Chase the ones who don't send it.

**The day before.** Unzip a fresh `tally-lab.zip` and run the whole course yourself at speed: apply the answer-key patch (from the course author) to a copy and run `make gate` there (it should pass, 27 tests), then run `/plan` on settle-up from the reference configuration so you've seen this week's model's behavior. Check the room: projector at 16:9, a whiteboard for the Day 3 lane table, a flip chart for Day 1's "who's here", power for every seat, and Wi-Fi that reaches Anthropic's API and PyPI.

**Materials.** Decks run from the browser (arrow keys, `N` for notes, `F` for full screen) and also print from the PDF downloads. Print one workbook per participant per day, one agenda per table, and the assessment kits for yourself.

## The planted gaps

Tally is handed out with these gaps. Participants find them; the labs close them. Don't fix any of them in the zip.

| Gap | Where | Found | Closed |
|---|---|---|---|
| The README documents `tally settle`, which doesn't exist | `README.md` | Day 1, reading; L1 | L7 |
| Splitting $100 three ways gives 33.33 × 3: a cent is lost | `money.split` | L4 or earlier | L6 |
| `# type: ignore` hides participants loaded as a list, not a tuple | `store.py` | L6 | L6 |
| `cli.py` isn't formatted, and a line is too long | `cli.py` | L8 | L8 |
| The gate uses `&&`: it stops at formatting and hides the failing test | `Makefile` | L8 | L8 |
| The rates test calls the network and fails offline | `tests/unit/test_rates.py` | L3 | L11 |
| No timeout, a hard-coded URL, no seam | `rates.py` | L3 | L11 |
| The CSV request wants a date; `Expense` has none | `docs/requests/multi-currency.md` | L4 | L13, by asking |
| "Fewer payments is better" is ambiguous: minimal is NP-hard | `docs/requests/settle-up.md` | L5 | L5, by asking |

## Day 1 · Decide

### 9:00 Opening (30 min)

<div class="cue say" markdown>
Everyone here already believes in the lifecycle. Nobody needs a slide to be convinced that you should decide before you build and test before you ship. The question is whether we follow it every time, at speed, under pressure. AI made it trivially easy not to. It can also make it hard not to, and that's what the next three days are about.
</div>

<div class="cue do" markdown>
"Who's here?" on the flip chart: write the skipped checks in one column. Keep the sheet; you return to it at the end of Day 2 and in the Day 3 capstone. Then run the setup check slide with everyone, and don't start M1 until every laptop shows a red `make gate`.
</div>

### 9:30 M1 Anatomy (30 min) and 10:00 L1 (30 min)

Teach the five parts by their loading rule, because the loading rule sets the cost. The "should versus must" slide is the one people remember: judgment goes in instructions, anything that must hold goes in a hook.

<div class="cue watch" markdown>
The 200-line CLAUDE.md. The agent's first draft is always too long and full of advice ("write clean, maintainable code"). Ask the pair: which of these lines would change what the agent does? Cut the rest. Also watch for pairs who don't notice the README's `settle` line; prompt them to run the README's own commands.
</div>

<div class="cue key" markdown>
`reference/CLAUDE.md` is 36 lines. A good L1 answer names `make gate`, says imports go downward (money → ledger → store → cli), and says a doc that disagrees with the code is a bug to report.
</div>

### 10:45 M2 Context is the budget (20 min) and L2 (25 min)

<div class="cue say" markdown>
In September I found out that Claude Code caps always-loaded instruction files at 150,000 characters per session, because one of my sessions went over it. Over the next two weeks I cut the always-loaded context from 44 KB to 16 KB, mostly by moving material to where only the sessions that need it would load it. The principle is boring and correct: a rule should load where it's needed and nowhere else.
</div>

<div class="cue watch" markdown>
Rules without the `paths:` frontmatter, which then load always. And pairs who copy standards into the rule but leave them in CLAUDE.md too: the measurement in step 3 catches it.
</div>

### 11:30 M3 Decisions (15 min) and L3 ADR (30 min)

The worked example (worktrees and Worktrunk) is also the Day 3 setup, so plant it lightly. Adopt-before-build's evidence list is the content; make the room say it back.

<div class="cue key" markdown>
The strong answer is the standard library (`urllib.request`) with an explicit timeout, because Tally has no runtime dependencies and one GET doesn't justify adding one. `httpx` is a defensible alternative if the ADR records its evidence. Either way the ADR must state a timeout and what the user sees when it fires. Penalize an ADR whose Decision section the agent wrote.
</div>

### 1:15 M4 Stories (25 min) and L4 (65 min)

<div class="cue say" markdown>
Story points estimate typing, and agents made typing cheap. What stays expensive is decisions, novelty, and what breaks when it's wrong. So we score those, and we print what the score means next to the number, because "decisions 3: the product owner has to define fewest" tells a reader more than "11 of 15".
</div>

<div class="cue key" markdown>
Settle-up is one or two stories (the algorithm; the command and README). Multi-currency is three: conversion through the rates seam, CSV export, budget warnings. The gaps a good pair finds: the CSV date column (there's no date stored); what "fewest payments" means (minimum is NP-hard; greedy matching gives at most n − 1 and is what the answer key uses); which day's rate; where budgets are stored; and that all three multi-currency stories touch `cli.py`.
</div>

Run a ten-minute share-out at 2:35. Put the best gap list on the projector.

### 3:00 M5 The plan (20 min) and L5 (55 min)

<div class="cue say" markdown>
After approval, the agent finishes. I counted: 65 of my 1,608 prompts were some version of "keep going", one in twenty-five, because I'd written a rule that told the agent to end with a next step. A gate that fires on every step is a gate nobody reads. So there's one, and it's here, at the plan.
</div>

<div class="cue watch" markdown>
Skill descriptions that say what the skill is but not when to use it; the skill then doesn't fire. And plans approved in under a minute: ask the pair to read one task aloud and say what test it starts with.
</div>

### 4:15 Check and close (15 min)

Five minutes on the check, ten going through it ([Day 1 kit](assessment-kit-day1.html)). Remind everyone to commit; tomorrow starts from this repository.

## Day 2 · Build & Ship

### 9:00 Recap (15 min) and 9:15 M6 TDD (25 min)

<div class="cue say" markdown>
AI-generated code is a statistical approximation of what you asked for. A test is an encoded invariant. It doesn't approximate; it asserts. Which is why the red run matters as much as the green one: an agent will happily write a test that passes before the code exists, and that test asserts nothing.
</div>

### 9:40 L6 Fix the lost cent (50 min)

<div class="cue key" markdown>
Root cause: each share is rounded independently, so the shares don't sum to the total. Fix: work in cents and hand out the remainder one cent at a time.

```python
cents = int((total / CENT).to_integral_value())
base, extra = divmod(cents, ways)
return [(base + (1 if i < extra else 0)) * CENT for i in range(ways)]
```

The test asserts `split(Decimal("100.00"), 3) == [33.34, 33.33, 33.33]` and that the shares sum to the total. With the old code it fails (99.99).

The `type: ignore` in `store.py` hides `participants=r["participants"]`, a `list` where `Expense` declares a `tuple`. A loaded expense isn't equal to the one that was saved. Fix: `tuple(r["participants"])`.
</div>

<div class="cue watch" markdown>
The agent "fixing" it by rounding balances, or by adjusting the last share with a float. And a revert proof done with `git stash`: stop it and ask why that's dangerous (it can sweep up unrelated work, and it's exactly what tomorrow's guards ask about).
</div>

### 10:45 L7 Build settle-up (60 min)

<div class="cue key" markdown>
A greedy settlement: sort debtors and creditors by amount (largest first, then by name so the output is stable), match the largest debt to the largest credit, pay the smaller of the two, advance whichever reaches zero. At most n − 1 payments. Raise `ValueError` if the balances don't sum to zero, because that means a splitting bug upstream. The CLI prints `ben pays ana $38.33`, one line per payment, and the README line becomes true.
</div>

<div class="cue watch" markdown>
Participants interrupting between stories. Ask them to write the urge down; at the end, compare notes on how many interruptions were needed. Also: the agent forgetting the README, which the story's "docs" task should catch.
</div>

### 11:45 M7 Run it once (30 min)

This is the module people quote back. Tell the stories in order: the per-edit lint hook that deleted and re-added imports; the cadence table; capture once, read many (and `PIPESTATUS`, which zsh spells `pipestatus`); fail-fast CI with three repair rounds that ran out before the last failure showed; timing the hooks and finding the cost was in the skills.

### 1:15 L8 One gate (45 min)

<div class="cue key" markdown>
The old gate reports one problem (`cli.py` would be reformatted) and stops. The problems that exist: formatting in `cli.py`, one lint error (line too long in `cli.py`), and the failing network test. The reference `Makefile` runs each check with `|| status=1` and exits with the status, format first. If pairs did L6 and L7 first, the formatting and test failures may differ; that's fine.
</div>

### 2:00 M8 Guards (15 min) and L9 (30 min)

<div class="cue say" markdown>
A guard I added to save context blocked big reads. A week later I removed it, and the commit message admits it never ran. It had been wired wrong the whole time and nobody noticed, because a guard that doesn't fire looks exactly like a guard with nothing to catch. So we test guards both ways.
</div>

<div class="cue key" markdown>
`reference/.claude/hooks/guard_bash.py` splits commands with `shlex` (punctuation `;&|`), treats any prefix of `--no-verify` of six or more characters as a skip, and asks on force-push (including `+refspec`), `reset --hard`, `checkout --`, and `rm -r` of `/`, `~`, `$HOME`, `*` or `.`. `tests/hooks/test_reference_hooks.py` has 18 cases.
</div>

### 3:00 M9 Review once (20 min) and L10 (55 min)

Open with the eighteen identical commits. Then the docs story: cut in the morning, reverted the same afternoon, because agents work from the docs.

<div class="cue watch" markdown>
A review that invents findings to have something to say; the skill must allow "no findings". And a second review of the fix commit. Stop it, and ask what the exit condition would be.
</div>

### 4:15 Check and close

Go back to the flip chart from Day 1. For each skipped check, ask: is it a hook or a gate step now?

## Day 3 · Scale

### 9:00 M10 Generate (30 min) and L11 The rates seam (60 min)

<div class="cue key" markdown>
A test for `HttpRates` mocks `urlopen` where `rates` imports it:

```python
@patch("tally.rates.urllib.request.urlopen")
def test_http_rates(urlopen: MagicMock) -> None:
    body = json.dumps({"rates": {"USD": 1.085}}).encode()
    urlopen.return_value.__enter__.return_value = io.BytesIO(body)
    ...
```

Check that the timeout is passed to `urlopen(..., timeout=...)`, that a `TimeoutError` or `URLError` becomes a clear error message, and that the base URL comes from `RatesConfig`. `rates_from_config` with an unknown kind must raise.
</div>

### 10:45 M11 Models and compaction (20 min) and L12 (25 min)

<div class="cue say" markdown>
I set the compaction window to 200,000 tokens, then 500,000, then back to 200,000, then 400,000. The reason for the last change: every compaction reloads about 150,000 tokens of tools, instructions and restored files, and the 200,000 window compacts at about 167,000, which leaves about 17,000 of room. It re-compacted every minute or two. I had built a machine that spent its life summarizing itself.
</div>

### 11:30 M12 One checkout per story (45 min, demo)

Demo on the projector while participants follow along in the workbook: a plain `git worktree add`, show the missing plan, copy the gitignored files in, run a session, merge, remove. Show Worktrunk only if it's installed on your machine; the point is the list of what the project keeps outside git, not the tool.

### 1:15 M13 Lanes (15 min) and L13 (75 min)

<div class="cue say" markdown>
An honest status report first: the lanes workflow is the newest and least tested part of my own system. It's shipped, and it hasn't yet run a real epic end to end. You're about to run it on a small one, and I'd like to hear what breaks.
</div>

<div class="cue do" markdown>
Draw the status table on the whiteboard: lane, story, status, gate SHA. Play the product owner. When lane B asks about the date: "the date the expense happened, so you'll need to store it". That's a schema change, and the lane should come back to the group, because it touches lane A's `add` command too.
</div>

### 3:00 M14 Keep going (15 min) and L14 Capstone (55 min)

Close the talk on Grice. The first half of the maxim (enough constraint) was the February system; the second half (no more than required) was everything since. Then let the capstone run; walk the room with the [capstone rubric](assessment-kit-day3.html).

### 4:10 Show and tell, check, close (20 min)

Three volunteers put their capstone on the projector: before and after always-loaded size, their guard, their gate. Then the course check, then the Monday-morning slide.

## When you're behind

- **Day 1:** shorten L4 by giving each pair one request instead of two (settle-up for half the room, multi-currency for the rest) and share out both.
- **Day 2:** in L9, build only `guard_bash`, and hand out the reference `guard_suppressions.py` with its tests to read.
- **Day 3:** in L13, run two lanes instead of three (drop budget warnings), and shorten the capstone to measure, write and gate.

Never cut the revert proof in L6 or the one-run gate in L8. They're the two things people take home.

## Sources

The figures in the talks come from the git history of my own agent configuration and my Claude Code prompt history, as reported in [Anatomy, Revisited](/posts/anatomy-revisited/): commit counts and dates, file sizes, prompt counts, eval scores and hook timings. Quote them as that post does, including its limits: the worktree flow and lanes were shipped but hadn't been used on a real project when it was written.
