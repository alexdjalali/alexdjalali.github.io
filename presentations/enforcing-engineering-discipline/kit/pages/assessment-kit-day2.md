kicker: Assessment kit · Day 2 · Facilitators
title: Day 2 check and artifact rubric
sub: The settle-up branch is the day's artifact. Review it with the participant, not after they've gone.
---

## Check: answers

| # | Answer | Points to draw out |
|---|---|---|
| 1 | A test that passes before the code exists tests nothing | Agents write tautological tests readily; the red run is the evidence. |
| 2 | After the fix; prove it by undoing the fix (fails), redoing it (passes) | Undo by editing, not `git stash`, which can sweep up unrelated work. |
| 3 | `urlopen`, patched in `tally.rates`, where it's imported | Never Tally's own modules. An integration test would hit a real service in a container instead. |
| 4 | Format per edit; unit tests per TDD task; lint, types, integration per story; E2E and live runs once after the last commit; the full suite once in the full gate | Cheap checks often, expensive checks once. |
| 5 | Half-written code is always lint-dirty; per-edit lint pulls the agent into fixing unfinished code | The import added for line 40 gets deleted, then put back. |
| 6 | It runs the suite twice to read output the first run already printed | Save output and exit status once; read the log as often as you like. |
| 7 | `&&` stops at the first failure and hides the rest | One run should report everything there is to fix; fewer rounds. |
| 8 | A denial teaches the agent to find another spelling; asking puts the decision and reason in front of a person | The person's approval is the override. |
| 9 | Test it both ways: it asks when it should, and stays quiet when it should; plus one end-to-end run | "A guard that never fires looks exactly like a guard with nothing to catch." |
| 10 | An agent reviewing an agent's fixes always finds something; there's no exit | Fixes go in one commit checked against the findings. |

## Artifact rubric

| Artifact | Meets | Partly | Not yet |
|---|---|---|---|
| Lost-cent fix | shares sum to the total; reproducing test with revert proof shown in the session; the `type: ignore` removed and its bug fixed | fixed without revert proof, or the suppression left | not fixed, or fixed by rounding the total |
| Settle-up | one commit per story, conventional messages; tests written first; README true; hand-checked case matches | commits not per story, or docs left stale | not implemented |
| Gate | reports every failing check in one run; non-zero exit on any failure; format first | runs all checks but exits 0 on failure | still `&&` |
| Edit hook | formats only; warns on new `print(` with exit 2; wired and seen firing | lints on every edit | none |
| Guards | both guards with tests both ways and one end-to-end test; prefix `--no-veri` caught; quoted strings not | guards without tests | none |
| Review and verify | findings tiered; fixes in one commit; plan `VERIFIED` with a gate SHA | re-reviewed fixes, or no SHA | not run |

## What to watch for

- Agents "fixing" the cent by rounding the balances instead of distributing the remainder.
- A revert proof done with `git stash` or `git checkout`. Stop it; that's the guard from L9 in miniature.
- Participants interrupting `/implement` between stories. Ask them to write the urge down instead.
- A green gate claimed without a log. Ask to see the exit status line.
