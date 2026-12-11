#!/usr/bin/env python3
"""Create an empty application tracker (templates/tracker_template.xlsx)."""
import pathlib, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

COLUMNS = [("Employer", 22), ("Role", 44), ("Req ID", 14), ("Track", 16), ("Status", 18),
           ("Submitted", 12), ("Last update", 12), ("Notes", 60), ("Next step", 24),
           ("Deadline", 12), ("Evidence", 22), ("Link", 40)]
STATUSES = ["Submitted", "Acknowledged", "Screening", "Materials requested", "Assessment",
            "Interview", "Offer", "Rejected", "Withdrawn"]

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                   pathlib.Path(__file__).resolve().parent.parent / "templates" / "tracker_template.xlsx")
wb = Workbook(); ws = wb.active; ws.title = "Applications"
for i, (name, width) in enumerate(COLUMNS, start=1):
    c = ws.cell(1, i, name); c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="1F4E78")
    ws.column_dimensions[c.column_letter].width = width
example = ["Example Co", "Data Science Intern, PhD (Summer 2027)", "12345", "Data science", "Submitted",
           None, None, "2026-12-01 Submitted with Data_Science_Resume.pdf. Delete this example row.",
           "Wait for recruiter", None, "User confirmed", "https://example.com/jobs/12345"]
for i, v in enumerate(example, start=1):
    ws.cell(2, i, v).alignment = Alignment(wrap_text=True, vertical="top")
for col in ("F", "G", "J"):
    ws[f"{col}2"].number_format = "yyyy-mm-dd"
dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
ws.add_data_validation(dv); dv.add("E2:E1000")
t = Table(displayName="ApplicationLog", ref="A1:L2")
t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
ws.add_table(t); ws.freeze_panes = "C2"
wb.save(out); print(out)
