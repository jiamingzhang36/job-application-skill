#!/usr/bin/env python3
"""Create an empty application tracker (templates/tracker_template.xlsx)."""
import argparse
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

COLUMNS = [("Employer", 22), ("Role", 44), ("Req ID", 14), ("Track", 16), ("Status", 18),
           ("Submitted", 12), ("Last update", 12), ("Notes", 60), ("Next step", 24),
           ("Deadline", 12), ("Evidence", 22), ("Link", 40)]
STATUSES = ["Submitted", "Acknowledged", "Screening", "Materials requested", "Assessment",
            "Interview", "Offer", "Rejected", "Withdrawn"]

def main():
    default = Path(__file__).resolve().parent.parent / "templates" / "tracker_template.xlsx"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, nargs="?", default=default)
    out = parser.parse_args().out

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Applications"
    for index, (name, width) in enumerate(COLUMNS, start=1):
        header = sheet.cell(1, index, name)
        header.font = Font(bold=True, color="FFFFFF")
        header.fill = PatternFill("solid", fgColor="1F4E78")
        sheet.column_dimensions[header.column_letter].width = width
        sheet.cell(2, index).alignment = Alignment(wrap_text=True, vertical="top")

    for column in ("F", "G", "J"):
        sheet[f"{column}2"].number_format = "yyyy-mm-dd"

    validation = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
    sheet.add_data_validation(validation)
    validation.add("E2:E1000")
    table = Table(displayName="ApplicationLog", ref="A1:L2")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    sheet.add_table(table)
    sheet.freeze_panes = "C2"
    out.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(out)
    print(out)


if __name__ == "__main__":
    main()
