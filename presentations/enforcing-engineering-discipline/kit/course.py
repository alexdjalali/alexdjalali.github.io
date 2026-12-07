"""The course's single source of truth: its days, their schedules, and the labs.

The agendas, the outline, the "Today" slide of each deck and the index all read from
here, so a time or a title changes in one place.
"""

from __future__ import annotations

from dataclasses import dataclass

TITLE = "Enforcing Engineering Discipline with AI"
SUBTITLE = "A three-day course for engineering teams"
INSTRUCTOR = "AJ Djalali"
LAB_REPO = "Tally"
LAB_ZIP = "downloads/tally-lab.zip"


@dataclass(frozen=True)
class Block:
    """One slot on a day's schedule."""

    start: str
    """Clock time it starts, e.g. ``9:00``."""

    end: str
    """Clock time it ends."""

    kind: str
    """``talk``, ``lab``, ``demo``, ``break``, ``assess`` or ``open``."""

    code: str
    """Module (``M3``) or lab (``L5``) code; empty for breaks."""

    title: str
    """What the block is called on the agenda."""

    summary: str = ""
    """One sentence on what happens in it."""


@dataclass(frozen=True)
class Day:
    """One course day."""

    n: int
    """1, 2 or 3."""

    name: str
    """The day's phase of the lifecycle: Decide, Build & Ship, Scale."""

    title: str
    """The day's title."""

    promise: str
    """What participants leave the day able to do."""

    blocks: tuple[Block, ...]
    """The schedule, in order."""


def _brk(start: str, end: str, title: str = "Break") -> Block:
    """Return a break or lunch block."""
    return Block(start, end, "break", "", title)


