"""Figures tied to one page: data-driven ones (research, patents, lifeline, lanes) and the constructions."""

from __future__ import annotations

from figures import constructions as c
from figures.bib import output_by_year, patent_pending
from figures.constructions import LEAD
from figures.data import HORIZON
from figures.model import BibEntry, Figure, FigureContext
from figures.registry import FigureBuilder
from figures.svg import PRIMARIES, B, Fig, R, Y, rect

_KIND_COLOURS = (("paper", B), ("dissertation", Y))
_PATENT_COLOURS = (("granted", R), ("pending", Y))
_LANES = {
    "education": (20, B, "Education"),
    "work": (44, R, "Work"),
    "side": (68, Y, "Side"),
}


_LEGEND = {"paper": "papers"}
"""Legend text for a kind whose plural differs from its key."""


def _stacked_by_year(counts: dict[tuple[int, str], int], kinds: tuple[tuple[str, str], ...]) -> Fig:
    """Draw one stacked bar per year of ``counts``, keyed ``(year, kind)``, plus a legend of ``kinds``."""
    years = list(range(min(y for y, _ in counts), max(y for y, _ in counts) + 1))
    tallest = max(sum(counts.get((yr, k), 0) for k, _ in kinds) for yr in years)
    unit = min(9.0, 60.0 / tallest)
    bw, x0 = 80 / len(years), 12
    f = Fig(LEAD + 0.1).line((x0, 80), (92, 80), dt=0.1)
    for i, yr in enumerate(years):
        x, y = x0 + i * bw, 80.0
        for kind, colour in kinds:
            n = counts.get((yr, kind), 0)
            if n:
                h = n * unit
                f.grow(rect(x + 0.6, y - h, bw - 1.2, h, colour), vertical=True, dt=0.05)
                y -= h
        if len(years) <= 4 or yr % 4 == 3 or yr == years[-1]:
            f.text(x + bw / 2, 86, str(yr), 3, italic=False, dt=0.01)
    for (kind, colour), lx in zip(kinds, (14, 38, 62), strict=False):
        f.pop(rect(lx, 9, 3.2, 3.2, colour)).text(lx + 4.5, 12, _LEGEND.get(kind, kind), 3.2, "start")
    return f


def research_output(ctx: FigureContext) -> Figure:
    """Stack papers (blue) and the dissertation (yellow) for each year; patents have their own figure."""
    counts = {k: n for k, n in output_by_year(ctx.bib).items() if k[1] != "patent"}
    if not counts:
        raise ValueError("research_output: no bibliography entries (is static/bib empty?)")
    years = sorted({y for y, _ in counts})
    f = _stacked_by_year(counts, _KIND_COLOURS)
    return Figure(
        f.svg(),
        f"Stacked bars of research output per year from {years[0]} to {years[-1]}: "
        "papers and the dissertation",
    )


def _status(entry: BibEntry) -> str:
    return "pending" if patent_pending(entry) else "granted"


def patent_output(ctx: FigureContext) -> Figure:
    """Stack granted patents (red) and pending applications (yellow) for each year."""
    patents = [e for e in ctx.bib if e.kind == "patent"]
    if not patents:
        raise ValueError("patent_output: no patent entries (no static/bib/*patent*.bib files)")
    counts: dict[tuple[int, str], int] = {}
    for e in patents:
        counts[(e.year, _status(e))] = counts.get((e.year, _status(e)), 0) + 1
    years = sorted({y for y, _ in counts})
    granted = sum(n for (_, k), n in counts.items() if k == "granted")
    f = _stacked_by_year(counts, _PATENT_COLOURS)
    return Figure(
        f.svg(),
        f"Stacked bars of patents per year from {years[0]} to {years[-1]}: "
        f"{granted} granted and {len(patents) - granted} pending",
    )


