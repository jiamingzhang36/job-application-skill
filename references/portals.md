# Applicant systems: finding postings and filling forms

Notes collected from real application runs. Endpoints are public and need no login; they can change without notice, so fall back to the careers page if one stops working.

## Finding and verifying postings

| System | How to read postings |
| --- | --- |
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/<board>/jobs` lists jobs; `.../jobs/<id>?questions=true` returns the full description and the application questions. The board name is in the careers URL (`job-boards.greenhouse.io/<board>`). |
| Lever | `https://api.lever.co/v0/postings/<company>?mode=json` |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/<company>` |
| Oracle HCM (e.g. large banks) | Search: `https://<tenant>.fa.oraclecloud.com/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList&finder=findReqs;siteNumber=<site>,keyword="<words>",limit=100`. Details: `recruitingCEJobRequisitionDetails?expand=all&onlyData=true&finder=ById;Id="<id>",siteNumber=<site>`; read `ExternalDescriptionStr`, `ExternalQualificationsStr` and `ExternalPostedEndDate`. Site number and tenant are in the careers URL (`.../sites/<site>/job/<id>`). |
| Amazon | `https://www.amazon.jobs/en/search.json?base_query=<words>` |
| Workday | Use the careers page; the `.../wday/cxs/...` JSON endpoints vary by tenant. |
| Eightfold and others | Often block scripted requests; use the site's own search box in the browser. |

Checks that save wasted applications:

- A page that returns 404, or redirects to a search page, usually means the posting closed. Confirm before telling the user it is open.
- Read the eligibility lines yourself: degree level (some "Summer Associate" roles are MBA/MS only), graduation window, and sponsorship. "Must be authorized to work without sponsorship now or in the future" rules out applicants who will need a visa later, even if they can work during the internship.
- Note application caps. Some employers limit applications per candidate per season or per rolling 30 days; spend them on the best-fit roles.
- Aggregator deadlines are often wrong. Use the official posting end date.

## Filling forms

General:

- Prefer a field's accessible reference (from a page-structure read or a find query) over screen coordinates. Use coordinates only after a fresh screenshot.
- Custom dropdowns (comboboxes) usually need click, type a filter, then click the matching option. Verify the stored value afterwards; typing alone often leaves the field empty.
- Recheck the visible saved values after a page change or resume reparse.
- Use the browser tool’s supported file upload flow. Confirm that the intended filename is visible, including on the review page when available.
- Decline optional cookies; strictly necessary cookies are fine.

Portal-specific:

- **Oracle HCM candidate experience.**
  - Sign-in is by email plus an emailed one-time code. The user enters the code.
  - The form usually has four sections: personal info, application questions, experience, and documents plus self-identification. A second application in the same account reuses the profile, but the application questions may not carry over.
  - Replacing a resume may change the profile default. Verify the file shown on the current application and avoid assuming how earlier submissions are stored.
  - After the submit button there may be a **"You're almost done" verification-code step**. The application is not submitted until that code is entered.
- **Greenhouse.** A single-page form may be the last screen before submission. Verify the visible form when there is no preview. Check job-specific questions below the generic resume and education sections for required attachments, duplicate school fields or conditional inputs. Scope each attachment to its own upload group and verify each filename.
- **iCIMS.** Upload the resume before completing the rest of the profile if parsing can replace data. After parsing, recheck separate attachments and fields. Read the progress indicator to distinguish an intermediate "Submit Profile" button from final application submission.
- **Amazon A to Z.** A new requisition can reuse prior profile answers and the prior resume. Verify the job number, PDF filename, and expected graduation date in the final preview. Revisit any answer changed by a recent submission, such as previous applications to the company.
- **Workday.** You need an account per employer. Uploading a resume can trigger an auto-parse that overwrites entered fields; re-check address and education afterwards.
- **Airtable forms** (some companies use them for supplemental questions). Rich-text fields are content-editable: click and type rather than setting a value. Radio options are list items with `role=radio`. The upload input only appears after you click the drop zone, and you must click the upload confirmation after choosing the file.
- **Microsoft, Google and similar** require their own account sign-in. Stop and hand over; do not try workarounds.

## Handoff checklist

Before handing the form back, list:

1. Each page and the values entered (no full identifiers, such as full phone numbers, in summaries meant for sharing).
2. Uploaded filenames as the portal shows them.
3. Fields left blank and why.
4. The remaining user-only steps, in order: acknowledgements, e-signature, submit, verification code.
