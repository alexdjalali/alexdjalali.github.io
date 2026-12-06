---
title: "Anatomy, Revisited"
date: 2026-12-05T12:00:00-05:00
draft: false
description: "A hundred-odd commits after I took my Claude Code skills apart in public, the lesson of nine months is that every rule has a running cost, and that most of my optimizing has been the slow work of making each check run once, in the right place, with all of its output."
images:
  - "images/og/anatomy-revisited.png"
tags: ["ai", "software-engineering", "developer-tools", "claude", "process"]
sides: ["business"]
keywords: ["claude code", "ai skills", "agent workflow", "context window", "code generation", "git worktree", "worktrunk", "quality gates", "ai-assisted development"]
series: ["AI-Assisted Engineering"]
---

There is a stretch of my git history, across October 30 and 31, that consists of eighteen commits in a row with exactly the same message: `fix(claude): address review findings`. I scrolled past it twice before it registered as funny. Each one is a review of the previous fix, which produced findings, which got fixed, which got reviewed, which produced findings. An agent reviewing an agent's repairs of an agent's code will always find *something* (that is what it was asked to do), and nothing in my rules at the time told it when to stop. Four days later a rule arrived that says the fixes for a review land in one commit, checked against the findings, and are never reviewed again. I would love to claim I reasoned my way to that rule from first principles. In point of fact I read my own log.

In February I wrote [Anatomy of an AI Engineering System](/posts/anatomy-of-an-ai-engineering-system/), which took my skills apart in public: seventeen slash commands, seven templates and three model tiers, each skill short and single-purpose, chained into a lifecycle from decision to shipped code. I still believe its central argument, which is that most of the power of an agent system lies in the constraints you place on it. What I didn't understand in February is that a constraint is not a one-time purchase. It has a running cost, paid every time it fires, in tokens, in minutes, in context window and in my patience, and the agent will pay that cost on my behalf without ever once complaining about it. Nearly everything I've changed since then is some version of that discovery.

The changes are all in git. Between February 15 and November 11 the configuration lived in my dotfiles, where 87 commits touched it; on November 11 it moved into a repository of its own, which has had 19 more, the last five of them today. The monthly counts tell their own story (9 in February, 1 in April, 11 in July, 14 in September, 32 in October), which is to say that I spent the spring using the system and the autumn paying down what using it had taught me. What follows is that autumn, grouped by theme rather than by date, with the commit messages quoted where my past self said it better than I would now.

## Then and now

A quick inventory first, since systems grow in direct contradiction of whatever their authors wrote about them in February.

The skill count went up before it came down. By late September the seventeen commands had become twenty-five skills, and a single commit on September 25 cut them to fourteen and from 1,026 lines to 580. The bugfix phases of `/spec` merged into the feature phases, `/patterns` and the repository audit merged into `/audit`, `/investigate` merged into `/fix`, `/arch` became `/design-doc`, and five skills I wasn't using (`demo`, `program-status`, `roadmap`, `vault` and, after some soul-searching, `tdd`) were retired outright. Since then the count has crept back up to eighteen, as I added `/inspect`, `/scaffold`, `/frame` and, today, `/lanes`. The February post's beloved `/preflight` is gone too. My commit from September 24 puts it flatly: "There is no global /preflight skill." Skills now run the quality gates defined once in `CLAUDE.md`, which defer to the project's own gate when it has one.

The pipeline itself kept its shape, give or take a front door:

```
/frame → /adr → /design-doc → /rfp → /spec → /github
                                       ├─ spec-plan       (approval: the only gate)
                                       ├─ spec-implement  (in its own worktree, one commit per story)
                                       └─ spec-verify     (one review, one live run, one full gate)
```

The biggest structural difference is invisible in that diagram, which is that none of those skills is hand-written any more. More on that below.

## Context is the budget

