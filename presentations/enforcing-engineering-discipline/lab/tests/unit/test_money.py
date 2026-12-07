"""Unit tests for splitting money."""

from decimal import Decimal

import pytest

from tally.money import split


def test_split_even_amount() -> None:
    """An even amount splits into equal shares.

    Why this test is important: every balance in Tally is built from splits.
    What it tests: $10.00 two ways is two shares of $5.00.
    """
    assert split(Decimal("10.00"), 2) == [Decimal("5.00"), Decimal("5.00")]


def test_split_rejects_zero_ways() -> None:
    """Splitting zero ways is an error, not a division by zero.

    Why this test is important: a bad participant list must fail loudly.
    What it tests: ``ways=0`` raises ``ValueError``.
    """
    with pytest.raises(ValueError):
        split(Decimal("10.00"), 0)
