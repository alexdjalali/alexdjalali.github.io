"""Slide content for the three decks.

Each slide is ``(type, title, items, note)``. Types:

- ``title``    the deck's cover; items are meta lines.
- ``agenda``   the day's schedule, drawn from ``course.py``; items unused.
- ``section``  a module divider; items are meta lines (first is the module code).
- ``content``  bullets.
- ``columns``  each ``"Head: body"`` item is a column.
- ``stat``     items[0] is a big figure, items[1] its caption.
- ``quote``    items[0] the quotation, items[1] its source.
- ``code``     items are lines of a code block; a first item ``lang:x`` labels it.
- ``flow``     items are steps drawn left to right as boxes with arrows.
- ``lab``      a lab: items are steps; a note starting "<n> min" sets its chip.
- ``demo``     a live demo: items are what to show.

Every number on a slide is quoted from "Anatomy, Revisited" (December 5, 2026), its
February predecessor as that post reports it, or the original talk.
"""

from __future__ import annotations

Slide = tuple[str, str, list[str], str]

DAY1: list[Slide] = [
    (
        "title",
        "Enforcing Engineering Discipline with AI",
        ["Day 1 · Decide", "The lifecycle, written down", "AJ Djalali"],
        "On screen as people arrive. Tally zip on the projector's desktop.",
    ),
    (
        "agenda",
        "Today",
        [],
        "Most of the day is keyboard time. Five labs, all in one repository.",
    ),
    (
        "content",
        "Before we start",
        [
            "Breaks at 10:30 and 2:45; lunch at 12:15",
            "Laptop: Claude Code signed in, uv, git, make, Python 3.12+",
            "The lab repository: tally-lab.zip, unzipped and opened in a terminal",
            "A parking lot for questions that would derail us",
        ],
        "Check the setup slide works for everyone before M1; it saves the 10:00 lab.",
    ),
    (
        "lab",
        "Who's here?",
        [
            "What is the last thing an AI assistant did in your codebase that you had to undo?",
            "Which check does your team skip when a deadline is close?",
        ],
        "5 min. Write answers on the flip chart. We come back to the second at 4:15 on Day 2.",
    ),
    ("section", "The lifecycle hasn't changed", ["Opening"], ""),
    (
        "flow",
        "The lifecycle you already believe in",
        ["Architecture", "Design", "Plan", "Implement", "Test", "Verify", "Ship"],
        "Common ground first. Nobody here needs convincing that this is the right process. "
        "The problem was always following it every time, under pressure, at speed.",
    ),
    (
        "columns",
        "The risk is skipping, not bad syntax",
        [
            "Skipped: Build me an app, ship it. Architecture decided by the model, design "
            "skipped, tests later, review is 'it works'. Tech debt at machine speed.",
            "Enforced: Architecture and design are human decisions, the plan gets approved, "
            "the agent implements test-first, and the gates are non-negotiable. Leverage at "
            "machine speed.",
        ],
        "AI syntax is fine. The danger is that it makes every phase trivially easy to skip.",
    ),
    (
        "quote",
        "The thesis",
        [
            "AI doesn't replace the engineering lifecycle. It enforces it.",
            "From the talk this course grew out of",
        ],
        "You already know what good looks like. The problem was consistency, never knowledge.",
    ),
    (
        "columns",
        "AI amplifies what's already there",
        [
            "Good discipline + AI: Clear standards are followed every time. Tests catch the "
            "approximations. Decisions are traceable.",
            "Bad discipline + AI: Inconsistency at scale. Plausible bugs ship. Nobody can say "
            "why anything is the way it is.",
        ],
        "",
    ),
    (
        "content",
        "What these three days are",
        [
            "One small repository, Tally, carried from decision to merged lanes",
            "Claude Code as the tool; every idea carries to Cursor, Copilot and Codex",
            "Day 1 Decide · Day 2 Build & Ship · Day 3 Scale",
            "You leave with a reference configuration and the start of your own",
        ],
        "Not a prompting course. We barely write prompts; we write the system the prompts run inside.",
    ),
    (
        "content",
        "A system that has been used, and repaired",
        [
            "February: 17 slash commands, 7 templates, 3 model tiers",
            "Nine months and 106 commits later, most changes were about cost",
            "A rule isn't a one-time purchase: it is paid every time it fires",
            "This course teaches the system as it stands in December 2026",
        ],
        "87 commits in the dotfiles era plus 19 in its own repository. The source is my post "
        "'Anatomy, Revisited'; the numbers in this course come from its git history.",
    ),
    (
        "code",
        "Setup check",
        [
            "lang:sh",
            "cd tally-lab",
            "uv sync",
            "uv run tally balances        # empty ledger, no output",
            "make gate                    # red, on purpose",
            "claude                       # Claude Code opens in the repo",
        ],
        "The red gate is planted. Don't fix anything yet; Day 2 is for that.",
    ),
    (
        "content",
        "Meet Tally",
        [
            "Split shared expenses: money → ledger → store → cli, plus rates (HTTP)",
            "About 150 lines, Python, stdlib only at runtime",
            "Gaps are planted. Find them, write them down, leave them for now",
            "Two product requests wait in docs/requests/",
        ],
        "Ask them to read the README. One line in it describes a command that doesn't exist.",
    ),
    ("section", "Anatomy of an agent system", ["M1"], ""),
    (
        "columns",
        "Five parts, five loading rules",
        [
            "CLAUDE.md: Project instructions. Loaded on every turn.",
            "Rules: .claude/rules/*.md. Loaded only for the paths they name.",
            "Skills: .claude/skills/<name>/SKILL.md. Loaded when invoked.",
            "Hooks: Scripts the harness runs on events. Always run; never forget.",
            "Subagents: A fresh context. For review and heavy reading.",
        ],
        "The loading rule is the most important property of each. It sets the cost.",
    ),
    (
        "code",
        "The pipeline",
        [
            "lang:text",
            "/frame → /adr → /design-doc → /rfp → /spec → /github",
            "                                     ├─ spec-plan       (approval: the only gate)",
            "                                     ├─ spec-implement  (one commit per story)",
            "                                     └─ spec-verify     (one review, one gate)",
        ],
        "The shape survived nine months. What changed was how often each piece runs.",
    ),
    (
        "columns",
        "Should versus must",
        [
            "Instructions and skills: The model usually follows them. Good for judgment, "
            "style and procedure.",
            "Hooks: Code the harness runs every time. Good for anything that must hold: "
            "formatting, dangerous commands, suppressions.",
        ],
        "If a violation would be expensive, it belongs in a hook. If it needs judgment, a rule.",
    ),
    (
        "content",
        "What goes in the always-loaded file",
        [
            "What the project is, its layout and which way imports go",
            "The lifecycle: which skill for which kind of work",
            "The checks and when each runs",
            "How to work: finish the block, ask one question at a time, git writes only when asked",
            "Not: style guides, tutorials, motivational prose",
        ],
        "Everything in this file is read on every turn whether the turn needs it or not.",
    ),
    (
        "lab",
        "L1 · Write the always-loaded file",
        [
            "Ask Claude to read Tally and draft a CLAUDE.md; don't accept the first draft",
            "Cut it to under 60 lines: layout, lifecycle, checks, working rules",
            "Add one line about the stale README you found",
            "Measure it: wc -c CLAUDE.md",
            "Compare with reference/CLAUDE.md only when you're done",
        ],
        "30 min. Workbook L1. Walk the room; the common failure is a 200-line file of advice.",
    ),
    ("section", "Context is the budget", ["M2"], ""),
    (
        "stat",
        "The instruction cap",
        [
            "150,000",
            "characters: the per-session cap on always-loaded instruction files, discovered "
            "when a large project CLAUDE.md on top of global rules went over it",
        ],
        "My commit message recorded the discovery with admirable restraint.",
    ),
    (
        "content",
        "Cutting in waves",
        [
            "Sept 23: two rules lose a third each by stating policy once",
            "Sept 24: always-loaded rules 62.6k → 42.3k characters",
            "Sept 25: always-loaded context 44 KB → 16 KB",
            "Oct 3: the browser rule 8.2 KB → 3.5 KB, its reference moved to a template",
        ],
        "Mostly by moving material that only some sessions need to where only they load it.",
    ),
    (
        "content",
        "Load a rule where it's needed, and nowhere else",
        [
            "Path-scoped rule: loads when a matching file is in play",
            "Skill body: loads when the skill runs",
            "Template: loads when a skill reads it",
            "Each is cheaper than a CLAUDE.md line by the number of turns it was irrelevant",
        ],
        "",
    ),
    (
        "content",
        "Always-loaded text rots",
        [
            'A rule named a tool that, in the commit\'s words, "never existed"',
            "Another said hooks blocked WebFetch; none did",
            "Read on every turn, checked against reality never",
            "Shorter files get read, and checked, more often",
        ],
        "",
    ),
    (
        "code",
        "A path-scoped rule",
        [
            "lang:markdown",
            "---",
            "paths:",
            '  - "src/**/*.py"',
            "---",
            "",
            "## Python in Tally",
            "",
            "- Money is Decimal, never float. Shares must add up to the total.",
            "- An external call sits behind a Protocol, chosen by config, with a timeout.",
        ],
        "Cursor: .cursor/rules/*.mdc with globs. Copilot: .github/instructions/*.instructions.md "
        "with applyTo. Same idea, different frontmatter.",
    ),
    (
        "lab",
        "L2 · Scope the rules",
        [
            "Move Python standards out of CLAUDE.md into .claude/rules/python.md",
            "Move test standards into .claude/rules/testing.md, scoped to tests/",
            "Measure CLAUDE.md again; record before and after",
            "Open a session, edit a test, and ask Claude which rules it has loaded",
        ],
        "25 min. Workbook L2.",
    ),
    ("section", "Decisions before code", ["M3"], ""),
    (
        "content",
        "The agent explores; you decide",
        [
            "AI reads the code, drafts the options and argues each one",
            "You choose, and own the choice",
            "The ADR records why, for the next person and the next session",
            "Structural change or a new dependency: ADR first",
        ],
        "Separation of judgment from execution. The agent is very good at the second.",
    ),
    (
        "flow",
        "Adopt before build",
        [
            "Standard library",
            "A dependency you have",
            "Your shared library",
            "A well-regarded tool",
            "A managed service",
            "Write it",
        ],
        "Judge each on evidence checked today: a release in the last 12 months, a compatible "
        "license, real adopters, no open critical advisory. GitHub stars prove nothing.",
    ),
    (
        "content",
        "It paid off: worktrees",
        [
            "Problem: a fresh worktree lacked the gitignored plan it was meant to implement",
            "Adopt-before-build found Worktrunk (MIT or Apache-2.0, actively released)",
            "It copies gitignored files in, and removes a branch only once it's merged",
            "No bespoke script to maintain; we'll use the idea on Day 3",
        ],
        "",
    ),
    (
        "lab",
        "L3 · An ADR for the rates client",
        [
            "Read src/tally/rates.py and docs/requests/multi-currency.md",
            "Run /adr, or write docs/adr/0001-*.md from the template yourself",
            "At least two options, one of them the standard library",
            "For any third-party option: last release, license, adopters, advisories, checked today",
            "Leave Decision for a person; the agent recommends",
        ],
        "30 min. Workbook L3. Good ADRs notice the missing timeout without being told.",
    ),
    ("section", "Stories an agent can finish", ["M4"], ""),
    (
        "content",
        "Why not story points",
        [
            "Points estimate typing; agents made typing cheap",
            "What stays expensive is decisions, novelty, and what breaks",
            "So score what's expensive, and print what the score means next to the number",
        ],
        "A run class in words tells a reader more than a total out of fifteen.",
    ),
    (
        "columns",
        "Five axes, 1 to 3 each",
        [
            "Decisions: How many choices does a person have to make?",
            "Novelty: Has this codebase done something like it before?",
            "Operational surface: Does it touch config, deploys, data, permissions?",
            "Blast radius: What breaks if it's wrong?",
            "Context cost: How much must be read to do it well?",
        ],
        "",
    ),
    (
        "content",
        "Gaps and unknowns end somewhere",
        [
            "Each names a specific file, system or decision",
            "Each ends in a question for a person, a task, or checked: <evidence>",
            "A generic worry doesn't count",
            "Tally example: finance wants a date column; Expense has no date",
        ],
        "That last one is planted. If a group finds it, make a fuss of them.",
    ),
    (
        "content",
        "A story an agent can finish",
        [
            "One commit",
            "Testable on its own, with observable acceptance criteria",
            "Owns its files (this matters on Day 3, when stories run in parallel)",
            "Small enough that the plan fits on a screen",
        ],
        "",
    ),
    (
        "lab",
        "L4 · Stories and scores",
        [
            "Decompose docs/requests/settle-up.md into stories",
            "Decompose docs/requests/multi-currency.md into stories",
            "Score each on the five axes, with a reason per score",
            "List gaps and unknowns; each ends in a question, a task or evidence",
            "For multi-currency: which files does each story own?",
        ],
        "65 min. Workbook L4. Groups of two. Ten-minute share-out at 2:35.",
    ),
    ("section", "The plan and its one gate", ["M5"], ""),
    (
        "content",
        "The plan is the contract",
        [
            "Read the docs, then the code",
            "Gaps and unknowns, asked one at a time",
            "Stories, each with tasks: failing test, code, docs",
            "Written to docs/local/plans/ (gitignored: working notes, not a deliverable)",
        ],
        "",
    ),
    (
        "content",
        "Approval is the only gate",
        [
            "No code until a person approves the plan",
            "After approval, the agent finishes: no check-ins between stories",
            "It stops only for a decision that's yours, a destructive step, or a blocker",
            "A gate that fires on every step is a gate nobody reads",
        ],
        "65 of my 1,608 prompts were some version of 'keep going'. We return to that on Day 3.",
    ),
    (
        "code",
        "A skill is a markdown file",
        [
            "lang:markdown",
            "---",
            "name: plan",
            "description: Plan a feature or behavior change before any code. Use when",
            "  asked to build, add or change behavior.",
            "---",
            "",
            "1. Read CLAUDE.md, README.md, docs/adr/, then the modules involved.",
            "2. Write Gaps & Unknowns; ask the questions one at a time.",
            "3. Split into scored stories, one commit each; tasks test-first.",
            "4. Write docs/local/plans/<slug>.md. Show it and stop.",
        ],
        "The description is what decides whether the skill fires. Write it for the router.",
    ),
    (
        "lab",
        "L5 · Write /plan, then use it",
        [
            "Create .claude/skills/plan/SKILL.md",
            "Run /plan on docs/requests/settle-up.md",
            "Answer its questions; push back on anything it decided for you",
            "Approve the plan, or send it back with one specific change",
            "Keep the plan file: it is tomorrow's input",
        ],
        "55 min. Workbook L5.",
    ),
    (
        "content",
        "Day 1 check",
        [
            "Ten questions in the workbook, five minutes, then we go through them",
            "Artifacts: CLAUDE.md, two rules, an ADR, scored stories, an approved plan",
            "Tomorrow at 10:45, /implement runs the plan you approved today",
        ],
        "Collect the parking lot. Anything unanswered opens Day 2.",
    ),
]

