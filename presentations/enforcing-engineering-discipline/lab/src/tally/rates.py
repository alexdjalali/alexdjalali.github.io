"""Currency conversion through an exchange-rate web service."""

import json
import urllib.request
from decimal import Decimal

RATES_URL = "https://rates.example.com/latest"


def convert(amount: Decimal, currency: str) -> Decimal:
    """Convert ``amount`` in ``currency`` to dollars at today's rate."""
    with urllib.request.urlopen(f"{RATES_URL}?base={currency}") as resp:
        body = json.loads(resp.read())
    return (amount * Decimal(str(body["rates"]["USD"]))).quantize(Decimal("0.01"))
