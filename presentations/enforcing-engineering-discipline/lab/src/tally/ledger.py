"""The ledger: expenses in, balances out."""

from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal

from tally.money import split


@dataclass(frozen=True)
class Expense:
    """One shared expense: who paid, how much, and who shares it."""

    payer: str
    amount: Decimal
    participants: tuple[str, ...]
    description: str = ""


class Ledger:
    """An ordered list of expenses with the balances they imply."""

    def __init__(self, expenses: list[Expense] | None = None) -> None:
        """Start a ledger, empty or from saved expenses."""
        self.expenses: list[Expense] = list(expenses or [])

    def add(self, expense: Expense) -> None:
        """Record an expense. Amounts must be positive and someone must share it."""
        if expense.amount <= 0:
            raise ValueError("amount must be positive")
        if not expense.participants:
            raise ValueError("an expense needs at least one participant")
        self.expenses.append(expense)

    def balances(self) -> dict[str, Decimal]:
        """Return each person's balance: positive is owed money, negative owes it."""
        totals: defaultdict[str, Decimal] = defaultdict(Decimal)
        for e in self.expenses:
            totals[e.payer] += e.amount
            for person, share in zip(
                e.participants, split(e.amount, len(e.participants)), strict=True
            ):
                totals[person] -= share
        return dict(sorted(totals.items()))
