# Reference configuration

What the Tally repository looks like at the end of the course: a project `CLAUDE.md`,
two path-scoped rules, six skills, four hooks, a gate that reports every failure, and the
templates the skills fill in. Compare it with yours after each lab; don't copy it before.

| Path | What it is | Lab |
|---|---|---|
| `CLAUDE.md` | always-loaded project instructions (kept short: it costs on every turn) | 1 |
| `.claude/rules/*.md` | standards that load only for the paths they name | 1 |
| `docs/adr/0000-template.md`, `.claude/skills/adr/` | decisions before code | 2 |
| `docs/stories/TEMPLATE.md` | a story with its five-axis score | 3 |
| `docs/plans/TEMPLATE.md`, `.claude/skills/plan/` | the plan and its one approval gate | 4 |
| `.claude/skills/fix/`, `implement/` | TDD and the revert-proven bug fix | 5 |
| `Makefile`, `.claude/hooks/format_on_edit.py` | the gate, and the cadence of checks | 6 |
| `.claude/hooks/guard_*.py`, `.claude/settings.json` | guards that ask | 7 |
| `.claude/skills/review/`, `verify/` | one review, one gate, last | 8 |
| `.claude/hooks/compact_anchor.py` | the plan survives compaction | 10 |

To use it in your own clone: `cp -R reference/.claude reference/CLAUDE.md reference/Makefile .`
and `cp -R reference/docs/* docs/`. The hooks are tested in `tests/hooks/`.
