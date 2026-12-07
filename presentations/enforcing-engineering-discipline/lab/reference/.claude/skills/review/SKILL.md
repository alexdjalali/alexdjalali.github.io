---
name: review
description: Review a diff once for correctness, tests, docs and the project's rules, and return findings ranked must_fix, should_fix, suggestion. Use before a commit or a PR, never on a diff that only fixes a previous review's findings.
---

1. Read the diff (`git diff` or `git diff main...HEAD`) and the plan it implements.
2. Check, in order: does it do what the plan says; is each behavior pinned by a test that
   would fail without it; are the docs it touches current; does it break a rule in
   `CLAUDE.md` or `.claude/rules/`?
3. Report each finding as `tier · file:line · what is wrong · the fix`. Say "no findings"
   when there are none. Don't invent findings to have something to say.
