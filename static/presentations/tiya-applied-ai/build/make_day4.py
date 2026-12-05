"""Generate the Day 4 exercise file.

Writes:
  materials/day4/intake-log.xlsx    an empty Excel table named IntakeLog, which the reference build's
                                    Excel tool adds one row to per request email

The reference build reuses the Day 3 sample inbox (materials/day3/work-order-inbox.docx) and the
sandbox SOPs, so Day 4 needs only this one new file.

Run with: uv run --with openpyxl python make_day4.py
"""

import pathlib

from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "materials" / "day4"

COLUMNS = [
    "Received",
    "Subject",
    "Proposed_Priority",
    "Reason",
    "Location",
    "Flags",
    "Status",
]
"""IntakeLog columns, in the order the workbook's Excel tool steps name them. Status is always
written as "Proposed"; only the Facilities Lead changes it."""


def write_xlsx() -> None:
    """Write the empty IntakeLog table: a header row plus one blank row, as Excel tables need a body."""
    OUT.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.worksheets[0]
    ws.title = "IntakeLog"
    ws.append(COLUMNS)
    ws.append([""] * len(COLUMNS))
    for i, name in enumerate(COLUMNS):
        ws.column_dimensions[chr(65 + i)].width = max(14, len(name) + 4)
    table = Table(displayName="IntakeLog", ref=f"A1:{chr(64 + len(COLUMNS))}2")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(table)
    out = OUT / "intake-log.xlsx"
    wb.save(out)
    print(f"{out.relative_to(HERE.parent)}  {len(COLUMNS)} columns")


def main() -> None:
    """Write every Day 4 exercise file."""
    write_xlsx()


if __name__ == "__main__":
    main()
