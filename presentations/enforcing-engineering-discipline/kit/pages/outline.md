kicker: Course outline
title: Enforcing Engineering Discipline with AI
sub: Three days, fourteen modules, fourteen labs, one repository. For working engineers and the leads who set their team's standards.
---

## Why this course

Every engineering team already knows the lifecycle: decide, design, plan, implement, test, verify, ship. The trouble was never knowing it. It was following it every time, under deadline pressure. AI coding agents make that worse and better at once. Worse, because an agent makes every phase trivially easy to skip ("build me an app" goes straight to code). Better, because an agent will follow written-down standards every time, without fatigue, and a hook or a gate will hold even when the agent doesn't.

This course teaches teams to write their discipline down in a form an agent works from, and to keep it cheap to run. The second half matters as much as the first: every rule, check and review has a running cost, paid every time it fires, and a system that ignores that spends its life re-running lint on half-written code and reviewing its own reviews. The material comes from nine months of running such a system on real work and the history of what had to change, written up in [Anatomy, Revisited](/posts/anatomy-revisited/).

## Who it's for

Working software engineers and tech leads who already use an AI coding assistant, or are about to, and want it to follow their team's process instead of improvising one. Examples are in Python; nothing in the course depends on Python, and the capstone runs on each participant's own repository in their own language.

**Prerequisites.** Comfortable at a terminal, with git and with one test framework. A laptop with Claude Code, uv, git and make ([setup](setup.html)). No prior experience configuring an agent.

## What participants leave able to do

1. Write a project's always-loaded instructions, and keep them small by scoping everything else to where it's needed.
2. Record decisions as ADRs, with an adopt-before-build search and evidence checked on the day.
3. Decompose a request into stories an agent can finish, scored on decisions, novelty, operational surface, blast radius and context cost, with gaps that end in a question.
4. Author skills that plan, implement test-first, fix bugs with revert-proven tests, review once and verify once.
5. Set the cadence of checks (format per edit, lint per story, the full gate once) and write a gate that reports every failure in one run.
6. Write hooks that ask a person before dangerous commands or suppressions, and test that they fire.
7. Put an external boundary behind a seam chosen by configuration, with a timeout.
8. Keep a long session on track through compaction, and run independent stories as parallel lanes in their own worktrees.

## Day 1 · Decide: the lifecycle, written down

{{SCHEDULE:1}}

## Day 2 · Build & Ship: checks that run once

{{SCHEDULE:2}}

## Day 3 · Scale: many agents, one discipline

{{SCHEDULE:3}}

## The lab repository

**Tally** is a small Python service for splitting shared expenses (money, ledger, store, command line, and an exchange-rate client), about 150 lines with no runtime dependencies. It comes with gaps planted for the labs to find: a documented command that doesn't exist, a rounding bug, a test that calls the network, a gate that stops at its first failure, a suppression hiding a type error, an external call with no timeout, and two product requests with a requirement the data model can't meet. Participants find each one with an agent in the loop and close it the disciplined way.

Tally ships with a `reference/` configuration showing where the course ends up: a project CLAUDE.md, two path-scoped rules, six skills, four tested hooks, a gate and the templates the skills fill in. Participants compare with it after each lab, never before.

## Formats

- **Onsite, three consecutive days**, 9:00 to 4:30, up to 16 participants per facilitator. Labs run in pairs on Days 1 and 2 and in threes for the Day 3 lanes.
- **Remote**, as six half-days: each course day splits at lunch. The labs are unchanged; pairs work in breakout rooms.
- **Day 1 alone** works as a standalone workshop for leads deciding how their team will adopt an agent.

## Materials

Slides with speaker notes, a workbook per day, an agenda per day, an assessment kit per day (a ten-question check and an artifact rubric), a facilitator guide with timings, cues and the answer key, and the Tally lab repository, all on this site.

## About the sources

Figures quoted in the course (sizes of instruction files, commit counts, prompt counts, eval scores) come from the git history and local history of my own agent configuration, reported in Anatomy, Revisited. Parts of that system are newer than others, and the course says so where it matters: the parallel-lanes workflow taught on Day 3 is shipped but had not yet run on a real project when the course was written.