The first thing I learned, and the thing I'd tell anyone starting out, is that the always-loaded instructions are the most expensive text in the system. Every rule in `CLAUDE.md` and in an unscoped rules file is read on every turn of every session, whether the session needs it or not, and in September I found out that Claude Code caps those files at 150,000 characters per session (my commit message records the discovery with admirable restraint). A large project `CLAUDE.md` on top of my global rules had pushed one session over.

So I started cutting, and the cuts came in waves. On September 23 two rules lost about a third of their length each (17.0k to 10.0k characters, and 10.3k to 7.8k) by "stating repeated policy once and cutting motivational prose." On September 24 the always-loaded rules as a whole went from 62.6k characters to 42.3k, mostly by moving material that only some sessions need into places that only those sessions load: browser verification into a rule scoped to frontend files, debugging depth into the `/fix` skill, the Linear diagramming guide into a template. On September 25 the always-loaded context went from 44 KB to 16 KB. On October 3 the browser rule, which loads on every TypeScript, JavaScript and CSS file, went from 8.2 KB to 3.5 KB by moving its tool reference into a template the rule points at.

The principle, once I saw it, was obvious: a rule should load where it's needed, and nowhere else. Path-scoped rules, skill bodies (which load only when the skill runs) and templates (which load only when a skill reads them) are all cheaper than a line in `CLAUDE.md`, by a factor equal to the number of turns on which that line was irrelevant. The audits of September also turned up claims that had simply rotted, which is the other cost of always-loaded text: a rule mentioned a `codegraph_context` tool that, in the words of the commit, "never existed," and another said hooks blocked WebFetch when none did. Text that is read on every turn but never checked against reality is a peculiar kind of liability.

The compaction window has had a more embarrassing career. Auto-compaction is what Claude Code does when a conversation fills the context window: it summarizes the history and carries on. On September 25 I set `autoCompactWindow` to 200,000 tokens, because the 1M-window models otherwise compacted at roughly 967K, and added a `compact-anchor` hook that re-injects the active plan's header, commit SHAs and next task after every compaction, so the agent doesn't forget where it was. That part has held up well. The number has not. On October 30 it went up to 500K; on November 8, in a commit titled "cut context and cache cost," it came back down to 200K; on November 23 it went up to 400K, and the commit explains why with a precision I can only admire in retrospect: "every compaction reloads ~150K of tools, instructions and restored files, and the 200K window compacts at ~167K, leaving ~17K of room, so it re-compacted every minute or two." I had built a machine that spent its life summarizing itself. (There is a Borges story in there somewhere, about a map that compacts to the size of the territory and then has to be compacted again.)

## Never run it twice

If context is the budget, repetition is the leak, and this is the theme that has occupied the most commits.

The first big step was on September 25, in the same commit that slimmed the skills. It introduced the rule that a costly step never runs again on unchanged input: the full gate, the review, the plan review and live execution each record the commit SHA they passed on, and later steps reuse the result unless something changed underneath. The same commit made `/spec` commit once per story, review all of the chain's commits once at the end, and run the full gate once, last. In February, `spec-verify` launched two review agents and `/preflight` ran before every commit; now one review pass covers the whole chain. The review-fix rule I opened with, from November 4, closed the remaining loop.

