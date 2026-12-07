"""Tests for currency conversion."""

from decimal import Decimal

from tally.rates import convert


def test_convert_euros() -> None:
    """Euros convert to dollars at a positive rate.

    Why this test is important: multi-currency trips depend on it.
    What it tests: converting 10 EUR gives a positive dollar amount.
    """
    assert convert(Decimal("10.00"), "EUR") > 0
