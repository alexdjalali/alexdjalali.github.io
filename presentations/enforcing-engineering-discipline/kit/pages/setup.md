kicker: Before Day 1 · Participants
title: Setup: about twenty minutes, the week before
sub: Do this at your desk, not on the morning of Day 1. Every lab runs in one small repository on your own laptop.
---

## What you need

| Tool | Why | Check it with |
|---|---|---|
| Claude Code, signed in | the agent we configure all three days | `claude --version` |
| uv | runs Tally's Python, tests, linter and type checker | `uv --version` |
| git | worktrees on Day 3, commits throughout | `git --version` |
| make | runs Tally's checks | `make --version` |
| Python 3.12 or newer | uv can install it for you | `uv python find 3.12` |

Claude Code needs a Claude subscription or an Anthropic Console account; your company may provide one. Install it with the command for your system from [the Claude Code overview](https://code.claude.com/docs/en/overview):

```sh
curl -fsSL https://claude.ai/install.sh | bash        # macOS, Linux, WSL
```

Install uv from [its documentation](https://docs.astral.sh/uv/). On Windows, use WSL for the whole course: the labs use `make` and POSIX shell commands.

## Get the lab repository

Download [tally-lab.zip](downloads/tally-lab.zip), unzip it somewhere you keep code, and turn it into a repository of its own:

```sh
cd tally-lab
git init -q && git add -A && git commit -qm "chore: Tally as handed out"
uv sync
uv run tally balances      # prints nothing: the ledger is empty
make gate                  # fails: that is on purpose
claude                     # Claude Code opens in the repository; type /exit to leave
```

If `make gate` fails on formatting, you're set up correctly. Tally has gaps planted in it for the labs. Please don't fix them before the course; you'll want to find them with an agent watching.

## Bring one of your own repositories

The Day 3 capstone runs on a repository from your own work. Pick one you're allowed to open with an AI assistant, that has at least a test command, and that you know well enough to say what its checks should be. If none qualifies, Tally works as a stand-in.
