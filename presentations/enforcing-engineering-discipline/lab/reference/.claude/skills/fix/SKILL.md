---
name: fix
description: Fix one contained bug — reproduce, find the root cause, make the smallest fix, then write the reproducing test and prove it with a revert. Use for a wrong result, an error or a failing test.
---

1. Reproduce it: the input, what happened, what should have happened.
2. Find the root cause and state it in one sentence. If you can't, state one hypothesis
   and test it, changing one thing at a time. Never fix a symptom.
3. Make the smallest fix. Fix any comment or doc that described the wrong behavior.
4. Write the test that fails because the bug existed.
5. Prove it: undo the fix by editing (never `git stash`), run the test (it fails), redo the
   fix (it passes).
6. Run `make fast` once. Report the cause, the fix, the test and the proof.
