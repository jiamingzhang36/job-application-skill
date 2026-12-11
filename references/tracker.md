# Application tracker

`templates/tracker_template.xlsx` has one sheet, `Applications`, with an Excel table named `ApplicationLog`:

| Column | Meaning |
| --- | --- |
| Employer | Employer name as on the posting |
| Role | Exact posting title |
| Req ID | Requisition or job ID |
| Track | Role family, e.g. data science, economist, consulting |
| Status | One of: Submitted, Acknowledged, Screening, Materials requested, Assessment, Interview, Offer, Rejected, Withdrawn |
| Submitted | Date the user confirmed submission |
| Last update | Date of the latest event |
| Notes | Dated history: materials used, form choices, events |
| Next step | What the user is waiting for or must do |
| Deadline | Official posting deadline, if known |
| Evidence | How submission was confirmed (user confirmation, receipt email, sent-mail link) |
| Link | Public posting URL with session parameters removed |

If the user already has a tracker, use its columns and conventions instead, and record the path in `profile.md`.

## Editing rules

1. Copy the workbook to a temporary backup before editing.
2. Match the existing row on employer and requisition ID. Without an ID, match on employer, title, location and hiring season. Ask if more than one row matches.
3. Add new rows inside the table and extend the table range if needed. Copy the style of an existing data row.
4. Append to Notes with a date prefix; never erase earlier history.
5. A rejection sets Status to Rejected and Last update to the email date, and clears Next step.
6. Leave a cell blank rather than guessing. For example, if the deadline column needs a time but the posting gives only a date, put the date in Notes.
7. Afterwards, compare the backup with the saved file cell by cell and confirm that only the intended cells changed. Keep formulas, filters, validation and hyperlinks intact.
8. Never write grades, ID numbers or full contact details into the tracker.

With Python, `openpyxl` covers all of this. Set `ws.tables["ApplicationLog"].ref` when you extend the table.
