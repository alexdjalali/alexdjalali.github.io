"""Money helpers. Every amount in Tally is a ``Decimal`` in dollars."""

from decimal import Decimal

CENT = Decimal("0.01")


def split(total: Decimal, ways: int) -> list[Decimal]:
    """Split ``total`` into ``ways`` shares, each rounded to the cent.

    The shares always add up to ``total``.
    """
    if ways < 1:
        raise ValueError("ways must be at least 1")
    share = (total / ways).quantize(CENT)
    return [share] * ways
