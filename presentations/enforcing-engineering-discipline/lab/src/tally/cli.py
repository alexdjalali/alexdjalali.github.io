"""The ``tally`` command line: add expenses, show balances."""

import argparse
import os
from decimal import Decimal
from pathlib import Path

from tally.ledger import Expense
from tally.store import JsonStore


def main(argv: list[str] | None = None) -> int:
    """Parse ``argv`` and run one command; return the exit status."""
    parser = argparse.ArgumentParser(prog="tally")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="record an expense")
    add.add_argument("payer")
    add.add_argument("amount", type=Decimal)
    add.add_argument("participants", nargs="+")
    add.add_argument("--description", default="")
    sub.add_parser("balances", help="show who owes whom")
    args = parser.parse_args(argv)

    store = JsonStore(Path(os.environ.get("TALLY_FILE", "tally.json")))
    ledger = store.load()
    if args.command == "add":
        ledger.add(Expense(args.payer, args.amount, tuple(args.participants), args.description))
        store.save(ledger)
        return 0
    for person, balance in ledger.balances().items():
        print(f"{person:<12}{balance:>10}")
    return 0
