# Tally

Split shared expenses with friends and see who owes whom.

```sh
uv sync
uv run tally add ana 90 ana ben cal --description "groceries"
uv run tally balances
uv run tally settle      # the fewest payments that square everyone up
```

Tally stores its ledger in `tally.json` in the current directory; set `TALLY_FILE`
to use another file. Amounts can be in any currency: Tally converts them to dollars
at today's rate.

## Development

`make gate` runs format, lint, type check and tests. Python 3.12+, managed with uv.
