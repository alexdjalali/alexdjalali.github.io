# Request: trips abroad

*From the product owner, after a team offsite in Lisbon.*

Three things came up on the trip.

1. People paid in euros. Tally should take an amount in any currency and record it
   in dollars at that day's rate. Right now there's a `rates.py`, but nobody trusts
   it: the tests hang when the Wi-Fi is bad, and when the rates site was down the
   whole command froze.
2. Finance wants the ledger as a CSV they can open in a spreadsheet: date, payer,
   amount, participants, description.
3. A few people want a warning when their share of the trip passes a budget they
   set, say $500.

These feel independent to me, so maybe three people could take one each?