Today's five commits pushed the same idea down to the level of individual tool runs, and they came out of me finally asking why the system felt slow. The proximate complaint was lint. I had a hook that ran after every edit the agent made: format the file, then run the project's linter on it. For a Go file that meant `golangci-lint run` on the whole package, with a 90-second timeout, and whenever the linter found something the hook handed the finding straight back to the model. On the face of it this is good engineering. Catch the violation on the edit that made it! Upon closer investigation it's a disaster, for a reason any human programmer could have told me. Half-written code is always lint-dirty. You add an import on line 3 that you're about to use on line 40, the linter (which can't read your mind) flags it as unused, the agent obligingly stops to "fix" it by deleting it, and two edits later it puts it back. I was paying for a package-wide lint run on every edit in order to manufacture busywork.

The hook now formats the file, which takes milliseconds, and warns about a stray `print()` or `console.log`, and that's all. The general version of the fix is a cadence table in my testing rules, which really is tabular, so it stays a table:

| Check | When it runs |
|---|---|
| Format | every edit |
| Unit tests | the TDD loop, per task |
| Lint, type check, affected integration tests | once per block of work, before each story's commit |
| E2E, browser, live execution | once, after the last commit |
| Full suite | once, in the full gate |

Integration tests were the worst offenders. They're the ones that start containers (my July 28 rules insist, correctly I think, that an integration test runs against the real dependency in a throwaway testcontainers container and never against an in-memory lookalike), and my old rules said "run the affected tests" without saying which tier. A task that touched a repository started Postgres on every red-green cycle.

The second leak was subtler. I noticed the agent running the same suite twice in a row, and the reason was a habit so ordinary I'd never noticed it in myself: run `just test | tail`, see "3 failed", then run the whole suite again to find out *which* three. My favorite illustration came from the very session in which I fixed it. I ran the gate as `just test | grep …; echo "test exit: ${PIPESTATUS[0]}"`, and the exit code came back blank, because my shell is zsh and zsh doesn't have `PIPESTATUS` (it has `pipestatus`, lowercase, which is the sort of thing that makes one wonder about the people who design shells). The rule I wrote afterwards is boring and correct: run a check once, save its full output and exit status to a log, and read the log as often as you like.

The third was failing fast. My `/github` skill watched CI with `gh pr checks --watch --fail-fast` and allowed three repair rounds. On a PR with three independent failures, each hidden failure costs a whole push-and-wait cycle, and the cap runs out before the last one is even visible. Fail-fast suits a human who wants to start fixing immediately; it's a poor strategy when the thing being minimized is the number of rounds. Independent checks now never short-circuit each other (`just test; just lint`, with a semicolon), so one run reports everything there is to fix. My own repository proved the point while I was verifying the change, when `just lint` failed on its first step and the next four linters never ran. That failure turned out to be a real bug, of which more in a moment.

Before cutting anything else I timed the hooks, because my instinct said a dozen shell scripts firing on every tool call must be where the time went. They weren't. Each took between 40 and 70 milliseconds, and about 40 of that was my timing harness. The expensive parts were all in the skills: a loop that polled for a review agent's output instead of waiting for the notification the harness already sends, an audit that "persisted" its findings by re-running every scanner, a verification phase that proved its revert-test only after the expensive review, so that a rewritten test arrived unreviewed. None of these was dramatic on its own. All of them were the kind of thing that only shows up when you ask of each step, "does this need to run again, and does it need to run here?"

## The rules are generated now

On October 30 I stopped writing the configuration by hand. A small Go program, `claude-gen`, renders every rule and skill from a typed source: frontmatter as YAML (each skill names a role, and the role decides its model and effort), bodies as templates, all of it validated against JSON Schemas before anything is written. Its `--check` mode reports generated files that differ from their source, and the lint step runs it, so a hand edit to a generated file fails the build. (A hook also asks before the agent edits one.) The migration was careful to the point of tedium: 17 of 17 rules came out identical to the hand-written ones apart from the generated marker.

The payoff has been larger than I expected. The Cursor, Kilocode and Codex mirrors of the same rules now come for free, where before I kept them in step by hand and, inevitably, didn't. Rules can carry structured data (the review skill's list of lenses, the table of guarded shell commands, the TDD exceptions), and one source renders it into prose for the agent, into a table for a hook, and into a configuration file for a separate TDD tool. And the skills got trigger evals, which ask a model whether each of six queries ought to invoke a given skill: the generated skills scored 34 of 36 against 33 for the hand-written baseline. A one-query improvement is not something I'd put on a slide, but I'll take "no worse, and now testable."

