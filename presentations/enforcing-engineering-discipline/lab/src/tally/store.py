"""Save and load a ledger as a JSON file."""

import json
from decimal import Decimal
from pathlib import Path

from tally.ledger import Expense, Ledger


class JsonStore:
    """A ledger kept in one JSON file."""

    def __init__(self, path: Path) -> None:
        """Use the file at ``path``; it need not exist yet."""
        self.path = path

    def load(self) -> Ledger:
        """Read the ledger, or return an empty one if the file is missing."""
        if not self.path.exists():
            return Ledger()
        rows = json.loads(self.path.read_text(encoding="utf-8"))
        return Ledger(
            [
                Expense(
                    payer=r["payer"],
                    amount=Decimal(r["amount"]),
                    participants=r["participants"],  # type: ignore
                    description=r.get("description", ""),
                )
                for r in rows
            ]
        )

    def save(self, ledger: Ledger) -> None:
        """Write the whole ledger back to the file."""
        rows = [
            {
                "payer": e.payer,
                "amount": str(e.amount),
                "participants": list(e.participants),
                "description": e.description,
            }
            for e in ledger.expenses
        ]
        self.path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
