#!/usr/bin/env python3
"""PostToolUse hook for Edit and Write: format the file, and nothing else.

It never runs the linter. Half-written code is always lint-dirty (an import added on
line 3 for use on line 40 is "unused" until line 40 exists), and a per-edit lint pulls
the agent into fixing code it hasn't finished writing. Lint and type check run once
per block of work, in the fast checks. A stray print() is the one thing it warns about:
on stderr with exit 2, the PostToolUse channel the agent reads.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path


def formatter(path: Path) -> list[str] | None:
    """Return the format command for ``path``, or None if no formatter applies."""
    if path.suffix != ".py":
        return None
    if shutil.which("ruff"):
        return ["ruff", "format", "--quiet", str(path)]
    return ["uv", "run", "--quiet", "ruff", "format", "--quiet", str(path)]


def added_print(new: str, old: str) -> bool:
    """True when the edit adds a print() call outside the CLI module."""
    return new.count("print(") > old.count("print(")


def main() -> int:
    """Format the edited file; warn the agent about a new print()."""
    payload = json.load(sys.stdin)
    tool_input = payload.get("tool_input", {})
    path = Path(tool_input.get("file_path", ""))
    if not path.is_file():
        return 0
    cmd = formatter(path)
    if cmd:
        subprocess.run(cmd, check=False, capture_output=True, timeout=30)
    new = tool_input.get("new_string") or tool_input.get("content") or ""
    old = tool_input.get("old_string") or ""
    if path.suffix == ".py" and path.name != "cli.py" and added_print(new, old):
        print(
            f"{path}: this edit adds print(); use the logger or remove it",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