This is also where the eighteen review commits come from. Building a generator with an agent, and reviewing every step with another agent, produced a review loop with no exit condition. The generator was worth it. The loop was a lesson.

## The day I deleted the docs

My favorite pair of commits in the whole history sits on November 5, a few hours apart.

The first, "build the code-bloat study into the rules and skills," came out of measuring three repositories built mostly by agents under my rules. I was looking for dead or duplicated code. What I found instead was that the excess came from my own rules: test doc-comment blocks averaging about 9.5 lines per test, a comment block on every symbol, interfaces with a single implementation, developer CLIs that wrapped stock tools, and products built before the shared library they should have been built on. So the commit cut doc comments down to one or two lines on exported symbols, collapsed the "Why this test is important / What it tests" blocks, and added a "code budget" to the plans.

The second commit, the same day, reads: "Reverses the comment and test-doc cuts from b2202da." I had remembered, a few hours too late, who reads those comments. Agents work from the documentation. A doc comment that a human skims past is, for the next agent session, most of what it knows about the function. The commit made documentation the system's first priority, exempted docs from the code budget, and added a guard that asks before a commit that changes code but updates no documentation, unless the message declares `Docs-Impact: none` with a reason. The rest of the bloat study survived (the one-implementation interfaces, the wrapper CLIs, the rule that the shared library comes first), and I think that's the right outcome. Hand-maintained code is a cost. Explanations of it are an asset. I just had to delete them to find out which was which.

That documentation guard is also where today's lint failure came from. `shellcheck` 0.12 flagged a line in it:

```bash
grep -Ev '^(\+\+\+|---) ' <<<"$diff" | grep -Eq "$comment_re"
```

The warning (SC2337) says that under `pipefail` the exit status of `grep -q` in a pipe is subject to a race, and the mechanism is a lovely one. `grep -q` exits the instant it finds a match, which is the whole point of `-q`. If the upstream `grep` still has output to write, it writes into a pipe nobody is reading, gets killed by `SIGPIPE`, and `pipefail` reports the pipeline as failed. So the guard concluded "no doc comment changed" in exactly the case where one had, provided it changed near the top of a large enough diff. A check that fails because it succeeded too quickly has a certain Heisenbergian charm (though I concede the analogy flatters the bug). A test that edits a comment above 64 KiB of code failed three runs out of three against the old line; reading through process substitution instead of a pipe fixed it, three out of three. I wasn't looking for the bug. I was trying to make lint run less often, and a newer shellcheck, pulled in by an unrelated Homebrew upgrade, saw what the old one didn't. Optimization work turns up correctness work more often than you'd expect, mostly because it makes you actually look at things.

## Guards that ask

The February post never mentioned hooks. The system now has fifteen hook scripts, and the history of how they behave is a small comedy in three acts.

In the first act, on September 24, an inline regex that blocked dangerous shell commands gave way to a proper guard that parses commands "the way the shell does," and blocks force-pushes of main, recursive deletion of home or root, and git commands that discard work. Over the October review marathon it learned to catch, among other things, abbreviated long flags (git accepts `--no-veri` for `--no-verify`, which I find both impressive and alarming) and attempts to bypass hooks by overriding `core.hooksPath`.

In the second act, on November 4, I added a guard that blocked whole-file reads of large files, to save context. On November 11 I removed it, and the commit message admits that it "never ran." It had been wired up wrong for a week and nobody, least of all me, had noticed, because a guard that doesn't fire looks exactly like a guard with nothing to catch.

In the third act, also on November 11, every guard stopped refusing outright and started asking instead (that one got an ADR). A guard that denies leaves the agent to find another spelling of the same command, which is precisely the behavior you don't want to train. A guard that asks puts the decision in front of me, with the reason, in the permission prompt, and my approval is the override. The same commit removed a token-saving hook that rewrote shell commands, because it ran *before* the guards and hid the real command from them, which is the kind of interaction between two well-meant optimizations that no amount of thinking about either one alone would have caught. New guards arrived for secrets files and for instruction-like text in web results, and a log-only observer now records every tool call to an audit trail without ever blocking one.

