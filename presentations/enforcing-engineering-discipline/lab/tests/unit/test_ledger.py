"""Unit tests for ledger balances."""

from decimal import Decimal

import pytest

from tally.ledger import Expense, Ledger


def test_two_people_one_dinner() -> None:
    """The payer is owed the other person's half.

    Why this test is important: this is the whole product in one line.
    What it tests: Ana pays $40 for Ana and Ben; Ana is +20, Ben is -20.
    """
    ledger = Ledger()
    ledger.add(Expense("ana", Decimal("40.00"), ("ana", "ben")))
    assert ledger.balances() == {"ana": Decimal("20.00"), "ben": Decimal("-20.00")}


def test_rejects_non_positive_amount() -> None:
    """A zero or negative expense is refused.

    Why this test is important: refunds are not modelled; a negative amount would
    silently flip who owes whom.
    What it tests: adding a $0 expense raises ``ValueError``.
    """
    with pytest.raises(ValueError):
        Ledger().add(Expense("ana", Decimal("0"), ("ana",)))
