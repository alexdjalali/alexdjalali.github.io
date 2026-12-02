"""Lay out a slide's flow diagram once, for both the HTML and PowerPoint renderers.

A ``diagram`` slide's bullets describe the picture:

- A stage line puts boxes in one column, left to right: ``"kind: Title / line / line ; kind: Title"``.
  Boxes are separated by `` ; ``; a box's title and subtitle lines are separated by `` / ``.
- An edge line, ``"edge: Title > Title"``, draws an arrow between two boxes named by title.
  Without any edge lines, each stage connects to the next: one-to-one when the stages
  have the same number of boxes, fanned out or in when one side has a single box.

Coordinates are abstract units on a CANVAS_W x CANVAS_H canvas; renderers scale them.
"""

from dataclasses import dataclass, field

CANVAS_W, CANVAS_H = 1376, 540
STAGE_GAP, BOX_GAP = 56, 20
PAD_X, PAD_Y, MIN_H = 18, 14, 92
TITLE_PX, SUB_PX = 31, 25
TITLE_LH, SUB_LH = 1.2, 1.3
CHAR_W = 0.53  # average Roboto glyph width as a fraction of font size

ARROW, RED = "#3A4A5C", "#B3261E"
"""Arrow colors: ordinary, and blocked (into an `off` or `topic` box)."""


@dataclass(frozen=True)
class Style:
    """How one box kind looks, as hex colors both renderers use."""

    fill: str
    line: str
    title: str
    sub: str
    dashed: bool = False


BOX_STYLE: dict[str, Style] = {
    "person": Style("#FFFFFF", "#051E39", "#051E39", "#051E39"),
    "trigger": Style("#DEBD88", "#8F713D", "#051E39", "#051E39"),
    "flow": Style("#F9F6E5", "#8F713D", "#051E39", "#051E39"),
    "agent": Style("#051E39", "#051E39", "#FFFFFF", "#FFFFFF"),
    "knowledge": Style("#F9F6E5", "#8F713D", "#051E39", "#051E39"),
    "tool": Style("#FFFFFF", "#004C97", "#004C97", "#051E39"),
    "off": Style("#FFFFFF", RED, RED, RED, dashed=True),
    "topic": Style("#FFFFFF", "#3A4A5C", "#051E39", "#051E39", dashed=True),
}
"""Box kinds and their look: a person, a trigger, a flow step, an agent, knowledge,
a tool, something deliberately switched off, and a built-in topic."""

KINDS = tuple(BOX_STYLE)


@dataclass
class Box:
    """One labelled box, placed on the canvas."""

    kind: str
    """One of KINDS."""
    title: str
    """Bold first line; also the name edge lines refer to."""
    subtitle: list[str]
    """Smaller lines under the title, as written (before wrapping)."""
    stage: int
    """Column index, left to right."""
    x: float = 0
    y: float = 0
    w: float = 0
    h: float = 0
    title_lines: list[str] = field(default_factory=list)
    """Title wrapped to the box width."""
    sub_lines: list[str] = field(default_factory=list)
    """Subtitle wrapped to the box width."""


@dataclass
class Edge:
    """An arrow from one box to another; dashed when it points at a switched-off box."""

    src: Box
    dst: Box

    @property
    def dashed(self) -> bool:
        """Arrows into an `off` box (blocked) or a `topic` box (built-in path) are dashed."""
        return self.dst.kind in ("off", "topic")

    @property
    def color(self) -> str:
        """Red into an `off` box, the ordinary arrow color otherwise."""
        return RED if self.dst.kind == "off" else ARROW


def wrap(text: str, width: float, px: int) -> list[str]:
    """Greedy word wrap of ``text`` to ``width`` canvas units at font size ``px``."""
    per_line = max(4, int(width / (px * CHAR_W)))
    lines: list[str] = []
    for word in text.split():
        if lines and len(lines[-1]) + 1 + len(word) <= per_line:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


