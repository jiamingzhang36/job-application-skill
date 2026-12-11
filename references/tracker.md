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
3. Use the template’s blank first data row for the first application. For later applications, add a row inside the table and copy the style of an existing data row.
4. Append to Notes with a date prefix; never erase earlier history.
5. A rejection sets Status to Rejected and Last update to the email date, and clears Next step.
6. Leave a cell blank rather than guessing. For example, if the deadline column needs a time but the posting gives only a date, put the date in Notes.
7. Keep the user's display order. For a tracker ordered by submission date, sort by that date alone, keep the existing order for ties, and place undated records last. A status update changes the last update date and preserves the submission date.
8. Reopen the saved workbook. Confirm the intended row, table and filter ranges, and preserved formulas, validation, dates and hyperlinks. Compare records by their application key if rows were sorted.
9. Omit grades, personal identification numbers and full contact details from the tracker.

When extending a native Excel table, update its range and the table filter range together. Check the saved workbook for features the editing tool may not preserve.
