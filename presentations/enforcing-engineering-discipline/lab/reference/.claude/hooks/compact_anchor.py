#!/usr/bin/env python3
"""SessionStart hook (compact|resume): put the active plan's header back in context.

Compaction summarizes the conversation, and a summary forgets details: which plan,
which story, which commit. This prints the newest plan's header (everything above its
first "## " heading); SessionStart stdout is added to the agent's context.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

PLANS = Path("docs/local/plans")


def header(plan: Path) -> str:
    """Return the lines of ``plan`` above its first second-level heading."""
    out: list[str] = []
    for line in plan.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            break
        out.append(line)
    return "\n".join(out).strip()


def newest(root: Path) -> Path | None:
    """Return the most recently modified plan under ``root``, if any."""
    plans = sorted((root / PLANS).glob("*.md"), key=lambda p: p.stat().st_mtime)
    return plans[-1] if plans else None


def main() -> int:
    """Print the active plan's header, or nothing when there is no plan."""
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR", "."))
    plan = newest(root)
    if plan:
        print(f"Active plan {plan.relative_to(root)}; re-read it before continuing.\n")
        print(header(plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