def lifeline(ctx: FigureContext) -> Figure:
    """Draw the places lived, 1984 to now, as one measured line with a bar per place."""
    y0, y1 = 1984, HORIZON

    def xs(y: float) -> float:
        return 4 + (y - y0) / (y1 - y0) * 92

    f = Fig(LEAD).line((4, 50), (96, 50), w=0.3, dt=0.1)
    for i, place in enumerate(ctx.locations):
        x0, x1 = xs(place.start), xs(place.end)
        mid, up = (x0 + x1) / 2, i % 2 == 0
        f.grow(rect(x0, 46, x1 - x0, 8, PRIMARIES[i % 4]), dt=0.08)
        f.line((mid, 46 if up else 54), (mid, 40 if up else 60), w=0.2, dt=0.01)
        f.text(mid, 37 if up else 64.5, place.short, 2.6, dt=0.02)
    for yr in range(1984, int(HORIZON) + 1, 10):
        f.text(xs(yr), 74, str(yr), 2.6, italic=False, dt=0.01)
    svg = f.svg(ratio="3 / 1", view="0 25 100 55", marks=False)
    return Figure(
        svg, f"A timeline from 1984 to now with one bar for each of {len(ctx.locations)} places lived"
    )


def career_lanes(ctx: FigureContext) -> Figure:
    """Draw education, work and side-work entries as bars in three lanes."""
    y0, y1 = 1999, HORIZON

    def xs(y: float) -> float:
        return 18 + (y - y0) / (y1 - y0) * 78

    f = Fig(LEAD)
    for ly, _colour, name in _LANES.values():
        f.line((18, ly + 8), (96, ly + 8), w=0.2, dt=0.04).text(2, ly + 5, name, 3, "start", italic=False)
    for i, e in enumerate(ctx.timeline):
        ly, colour, _ = _LANES[e.lane]
        width = max(0.8, xs(e.end) - xs(e.start))
        f.grow(rect(xs(e.start), ly + (i % 2) * 4, width, 3.4, colour), dt=0.06)
    for yr in range(2000, int(HORIZON) + 1, 5):
        f.line((xs(yr), 88), (xs(yr), 90), w=0.2, dt=0.01).text(
            xs(yr), 95, str(yr), 2.6, italic=False, dt=0.01
        )
    svg = f.svg(ratio="2 / 1", view="0 10 100 90", marks=False)
    return Figure(svg, f"Career lanes from 1999 to now with a bar for each of {len(ctx.timeline)} entries")


PAGE_FIGURES: dict[str, FigureBuilder] = {
    "pages/research-output": research_output,
    "pages/patent-output": patent_output,
    "pages/lifeline": lifeline,
    "pages/career-lanes": career_lanes,
    "pages/ai-venn": c.ai_venn,
    "pages/not-found": c.not_found,
    "pages/scout": c.scout,
    "talks/enforcing-engineering-discipline": c.ratchet,
    "talks/tiya-applied-ai": c.days_one_two,
    "talks/gt-medellin-scaleups": c.cohort,
    "talks/tiya-applied-ai-days-2-3": c.days_two_three,
    "talks/esslli-2014-conceptual-epistemic": c.mediated,
    "talks/countability-2010": c.three_ingredients,
    "talks/lsa-2008-bridging": c.bridging,
    "talks/lsa-2008-scalar": c.scalar,
    "talks/lsa-2007-said-implicated": c.gradient,
    "projects/conversational-document-intelligence": c.nine_formats,
    "projects/knowledge-engine-toolkit": c.toolkit,
    "courses/tiya-applied-ai": c.three_days,
    "courses/professional-software-engineering": c.semester,
    "courses/enforcing-engineering-discipline": c.discipline_days,
    "projects/house-proceedings-corpus": c.corpus,
    "projects/enterprise-search-ingestion": c.knn,
    "projects/perceptivepanda": c.interview,
    "projects/cleargraph-ask-data": c.nl_to_viz,
    "projects/poot": c.hasse,
    "projects/dissertation": c.comparative,
    "projects/synthetic-logic": c.join_table,
}
"""Page figures keyed ``<kind>/<key>``, the path of the partial under ``figures/``."""

CARD_FIGURES: dict[str, FigureBuilder] = {"definition": c.definition}
"""Figures drawn only into social cards (``og-default.png``); no partial is written for them."""