DAYS: tuple[Day, ...] = (
    Day(
        1,
        "Decide",
        "The lifecycle, written down",
        "Write the instructions, rules, decisions, stories and plan that an agent "
        "works from, and keep the always-loaded part small.",
        (
            Block(
                "9:00",
                "9:30",
                "open",
                "",
                "Opening: the lifecycle hasn't changed",
                "Why the process you already believe in is now enforceable, and what "
                "skipping it at machine speed costs.",
            ),
            Block(
                "9:30",
                "10:00",
                "talk",
                "M1",
                "Anatomy of an agent system",
                "Instructions, rules, skills, hooks and subagents: what each is for and when each loads.",
            ),
            Block(
                "10:00",
                "10:30",
                "lab",
                "L1",
                "Write the always-loaded file",
                "A project CLAUDE.md for Tally, under 60 lines.",
            ),
            _brk("10:30", "10:45"),
            Block(
                "10:45",
                "11:05",
                "talk",
                "M2",
                "Context is the budget",
                "Every always-loaded line is paid for on every turn; load a rule "
                "where it's needed and nowhere else.",
            ),
            Block(
                "11:05",
                "11:30",
                "lab",
                "L2",
                "Scope the rules",
                "Move standards out of CLAUDE.md into path-scoped rules and measure what that saves.",
            ),
            Block(
                "11:30",
                "11:45",
                "talk",
                "M3",
                "Decisions before code",
                "ADRs, adopt-before-build, and why the human decides.",
            ),
            Block(
                "11:45",
                "12:15",
                "lab",
                "L3",
                "An ADR for the rates client",
                "Decide how Tally talks to the exchange-rate service, with evidence.",
            ),
            _brk("12:15", "1:15", "Lunch"),
            Block(
                "1:15",
                "1:40",
                "talk",
                "M4",
                "Stories an agent can finish",
                "Decomposition, the five-axis score, and gaps that end in a question.",
            ),
            Block(
                "1:40",
                "2:45",
                "lab",
                "L4",
                "Stories and scores",
                "Turn both product requests into scored stories with their gaps.",
            ),
            _brk("2:45", "3:00"),
            Block(
                "3:00",
                "3:20",
                "talk",
                "M5",
                "The plan and its one gate",
                "A plan skill, a plan file, and approval as the only stop.",
            ),
            Block(
                "3:20",
                "4:15",
                "lab",
                "L5",
                "Write /plan, then use it",
                "Author the plan skill and plan the settle-up story with it.",
            ),
            Block(
                "4:15",
                "4:30",
                "assess",
                "",
                "Day 1 check and close",
                "Ten-question check; what carries into Day 2.",
            ),
        ),
    ),
    Day(
        2,
        "Build & Ship",
        "Checks that run once",
        "Drive an agent through TDD and a revert-proven fix, run every check at the "
        "right cadence, guard the dangerous commands, and review once.",
        (
            Block(
                "9:00",
                "9:15",
                "open",
                "",
                "Recap: plausible is not correct",
                "AI code is a statistical approximation; a test is an invariant.",
            ),
            Block(
                "9:15",
                "9:40",
                "talk",
                "M6",
                "TDD with an agent",
                "Red, green, refactor; the bug-fix exception; the test-double policy.",
            ),
            Block(
                "9:40",
                "10:30",
                "lab",
                "L6",
                "Fix the lost cent",
                "A /fix skill, the rounding bug, and the revert that proves the test.",
            ),
            _brk("10:30", "10:45"),
            Block(
                "10:45",
                "11:45",
                "lab",
                "L7",
                "Build settle-up",
                "An /implement skill runs yesterday's approved plan, story by story.",
            ),
            Block(
                "11:45",
                "12:15",
                "talk",
                "M7",
                "Run it once",
                "The cadence table, capture once and read many, and never fail fast.",
            ),
            _brk("12:15", "1:15", "Lunch"),
            Block(
                "1:15",
                "2:00",
                "lab",
                "L8",
                "One gate, every failure",
                "Rewrite Tally's gate and its edit hook to the cadence.",
            ),
            Block(
                "2:00",
                "2:15",
                "talk",
                "M8",
                "Guards that ask",
                "Hooks that put a decision in front of a person, and tests that prove they fire.",
            ),
            Block(
                "2:15",
                "2:45",
                "lab",
                "L9",
                "Two guards, tested both ways",
                "A shell guard and a suppression guard, each with tests.",
            ),
            _brk("2:45", "3:00"),
            Block(
                "3:00",
                "3:20",
                "talk",
                "M9",
                "Review once, docs first, ship",
                "One review over the chain, fixes never re-reviewed, docs in the same commit.",
            ),
            Block(
                "3:20",
                "4:15",
                "lab",
                "L10",
                "Review and verify settle-up",
                "/review and /verify over the settle-up commits; the gate once, last.",
            ),
            Block(
                "4:15",
                "4:30",
                "assess",
                "",
                "Day 2 check and close",
                "Ten-question check; the settle-up branch is the artifact.",
            ),
        ),
    ),
    Day(
        3,
        "Scale",
        "Many agents, one discipline",
        "Generate configuration instead of hand-writing it, put external calls behind "
        "seams, survive compaction, and run independent stories in parallel lanes.",
        (
            Block(
                "9:00",
                "9:30",
                "talk",
                "M10",
                "Generate, don't hand-write",
                "Rules and skills as generated output; seams as declared shapes; "
                "carrying it all to Cursor and Copilot.",
            ),
            Block(
                "9:30",
                "10:30",
                "lab",
                "L11",
                "The rates seam",
                "A Protocol, a stub, an HTTP backend with a timeout, chosen by config.",
            ),
            _brk("10:30", "10:45"),
            Block(
                "10:45",
                "11:05",
                "talk",
                "M11",
                "Models by role, and compaction",
                "Which model does what, why one chain stays on one model, and the "
                "window that kept summarizing itself.",
            ),
            Block(
                "11:05",
                "11:30",
                "lab",
                "L12",
                "Survive compaction",
                "A compact-anchor hook and model pins on the skills.",
            ),
            Block(
                "11:30",
                "12:15",
                "demo",
                "M12",
                "One checkout per story",
                "Worktrees, the files git doesn't carry, and cleaning up after merge.",
            ),
            _brk("12:15", "1:15", "Lunch"),
            Block(
                "1:15",
                "1:30",
                "talk",
                "M13",
                "Lanes",
                "Parallel agents on stories that share no files, merged in order.",
            ),
            Block(
                "1:30",
                "2:45",
                "lab",
                "L13",
                "Three lanes, one epic",
                "Run the multi-currency stories side by side and merge them.",
            ),
            _brk("2:45", "3:00"),
            Block(
                "3:00",
                "3:15",
                "talk",
                "M14",
                "Keep going",
                "Attention is a cost too; finish the authorized block.",
            ),
            Block(
                "3:15",
                "4:10",
                "lab",
                "L14",
                "Capstone: your own repository",
                "Audit your repo and leave with its CLAUDE.md, one rule, one guard and one gate.",
            ),
            Block(
                "4:10",
                "4:30",
                "assess",
                "",
                "Show and tell, check, close",
                "Three capstones on screen; the course check; what to do Monday.",
            ),
        ),
    ),
)


def day(n: int) -> Day:
    """Return day ``n`` (1-based)."""
    return DAYS[n - 1]


def labs() -> list[tuple[int, Block]]:
    """Every lab block with its day number, in course order."""
    return [(d.n, b) for d in DAYS for b in d.blocks if b.kind == "lab"]