def text_rows(b: Box) -> list[tuple[str, float, bool]]:
    """Return (text, baseline y, is_title) for each line of a placed box, centred vertically."""
    rows = [(t, TITLE_PX * TITLE_LH, True) for t in b.title_lines]
    rows += [(t, SUB_PX * SUB_LH, False) for t in b.sub_lines]
    y = b.y + (b.h - sum(lh for _, lh, _ in rows)) / 2
    out: list[tuple[str, float, bool]] = []
    for text, lh, is_title in rows:
        y += lh
        out.append((text, y - lh * 0.24, is_title))
    return out


def parse(bullets: list[str]) -> tuple[list[Box], list[tuple[str, str]]]:
    """Split diagram bullets into boxes (with stage numbers) and named edges."""
    boxes: list[Box] = []
    named: list[tuple[str, str]] = []
    stage = 0
    for line in bullets:
        if line.startswith("edge: "):
            src, _, dst = line.removeprefix("edge: ").partition(" > ")
            named.append((src.strip(), dst.strip()))
            continue
        for part in line.split(" ; "):
            kind, _, rest = part.partition(": ")
            if kind not in KINDS:
                raise ValueError(f"diagram: unknown box kind {kind!r} in {part!r}")
            title, *sub = [s.strip() for s in rest.split(" / ")]
            boxes.append(Box(kind, title, sub, stage))
        stage += 1
    return boxes, named


def default_edges(stages: list[list[Box]]) -> list[Edge]:
    """Connect each stage to the next: pairwise if equal in size, else fan in or out."""
    edges: list[Edge] = []
    for left, right in zip(stages, stages[1:]):
        if len(left) == len(right):
            edges += [Edge(a, b) for a, b in zip(left, right)]
        elif len(left) == 1:
            edges += [Edge(left[0], b) for b in right]
        elif len(right) == 1:
            edges += [Edge(a, right[0]) for a in left]
    return edges


def layout(bullets: list[str]) -> tuple[list[Box], list[Edge]]:
    """Return placed boxes and edges for a diagram slide's bullets."""
    boxes, named = parse(bullets)
    n = max(b.stage for b in boxes) + 1
    stages = [[b for b in boxes if b.stage == s] for s in range(n)]
    col_w = (CANVAS_W - STAGE_GAP * (n - 1)) / n
    for s, col in enumerate(stages):
        inner = col_w - 2 * PAD_X
        for b in col:
            b.title_lines = wrap(b.title, inner, TITLE_PX)
            b.sub_lines = [w for line in b.subtitle for w in wrap(line, inner, SUB_PX)]
        h = max(
            MIN_H,
            *(
                2 * PAD_Y
                + len(b.title_lines) * TITLE_PX * TITLE_LH
                + len(b.sub_lines) * SUB_PX * SUB_LH
                for b in col
            ),
        )
        top = (CANVAS_H - (h * len(col) + BOX_GAP * (len(col) - 1))) / 2
        for k, b in enumerate(col):
            b.x, b.y, b.w, b.h = (
                s * (col_w + STAGE_GAP),
                top + k * (h + BOX_GAP),
                col_w,
                h,
            )
    if not named:
        edges = default_edges(stages)
    else:
        by_title = {b.title: b for b in boxes}
        missing = [t for pair in named for t in pair if t not in by_title]
        if missing:
            raise ValueError(f"diagram: edge names no box titled {missing!r}")
        edges = [Edge(by_title[a], by_title[b]) for a, b in named]
    for col in stages[1:]:
        align_to_sources(col, edges)
    return boxes, edges


def align_to_sources(col: list[Box], edges: list[Edge]) -> None:
    """Move a stage's boxes level with their sources when each is fed by exactly one box.

    Applies only when every box in the stage has one incoming arrow from a distinct box in
    the previous stage and the moved boxes don't overlap; otherwise the stage stays centred.
    """
    srcs: list[Box] = []
    for b in col:
        ins = [ed.src for ed in edges if ed.dst is b]
        if len(ins) != 1 or ins[0].stage != b.stage - 1 or ins[0] in srcs:
            return
        srcs.append(ins[0])
    ys = [s.y + s.h / 2 - b.h / 2 for s, b in zip(srcs, col)]
    spans = sorted(zip(ys, (b.h for b in col)))
    if any(y1 + h1 + BOX_GAP / 2 > y2 for (y1, h1), (y2, _) in zip(spans, spans[1:])):
        return
    for b, y in zip(col, ys):
        b.y = y
