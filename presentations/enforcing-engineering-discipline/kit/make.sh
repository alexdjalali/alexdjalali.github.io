#!/bin/sh
# Rebuild the Enforcing Engineering Discipline kit: pages, decks, agendas, PDFs, lab zip.
# Output goes to static/presentations/enforcing-engineering-discipline/ (see build.py).
set -eu
cd "$(dirname "$0")"
uv run --quiet python build.py --pdf
