"""Tests for the reference hooks in ``reference/.claude/hooks``.

A guard that never fires looks exactly like a guard with nothing to catch, so every
guard here is tested both ways: it asks when it should, and stays quiet when it should.
"""

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

HOOKS = Path(__file__).resolve().parents[2] / "reference" / ".claude" / "hooks"


def _load(name: str) -> ModuleType:
    """Import a hook script by path (the hooks are scripts, not a package)."""
    spec = importlib.util.spec_from_file_location(name, HOOKS / f"{name}.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


guard_bash = _load("guard_bash")
guard_suppressions = _load("guard_suppressions")
compact_anchor = _load("compact_anchor")


@pytest.mark.parametrize(
    "command",
    [
        "git push --force origin main",
        "git push -f",
        "git push origin +main",
        "git commit -m wip --no-verify",
        "git commit --no-veri -m wip",
        "git -c core.hooksPath=/dev/null commit -m x",
        "git reset --hard HEAD~1",
        "git checkout -- src/tally/money.py",
        "rm -rf ~",
        "make fast; git push --force",
    ],
)
def test_guard_bash_asks(command: str) -> None:
    """Commands that lose work or skip the gates get a reason.

    Why this test is important: these are the commands the course says need a person.
    What it tests: ``reason`` is non-empty for each, including abbreviated flags and a
    dangerous command after a semicolon.
    """
    assert guard_bash.reason(command)


@pytest.mark.parametrize(
    "command",
    [
        "git push origin feat/settle",
        "git commit -m 'feat(ledger): settle up'",
        "rm -rf .pytest_cache",
        "make gate > /tmp/gate.log 2>&1",
        "echo 'git push --force is dangerous'",
    ],
)
def test_guard_bash_stays_quiet(command: str) -> None:
    """Ordinary commands pass without a prompt.

    Why this test is important: a guard that asks too often gets approved unread.
    What it tests: ``reason`` is None for everyday commands, including one that only
    mentions a dangerous command inside a quoted string.
    """
    assert guard_bash.reason(command) is None


def test_guard_bash_end_to_end_emits_ask() -> None:
    """Run as Claude Code runs it: JSON on stdin, an ask decision on stdout.

    Why this test is important: a hook wired or parsed wrong never fires, silently.
    What it tests: the script prints a PreToolUse ``ask`` decision with a reason.
    """
    payload = json.dumps({"tool_input": {"command": "git push --force"}})
    out = subprocess.run(
        [sys.executable, str(HOOKS / "guard_bash.py")],
        input=payload,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    decision = json.loads(out)["hookSpecificOutput"]
    assert decision["permissionDecision"] == "ask"
    assert "force" in decision["permissionDecisionReason"]


def test_guard_suppressions_counts_only_added_markers() -> None:
    """An edit that adds a suppression asks; one that keeps or removes one doesn't.

    Why this test is important: editing near an existing suppression is not adding one.
    What it tests: an added ``type: ignore`` asks; unchanged or removed ones don't.
    """
    marker = "x = f()  # type: ignore"
    assert guard_suppressions.reason({"old_string": "x = f()", "new_string": marker})
    assert (
        guard_suppressions.reason({"old_string": marker, "new_string": marker}) is None
    )
    assert (
        guard_suppressions.reason({"old_string": marker, "new_string": "x = f()"})
        is None
    )
    assert guard_suppressions.reason({"content": "import os  # noqa: F401"})


def test_compact_anchor_prints_newest_plan_header(tmp_path: Path) -> None:
    """The newest plan's header, and nothing below it, comes back after compaction.

    Why this test is important: the header is what the agent forgets: which plan, which
    story, which commit.
    What it tests: ``header`` stops at the first ``## `` and ``newest`` picks the
    most recently modified plan.
    """
    plans = tmp_path / "docs" / "local" / "plans"
    plans.mkdir(parents=True)
    old, new = plans / "old.md", plans / "settle.md"
    old.write_text("# Plan: old\n", encoding="utf-8")
    new.write_text(
        "# Plan: settle\n\nStatus: APPROVED\n\n## Stories\nsecret", encoding="utf-8"
    )
    os.utime(old, (1_000, 1_000))
    os.utime(new, (2_000, 2_000))
    found = compact_anchor.newest(tmp_path)
    assert found == new
    assert compact_anchor.header(new) == "# Plan: settle\n\nStatus: APPROVED"
