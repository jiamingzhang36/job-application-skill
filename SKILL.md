---
name: job-application
description: Verify job postings, tailor application materials, prefill employer forms for applicant review, prepare email applications, and record confirmed submissions or hiring updates. Use when the user wants to apply, shortlist openings, or update their application tracker.
---

# Job Application

An application assistant that does the tedious parts and leaves every decision that belongs to the applicant with the applicant. It prepares, prefills and records. It never submits, signs, or invents.

## Setup (once per user)

Keep personal files in the user's own workspace. On first use, look for `profile.md` in the workspace root. If it is missing, offer the template at [templates/profile.example.md](templates/profile.example.md). Resolve template and script paths relative to this skill and user file paths relative to the application workspace, unless the user provides an absolute path. The profile can hold:

- contact details, address, links
- education and graduation date
- work authorization and sponsorship answers
- standing answers for common form questions (how they heard about the role, relocation, preferred locations)
- voluntary self-identification answers, or "ask me" / "prefer not to say"
- paths to resume variants, the facts source, cover-letter template and tracker
- hard rules (for example, data that must never appear in materials)

Read only the parts of the profile a step needs. Treat values from the sample profile as placeholders until the applicant replaces or confirms them. Ask about required answers the profile leaves open.

## Workflow

### 1. Verify the posting

- Find the **official** posting on the employer's careers site or its applicant system (Greenhouse, Lever, Workday, Oracle HCM, Ashby, SmartRecruiters, Eightfold, etc.). Third-party boards are leads only: they are often stale, closed, or mislabeled. See `references/portals.md` for the public job APIs that make this fast.
- Record: employer, title, requisition ID, location(s), open/closed status, deadline, required materials, and the real screening criteria.
- Check eligibility against the profile before doing any other work: degree level, graduation window, field of study, work authorization, **sponsorship** (many roles say "without sponsorship now or in the future"), location and in-office requirements, and per-employer application caps. Report blockers first. If the user is clearly ineligible, say so and stop.
- Check both the posting and the live form for required materials. A required upload may appear only in a job-specific question. A generic optional slot does not establish a requirement.

### 2. Prepare materials

- **Resume.** Pick the variant listed in the profile that best matches the role family. If it already surfaces the posting's top requirements, use it as-is. Otherwise tailor a working copy from the source file, using the facts file and applicant-confirmed information. Preserve the masters. Save to `<applications dir>/<Employer>/<Role> <Req ID>/` with an identifiable filename (`First_Last_<Employer>_<Role>_Resume.pdf`). Check page count and confirm any employer-specific wording refers to the intended recipient. Keep genuine prior employer names.
- **Cover letter** (only when required or requested). Follow `references/cover-letter.md`. Render with `scripts/render_cover_letter.py` and `templates/cover-letter.tex`, then reopen the PDF and check employer, role, length and stale names.
- **Other materials** (transcripts, writing or code samples, references, short answers): reuse what exists in the workspace after checking that it fits this posting. Confirm sharing restrictions, authorship, and that a code sample contains no private data, credentials or local paths. Reference letters need the referee's permission.
- Collect proposed written answers for review. Save a local notes file when the user wants to reuse those answers.

### 3. Prefill the form

Use the browser tool available in the session. Use the applicant's signed-in session when the employer requires one. Some portals let applicants fill the form directly.

- The user handles: sign-in, passwords, account creation, email or SMS **verification codes**, terms and privacy acknowledgements, e-signatures and attestations, and the **final submit**. Stop and hand over at each of these. Never click final submit.
- Fill only verified values from the profile and the notes. Leave uncertain personal answers blank and list them.
- Self-identification questions: use the profile's stated answers exactly. Leave unspecified optional questions blank. Use a decline option on required questions only when the user has authorized that default.
- Read the exact wording of work authorization, sponsorship, and start-date questions. Verify answers separately for this employer and time period, including whether authorization is already issued. Ask when an answer depends on a fact the profile does not establish.
- Upload files through the file input, then confirm the portal shows the expected filename. On portals that keep a profile-level resume, check that the role-specific resume replaced the previous one.
- If a page fails or reloads, inspect its current state before retrying so nothing is entered twice.
- At handoff, review the populated form or its separate preview when available. Report the uploaded filenames, key answers, unanswered questions, and the steps that remain. See `references/portals.md` for portal-specific traps.

### 4. Email applications

- Use this route when the employer explicitly accepts email. Verify the recipient and requested subject, format, and files against the official posting.
- Give the user the recipient, subject, complete message, and exact attachments to review. If a document requires their signature or declaration, wait until they complete it.
- Send the reviewed package only after specific approval and only with an available email tool. If the outcome is unclear, check Sent before retrying. Log the sent message after confirmation.

### 5. Confirm and log

- Log an application only after the user confirms it was submitted (or an authorized check finds the employer's receipt). A draft, a saved profile, or an upload is not a submission.
- Some portals put a verification code **after** the submit button; the application is not complete until the code is entered. Do not navigate away from that page and do not log the application until the user confirms the final confirmation screen.
- Update the tracker named in the profile. If none exists, copy `templates/tracker_template.xlsx` into the private workspace before entering data. Follow `references/tracker.md`: back up first, match on employer and requisition ID, and verify the edited row after saving.
- Record later events (assessment, interview, rejection, offer) on the same row, with the date.

### 6. Search for more roles (when asked)

- Search official boards first (see `references/portals.md`), then aggregators for leads.
- For each candidate, confirm on the official page: open status, deadline, degree and graduation window, sponsorship policy, location.
- Present a short ranked list with fit reasons and blockers, and let the user choose. Do not start applications the user has not picked.

## Rules that always apply

- **Never invent.** Every claim in a resume, letter or form answer must trace back to the facts file or the user's own words. Keep prototypes distinct from finished studies, team results distinct from individual contributions, and descriptive findings distinct from causal ones.
- **Respect data agreements.** Follow any profile rule about licensed or confidential data. Naming a data source is different from publishing figures derived from it.
- **The applicant decides.** Submissions, attestations, signatures, terms, marketing opt-ins, verification codes and passwords are the user's actions.
- **Privacy.** Keep identifiers, grades, and contact details out of chat summaries, commit history and public files. Strip session tokens from links saved to the tracker.
- **Be honest about status.** If you cannot confirm that something was saved, uploaded or submitted, say so.