DAY2: list[Slide] = [
    (
        "title",
        "Enforcing Engineering Discipline with AI",
        ["Day 2 · Build & Ship", "Checks that run once", "AJ Djalali"],
        "",
    ),
    (
        "agenda",
        "Today",
        [],
        "Yesterday was decisions. Today the agent writes code, and every "
        "check we add has to earn its running cost.",
    ),
    (
        "quote",
        "Plausible is not correct",
        [
            "AI-generated code is a statistical approximation of what you asked for. "
            "Tests are encoded invariants: they don't approximate, they assert.",
            "From the talk",
        ],
        "",
    ),
    ("section", "TDD with an agent", ["M6"], ""),
    (
        "flow",
        "Red, green, refactor",
        [
            "Failing test",
            "Verify it fails for the right reason",
            "Least code",
            "Verify green",
            "Refactor",
        ],
        "Verify red matters most with an agent: a test that passes immediately tests nothing.",
    ),
    (
        "content",
        "The bug-fix exception",
        [
            "Reproduce, find the root cause, fix it",
            "Then write the test that fails because the bug existed",
            "Prove it: undo the fix (the test fails), redo it (the test passes)",
            "A test that passes with the fix reverted is pinning nothing",
        ],
        "The order moves; the test is still mandatory.",
    ),
    (
        "columns",
        "The test-double policy",
        [
            "Unit: The code under test, real. Mock only the external boundary (HTTP, "
            "clock, file system, database) where it's imported.",
            "Integration: The code and the real dependency in a throwaway container. "
            "No mocks, no in-memory lookalikes.",
        ],
        "Tally's test_rates.py breaks this policy. It hits the network. That's why the gate "
        "fails when the Wi-Fi does.",
    ),
    (
        "lab",
        "L6 · Fix the lost cent",
        [
            "uv run tally add ana 100 ana ben cal, then balances: where did the cent go?",
            "Write a /fix skill (or use reference/'s after a first attempt)",
            "Run it: root cause in one sentence, smallest fix, then the test",
            "Revert proof: undo the fix by editing, test fails; redo, test passes",
            "Same treatment for the type: ignore in store.py: what is it hiding?",
        ],
        "50 min. Workbook L6.",
    ),
    (
        "lab",
        "L7 · Build settle-up",
        [
            "Create /implement: per task, failing test, least code, refactor",
            "Run it on yesterday's approved plan",
            "One commit per story, after make fast passes",
            "Docs in the same commit: the README already promises settle",
            "Don't interrupt it between stories; note where you wanted to",
        ],
        "60 min. Workbook L7. The README line they found yesterday becomes true today.",
    ),
    ("section", "Run it once", ["M7"], ""),
    (
        "content",
        "The hook that manufactured busywork",
        [
            "Every edit: format the file, then lint the whole package (90 s timeout)",
            "Half-written code is always lint-dirty",
            "Import added on line 3 for line 40: flagged unused, deleted, put back",
            "Now the edit hook formats, warns about a stray print, and stops",
        ],
        "On the face of it, catch the violation on the edit that made it. Upon closer "
        "investigation, a disaster any human programmer could have predicted.",
    ),
    (
        "code",
        "The cadence",
        [
            "lang:text",
            "Check                                     When it runs",
            "Format                                    every edit",
            "Unit tests                                the TDD loop, per task",
            "Lint, type check, integration tests       once per story, before its commit",
            "E2E, browser, live execution              once, after the last commit",
            "Full suite                                once, in the full gate",
        ],
        "Integration tests were the worst offenders: Postgres in a container on every cycle.",
    ),
    (
        "content",
        "Capture once, read many",
        [
            "Habit: just test | tail, see '3 failed', rerun the suite to see which three",
            "Rule: run it once, save the full output and the exit status, read the log",
            'make gate > gate.log 2>&1; echo "exit $?" >> gate.log',
            "Never rerun a check on unchanged code to see more of its output",
        ],
        "I learned the exit-status half the hard way: zsh has pipestatus, lowercase, not "
        "PIPESTATUS, and my gate's exit code came back blank.",
    ),
    (
        "content",
        "Never fail fast",
        [
            "CI watched with --fail-fast and three repair rounds",
            "Three independent failures: each hidden one costs a push-and-wait",
            "The cap ran out before the last failure was even visible",
            "Independent checks: a; b; c, not a && b && c. One run reports everything",
        ],
        "Fail-fast suits a human who wants to start fixing. It's wrong when the thing you "
        "minimize is rounds.",
    ),
    (
        "content",
        "Never run it twice",
        [
            "A costly step records the SHA it passed on",
            "Later steps reuse it unless something changed underneath",
            "One review over the whole chain; the full gate once, last",
            "Hooks were 40 to 70 ms each; the time was in the skills",
        ],
        "I timed the hooks first because my instinct said they were the problem. They weren't.",
    ),
    (
        "lab",
        "L8 · One gate, every failure",
        [
            "Run make gate and save the log. How many failures does it show?",
            "Rewrite the gate so independent checks don't stop each other",
            "Add make fast: lint, types, tests, for each story's commit",
            "Write a PostToolUse hook that formats an edited .py file and nothing else",
            "Run the new gate once. How many failures now?",
        ],
        "45 min. Workbook L8. The old gate showed one failure; the new one shows all of them.",
    ),
    ("section", "Guards that ask", ["M8"], ""),
    (
        "content",
        "Three acts",
        [
            "A guard parses commands the way the shell does: force-push, rm -rf ~, --no-verify",
            "git accepts --no-veri for --no-verify; the guard has to as well",
            "A guard that blocked big reads 'never ran': wired wrong for a week, unnoticed",
            "Every guard now asks instead of refusing",
        ],
        "A guard that doesn't fire looks exactly like a guard with nothing to catch.",
    ),
    (
        "columns",
        "Deny versus ask",
        [
            "Deny: The agent finds another spelling of the same command. You've trained "
            "the behavior you didn't want.",
            "Ask: The decision and the reason go to a person. Their approval is the override.",
        ],
        "And two good optimizations can collide: a token-saving hook rewrote commands before "
        "the guards ran, and hid the real command from them.",
    ),
    (
        "code",
        "An ask decision",
        [
            "lang:json",
            '{"hookSpecificOutput": {',
            '  "hookEventName": "PreToolUse",',
            '  "permissionDecision": "ask",',
            '  "permissionDecisionReason": "guard_bash: this command force-pushes"',
            "}}",
        ],
        "Printed on stdout, exit 0. The reason appears in the permission prompt.",
    ),
    (
        "lab",
        "L9 · Two guards, tested both ways",
        [
            "guard_bash: ask on force-push, --no-verify (and prefixes), reset --hard, rm -rf ~",
            "guard_suppressions: ask when an edit adds # noqa or type: ignore",
            "Tests: each asks when it should and stays quiet when it shouldn't",
            "One end-to-end test: JSON in on stdin, decision out on stdout",
            "Wire both in .claude/settings.json and try to trip them",
        ],
        "30 min. Workbook L9.",
    ),
    ("section", "Review once, docs first, ship", ["M9"], ""),
    (
        "stat",
        "The review loop",
        [
            "18",
            "commits in a row with the message 'fix(claude): address review findings'",
        ],
        "An agent reviewing an agent's repairs will always find something. That's what it was "
        "asked to do. Nothing told it when to stop.",
    ),
    (
        "content",
        "The rule that ended the loop",
        [
            "Review the whole chain once, at the end",
            "Fix every finding, all tiers, in one commit",
            "Check the fixes against the findings; never review them again",
            "I didn't reason my way to it. I read my own log",
        ],
        "",
    ),
    (
        "content",
        "The day I deleted the docs",
        [
            "A bloat study: the excess came from my own rules",
            "Cut doc comments and test docs in the morning",
            "Reverted it the same afternoon: agents work from the docs",
            "Now: docs first; a code commit with no doc change says Docs-Impact: none (why)",
        ],
        "Hand-maintained code is a cost. Explanations of it are an asset. I had to delete them "
        "to find out which was which.",
    ),
    (
        "flow",
        "Traceability",
        ["Decision", "Epic", "Story", "Plan", "Commit", "PR"],
        "Six months later, the archaeology is trivial.",
    ),
    (
        "lab",
        "L10 · Review and verify settle-up",
        [
            "Write /review: tiers must_fix, should_fix, suggestion; 'no findings' is allowed",
            "Write /verify: criteria cited, one review, a real run, the gate once",
            "Run /verify on your settle-up commits",
            "Fixes in one commit; don't re-review",
            "Record the SHA the gate passed on in the plan",
        ],
        "55 min. Workbook L10.",
    ),
    (
        "content",
        "Day 2 check",
        [
            "Ten questions, five minutes",
            "Artifact: the settle-up branch: commits, plan with SHAs, green gate log",
            "Back to yesterday's flip chart: which skipped check is now a hook or a gate?",
        ],
        "",
    ),
]