## Models

The model tiers have changed more than any other part of the February design, and they're now declared once, by role, in a file every skill points into:

```yaml
review: {model: claude-fable-5-1, effort: xhigh}
plan: {model: opus, effort: xhigh}
diagnose: {model: opus, effort: high}
execute: {model: opus, effort: high}
mechanical: {model: sonnet, effort: low}
```

In February, planning ran on Opus and implementation on Sonnet. In September review moved to Fable, and implementation moved to a different Opus from planning. On November 8 implementation moved onto the same Opus as planning, and the commit gives the reason: "so /spec stays on one model." A chain that hops between models pays to rebuild its context on each hop, and once I was counting context as the budget, the cheaper model turned out not to be the cheaper choice. Sonnet keeps the genuinely mechanical work. The other lesson here was small and maddening: a skill's effort setting lasts for the rest of the turn, so a chained phase that didn't pin its own effort quietly inherited the previous phase's. Every phase pins it now.

## Ideas that came in from outside

Not every change was about cost. A handful came from things I wrote or read, and they've earned their place. On November 4, a week after writing [Six Months of Enterprise Development with AI](/posts/six-months-of-enterprise-development-with-ai/) and [Rethinking Agile in the Age of AI](/posts/rethinking-agile-in-the-age-of-ai/), I replaced story points with a five-axis score (decisions, novelty, operational surface, blast radius and context cost), because the expensive part of agent work is the decisions, not the typing; I've since learned to print what the score *means* next to the number, since a run class in words tells a reader more than a total out of fifteen. On November 9 every planning document gained a section of gaps and unknowns, in which each item has to end in a question, a task, or the evidence that it was checked. And on November 10 the rules gained "adopt before build": before writing anything that isn't specific to the product, look at the standard library, then the dependencies already in the repository, then the shared library, then a well-regarded third-party tool, then a managed service, and judge each candidate on evidence checked at the time (a release in the last year, a compatible license, real adopters, no open critical advisory) and never on GitHub stars.

That last rule paid off today, which brings me to worktrees.

## The worktree that couldn't find its own plan

In [One Checkout Per Story](/posts/one-checkout-per-story/) I argued for giving each agent its own git worktree, and ended by saying that the real job is "to make an honest list of what *your* project keeps outside of git." I can now report that I hadn't made that list for my own system, and it bit me in a way that is almost funny. The `/spec` chain writes its plan to a gitignored folder on purpose (plans are working notes, and they don't belong in pull requests), and `git worktree add` checks out tracked files only. So a session in a fresh worktree arrived without the very plan it was meant to implement, and without `.env`, `node_modules`, the virtualenv or the code index. My prompt history has the complaint in my own words: "the worktree sessions is always having a hard time getting what it needs from the main repo." (Typos preserved for authenticity.) Nothing cleaned up after a merge, either, so merged worktrees piled up, each one a full checkout plus dependencies plus, often enough, a dev server still holding a port.

