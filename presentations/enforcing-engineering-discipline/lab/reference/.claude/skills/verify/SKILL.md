---
name: verify
description: Verify a finished plan — check every acceptance criterion, review the whole chain once, fix all findings in one commit, run the program for real, then the full gate once, last. Use after /implement.
---

1. For each acceptance criterion in the plan, cite the test or command that proves it.
2. Run `/review` once over all of the plan's commits. Fix every finding, all tiers, in one
   commit, checked against the findings. Never review the fixes again.
3. Run the program on a real case (`uv run tally …`) and compare its output with
   what the plan says it should print.
4. Run `make gate` once, saving the log and exit status. Red: fix, re-run only the failing
   step, then the gate once more.
5. Set `Status: VERIFIED` with the SHA the gate passed on.
