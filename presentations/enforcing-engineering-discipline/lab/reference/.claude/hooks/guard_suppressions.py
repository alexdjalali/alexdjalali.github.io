#!/usr/bin/env python3
"""PreToolUse guard for Edit and Write: ask before an edit adds a suppression.

A suppression silences a check instead of satisfying it. The person may still
approve one; the agent may not add one on its own.
"""

from __future__ import annotations

import json
import re
import sys

MARKERS = re.compile(r"#\s*noqa|type:\s*ignore|pyright:\s*ignore|#\s*nosec")


def count(text: str) -> int:
    """Count suppression markers in ``text``."""
    return len(MARKERS.findall(text))


def reason(tool_input: dict[str, str]) -> str | None:
    """Return why the edit needs approval: more markers than the text it replaces."""
    new = tool_input.get("new_string") or tool_input.get("content") or ""
    old = tool_input.get("old_string") or ""
    added = count(new) - count(old)
    if added > 0:
        return f"this edit adds {added} suppression(s); fix the finding instead"
    return None


def main() -> int:
    """Read the hook payload on stdin; print an ask decision if the edit needs one."""
    payload = json.load(sys.stdin)
    why = reason(payload.get("tool_input", {}))
    if why:
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "ask",
                        "permissionDecisionReason": f"guard_suppressions: {why}",
                    }
                }
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