DAY3: list[Slide] = [
    (
        "title",
        "Enforcing Engineering Discipline with AI",
        ["Day 3 · Scale", "Many agents, one discipline", "AJ Djalali"],
        "",
    ),
    (
        "agenda",
        "Today",
        [],
        "Scale means more agents, more repos and more tools. The discipline "
        "has to be generated, portable, and cheap to run.",
    ),
    ("section", "Generate, don't hand-write", ["M10"], ""),
    (
        "content",
        "The rules are generated now",
        [
            "A small generator renders every rule and skill from a typed source",
            "Frontmatter as YAML, bodies as templates, validated against JSON Schemas",
            "A check mode fails the build when a generated file drifts from its source",
            "Migration: 17 of 17 rules came out identical apart from the generated marker",
        ],
        "October 30. A hook also asks before an agent edits a generated file.",
    ),
    (
        "content",
        "What generation bought",
        [
            "Cursor, Kilocode and Codex mirrors of the same rules, for free",
            "Structured data rendered three ways: prose, a hook table, a tool config",
            "Trigger evals: 34 of 36 for generated skills, 33 for hand-written",
            "No worse, and now testable",
        ],
        "A one-query improvement isn't something I'd put on a slide. (I realize the irony.)",
    ),
    (
        "columns",
        "Same idea, other tools",
        [
            "Claude Code: CLAUDE.md, .claude/rules/*.md with paths, skills, hooks",
            "Cursor: .cursor/rules/*.mdc with globs and alwaysApply",
            "GitHub Copilot: .github/copilot-instructions.md; .github/instructions/"
            "*.instructions.md with applyTo; AGENTS.md",
            "Codex: AGENTS.md",
        ],
        "Write the source once and render each format; don't keep four copies in step by hand.",
    ),
    (
        "content",
        "Seams are declared shapes too",
        [
            "An external boundary gets an interface (a Protocol in Python)",
            "Backends: a stub (the default, zero I/O) and the real one",
            "A Kind and a frozen Config choose the backend; a factory builds it",
            "Timeouts and retries wrap it as decorators, never inside the backend",
        ],
        "One implementation of an internal collaborator stays concrete. Seams are for "
        "boundaries and for things with two real backends.",
    ),
    (
        "lab",
        "L11 · The rates seam",
        [
            "RatesProvider Protocol; StubRates (fixed rates); HttpRates (urllib, explicit timeout)",
            "RatesKind + RatesConfig + rates_from_config, failing loudly on an unknown kind",
            "Unit tests mock urlopen where rates imports it; none touch the network",
            "The URL comes from config, not a module constant",
            "Your ADR from Day 1 says which option; does the code match it?",
        ],
        "60 min. Workbook L11.",
    ),
    ("section", "Models by role, and compaction", ["M11"], ""),
    (
        "code",
        "Models are declared once, by role",
        [
            "lang:yaml",
            "review:     {model: claude-fable-5-1, effort: xhigh}",
            "plan:       {model: opus, effort: xhigh}",
            "diagnose:   {model: opus, effort: high}",
            "execute:    {model: opus, effort: high}",
            "mechanical: {model: sonnet, effort: low}",
        ],
        "Every skill names a role; the role picks the model and the effort.",
    ),
    (
        "content",
        "One chain, one model",
        [
            "February: plan on Opus, implement on Sonnet",
            "November: implementation moved onto the planning model",
            "A chain that hops models rebuilds its context on each hop",
            "Effort lasts for the rest of the turn: every phase pins its own",
        ],
        "Counting context as the budget, the cheaper model turned out not to be the cheaper choice.",
    ),
    (
        "stat",
        "Room after compaction",
        [
            "~17K",
            "tokens of room: ~150K reloaded after each compaction, in a window that compacted "
            "at ~167K, so it re-compacted every minute or two",
        ],
        "200K, then 500K, then 200K, then 400K. I had built a machine that spent its life "
        "summarizing itself.",
    ),
    (
        "content",
        "The anchor",
        [
            "Compaction summarizes the conversation; summaries forget specifics",
            "A SessionStart hook on compact re-injects the plan's header",
            "Which plan, which story, which commit, what's next",
            "Survived every change to the window size",
        ],
        "",
    ),
    (
        "lab",
        "L12 · Survive compaction",
        [
            "Write compact_anchor.py: print the newest plan's header",
            "Wire it to SessionStart with matcher compact|resume",
            "Test it with a temporary plans folder",
            "Run /compact mid-task and ask Claude where it is",
        ],
        "25 min. Workbook L12.",
    ),
    ("section", "One checkout per story", ["M12"], ""),
    (
        "content",
        "The worktree that couldn't find its own plan",
        [
            "Plans live in a gitignored folder on purpose",
            "git worktree add checks out tracked files only",
            "So the new session arrived without the plan, .env, the venv or the index",
            "And merged worktrees piled up, some still holding a dev server's port",
        ],
        "In 'One Checkout Per Story' I told readers to list what their project keeps outside "
        "git. I hadn't done it for my own.",
    ),
    (
        "demo",
        "Worktrees, carried and cleaned up",
        [
            "git worktree add ../tally-settle -b feat/settle: what's missing?",
            "Copy the gitignored files in (Worktrunk: wt step copy-ignored)",
            "Run the session there; merge; remove the worktree and its branch",
            "Copy the plan back before removing it: it's the live one",
        ],
        "That last step was a gap I introduced myself; an audit caught it an hour later.",
    ),
    ("section", "Lanes", ["M13"], ""),
    (
        "content",
        "Stories in parallel",
        [
            "Split an epic's open stories into lanes that share no files",
            "One approval for all the plans",
            "Each lane: its own worktree, its own session",
            "One status table across all of them; merge in a stated order",
        ],
        "Honest status: /lanes is the newest and least tested part of my system. It hasn't "
        "run a real epic end to end. You're about to run it on a small one.",
    ),
    (
        "lab",
        "L13 · Three lanes, one epic",
        [
            "Your Day 1 multi-currency stories: confirm each owns its files",
            "One worktree and one Claude session per lane",
            "Each lane: plan approved, implement, verify, gate once",
            "Merge in order; resolve anything that wasn't as disjoint as you thought",
            "What did the lanes need that git didn't carry?",
        ],
        "75 min. Workbook L13. Groups of three, one lane each.",
    ),
    ("section", "Keep going", ["M14"], ""),
    (
        "stat",
        "Keep going",
        [
            "65",
            "of 1,608 prompts were some version of 'keep going': one in twenty-five",
        ],
        "Caused by a rule I wrote myself: end with one concrete next action. It sounds courteous.",
    ),
    (
        "content",
        "Attention is a cost too",
        [
            "Once asked for a piece of work, finish it in the same turn",
            "Stop for a decision that's yours, a destructive step, or a blocker",
            "Questions one at a time; the next waits for the answer",
            "Picking an option in the question prompt counts as typing it",
        ],
        "",
    ),
    (
        "quote",
        "Grice, again",
        [
            "Make your contribution as informative as is required, and no more informative than is required.",
            "The maxim of quantity",
        ],
        "February was the first half: enough constraint. Everything since was the second: a "
        "rule on a turn that doesn't need it, a lint run on unfinished code, a review of a "
        "review. The cost falls on whoever has to listen.",
    ),
    (
        "lab",
        "L14 · Capstone: your own repository",
        [
            "Measure: what is always loaded today, and how big?",
            "Write: a CLAUDE.md under 60 lines and one path-scoped rule",
            "Enforce: one guard, tested both ways",
            "Gate: one command that reports every failure, saved to a log",
            "Pick the one check your team skips and make it a hook or a gate",
        ],
        "55 min. Workbook L14. Three volunteers show theirs at 4:10.",
    ),
    (
        "content",
        "Monday morning",
        [
            "Measure your always-loaded context and cut it",
            "Turn your most-skipped check into a gate that runs once",
            "Put one dangerous command behind a guard that asks",
            "Write the next decision down before the agent writes the code",
        ],
        "",
    ),
    (
        "quote",
        "The lifecycle hasn't changed",
        [
            "AI just makes it enforceable.",
            "Course check in the workbook · materials stay online",
        ],
        "",
    ),
]

DECKS: dict[int, list[Slide]] = {1: DAY1, 2: DAY2, 3: DAY3}
