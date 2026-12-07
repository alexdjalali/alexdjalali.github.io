#!/usr/bin/env python3
"""PreToolUse guard for Bash: ask before a command that loses work or skips checks.

It never refuses. A refusal teaches the agent to find another spelling of the same
command; an "ask" puts the decision, with the reason, in front of the person.
"""

from __future__ import annotations

import json
import shlex
import sys

NO_VERIFY = "--no-verify"
MIN_ABBREV = len("--no-v")
"""git accepts any unambiguous prefix of a flag: ``--no-veri`` means ``--no-verify``."""


def _words(command: str) -> list[list[str]]:
    """Split a shell command into its simple commands, the way the shell would."""
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|")
    lexer.whitespace_split = True
    parts: list[list[str]] = [[]]
    try:
        for tok in lexer:
            if tok and set(tok) <= set(";&|"):
                parts.append([])
            else:
                parts[-1].append(tok)
    except ValueError:  # unbalanced quotes: judge the raw words instead
        return [command.split()]
    return [p for p in parts if p]


def _skips_hooks(words: list[str]) -> bool:
    """True when git is told to skip its hooks."""
    for w in words:
        if len(w) >= MIN_ABBREV and NO_VERIFY.startswith(w):
            return True
        if w.startswith("core.hooksPath") or w == "LEFTHOOK=0":
            return True
    return False


def reason(command: str) -> str | None:
    """Return why ``command`` needs the user's approval, or None if it is fine."""
    for words in _words(command):
        if "git" in words:
            sub = words[words.index("git") + 1 :]
            if _skips_hooks(words):
                return "skips the git hooks, which are the quality gates"
            if sub[:1] == ["push"] and (
                "--force" in sub or "-f" in sub or any(s.startswith("+") for s in sub)
            ):
                return "force-pushes, which can overwrite other people's commits"
            if sub[:2] == ["reset", "--hard"] or sub[:2] == ["checkout", "--"]:
                return "discards uncommitted work"
        if words[0] == "rm" and any(f.startswith("-") and "r" in f for f in words[1:]):
            targets = [w for w in words[1:] if not w.startswith("-")]
            if any(t in {"/", "~", "$HOME", "*", "."} for t in targets):
                return "recursively deletes a root, home or whole directory"
    return None


def main() -> int:
    """Read the payload on stdin; print an ask decision if the command needs one."""
    payload = json.load(sys.stdin)
    why = reason(payload.get("tool_input", {}).get("command", ""))
    if why:
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "ask",
                        "permissionDecisionReason": f"guard_bash: this command {why}",
                    }
                }
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