Adopt before build sent me looking, and I found [Worktrunk](https://worktrunk.dev), a worktree manager built for exactly this (MIT or Apache-2.0, actively released). Its `wt step copy-ignored` copies every gitignored file into a new worktree with copy-on-write clones where the filesystem supports them (my first trial reported "Copied 2 files · 14 B (reflinked, no extra disk)", which is a very small number to be pleased about), and its `wt remove` deletes a branch only when it's integrated into the default branch, detecting squash merges by tree and patch-id, which matters because I squash everything. Every `/spec` run now gets a worktree on plan approval, with the copy running as a blocking hook so the plan is there before the agent is, and merging removes it, stops whatever is still running inside it, and sweeps any other merged worktrees on the way out. I introduced a gap of my own the same afternoon (once the session moves into the worktree, its copy of the plan is the live one, and removing the worktree deleted the only up-to-date record of the work), which an ergonomics audit caught an hour later. The plan is now copied back before the worktree goes.

## Keep going

The last of today's changes is the one I find most instructive, because the cost it removed was paid in my attention rather than in tokens. I went through my Claude Code history and counted. Of 1,608 prompts, 65 are some variant of "keep going", "continue" or "ok keep going", and one, typed in what I can only describe as a moment of clarity, reads "stop checking in or asking permission". That is about one prompt in twenty-five spent telling an agent to do what it had already been asked to do.

The cause was a rule I had written myself: "End with one concrete next action when anything is left open." It sounds courteous. In practice, whenever a piece of work had more than one step, the agent did a step, reported, and politely proposed the next one, and I typed "keep going". The rule now says that once I've asked for a piece of work, the agent finishes it in the same turn, stopping only for a decision that is genuinely mine, a step that is destructive or visible to other people, or a blocker it can't resolve. Two related irritations went with it. Questions used to arrive as long numbered lists in prose, so I'd answer the second and forget the fourth; they now come through Claude Code's question prompt one at a time, each waiting for the answer to the last (which often makes the next one unnecessary). And somewhere since February I had locked `/spec` down so that a skill could recommend it but never start it, which meant retyping every command the agent had just offered me. Picking the option in the question prompt now counts as typing it. (The router still never starts a chain on its own initiative, which was the point of the lock.)

Sixteen of those prompts mention lanes or parallel work, something the system had no answer for: running several agents side by side and keeping track of them. ("You said lane C stopped working. This is a problem" is a memorable one.) The new `/lanes` skill splits an epic's open stories into lanes that share no files, plans them under a single approval, gives each a worktree and the command to start its session, and prints one status table across all of them. It's the newest and least tested part of the system: it has trigger evals, but neither it nor the worktree chain has run a real epic end to end yet.

## How I know I didn't break it

I changed a lot of procedure in one day, so the skills that have behavior evals got run against them. These evals are paid (each is a real Claude session working a fixture repository, graded by three judge votes), which is precisely why they sit outside the everyday test suite. `/fix` scored 1.00 at a cost of $0.23, and `/review-diff` scored 1.00 at $0.73. The repository's own gate, 107 shell tests plus the lint and drift checks, passed once on the final tree before anything was pushed. That's evidence for the skills that have evals, and it says nothing about the ones that don't, which I'd rather say than imply otherwise.

## Grice, again

If there's a through-line to nine months of commits, I think it's one a linguist would recognize. Grice's maxim of quantity asks a speaker to make a contribution as informative as required, and no more informative than required. My February post was about the first half of that maxim: the agent needs enough constraint to write code that looks like mine. Almost everything since has been about the second half. A rule loaded on a turn that doesn't need it, a lint run on code that isn't finished, a test suite re-run to read output that was already printed, a review of a review of a fix, a status report where the work should have been: each is a contribution that says more than the moment requires, and the cost of saying it falls on whoever has to listen. For most of this year, that was me.

The next test is whether `/lanes` survives contact with a real epic. I'll report back, and if it doesn't, expect a post called "Anatomy, Re-Revisited", for which I apologize in advance.

## About the data

Commit counts, dates, sizes and quotations come from the git history of my agent configuration: my dotfiles repository from February 15 to November 11, 2026, and its own repository from November 11 to December 5. The code-bloat study measured repositories that include client work, and I report only its aggregate findings. The prompt counts come from my local Claude Code history, which also mixes in client work, so again only aggregates appear here, and nothing names a client, product or repository beyond my own configuration. The hook timings, eval scores and costs, and test counts were measured in a single session on December 5, 2026. The worktree flow and `/lanes` are shipped in the configuration but haven't yet been used on a real project.
