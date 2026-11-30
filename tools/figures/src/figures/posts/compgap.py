"""Continuations meet Muskens: one adjective fills both gaps of a comparative through COMPGAP."""

from __future__ import annotations

from figures.model import Figure, FigureContext
from figures.registry import register
from figures.svg import Fig, R, W, Y, circ, rect

SLUG = "continuations-meet-muskens"

FRAME = ("Orcutt", "is", "-er", "than", "Smith", "is")
"""The words of the sentence frame around the two gaps, in order."""
GAPS = ("X", "Y")
"""The two continuized adjective gaps: the compared adjective and the one under *than*."""
COMBINATOR = "λκλP(κPP)"
"""COMPGAP's meaning: the reduplicator, which feeds one adjective to both gaps."""
MEANING = "Δ(tall, tall)(o)(w)(s)(w)"
"""The body of the resulting term: Orcutt at w is compared with Smith at w on one trans-world scale."""

_WORDS = ((9, "Orcutt"), (19, "is"), (38, "-er"), (47, "than"), (57.5, "Smith"), (66.5, "is"))
_GAP_X = (30.0, 75.0)


@register(SLUG)
def compgap(_ctx: FigureContext) -> Figure:
    """Draw *Orcutt is X-er than Smith is Y* with *tall* routed to both gaps by the reduplicator."""
    f = Fig()
    for x, word in _WORDS:
        f.text(x, 36, word, 3.6, dt=0.03)
    for gx, gap in zip(_GAP_X, GAPS, strict=True):
        f.wash(rect(gx - 3.5, 30, 7, 7, Y), dt=0.08).text(gx, 26, gap, 3.4)
    tall = (52.5, 62.0)
    f.wash(circ(*tall, 7, R), dt=0.1).text(tall[0], tall[1] + 1.3, "tall", 3.6, fill=W)
    for gx in _GAP_X:
        f.line((tall[0], tall[1] - 7), (gx, 38), w=0.35, dt=0.08)
    f.text(50, 80, COMBINATOR, 4, italic=False, dt=0.05)
    f.text(50, 90, MEANING, 3.4, italic=False, dt=0.05)
    caption = (
        "The sentence frame “Orcutt is X-er than Smith is Y” with one adjective, tall, routed to both "
        "gaps by the reduplicator λκλP(κPP), giving Δ(tall, tall)(o)(w)(s)(w)"
    )
    return Figure(svg=f.svg(), caption=caption)
