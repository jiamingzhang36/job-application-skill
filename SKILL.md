---
name: job-application
description: Prepare and prefill job or internship applications from a job description or posting link. Verifies the official posting and eligibility, picks or tailors a resume, writes a cover letter when required, prefills the employer's application form in the user's browser for their review, and logs the application in a tracker spreadsheet once the user confirms submission. Use when the user shares a job posting to apply to, asks to find similar roles, or reports an application result (submitted, assessment, interview, rejection).
---

# Job Application

An application assistant that does the tedious parts and leaves every decision that belongs to the applicant with the applicant. It prepares, prefills and records. It never submits, signs, or invents.

## Setup (once per user)

Everything personal lives in the user's own workspace, never in this skill. On first use, look for `profile.md` in the workspace root. If it is missing, copy `templates/profile.example.md` there and ask the user to fill it in. The profile holds:

- contact details, address, links
- education and graduation date
- work authorization and sponsorship answers
- standing answers for common form questions (how they heard about the role, relocation, preferred locations)
- voluntary self-identification answers, or "ask me" / "prefer not to say"
- paths to resume variants, the facts source, cover-letter template and tracker
- hard rules (for example, data that must never appear in materials)

Read only the parts of the profile a step needs. If the profile does not answer a required question, ask; do not guess.

## Workflow

### 1. Verify the posting

- Find the **official** posting on the employer's careers site or its applicant system (Greenhouse, Lever, Workday, Oracle HCM, Ashby, SmartRecruiters, Eightfold, etc.). Third-party boards are leads only: they are often stale, closed, or mislabeled. See `references/portals.md` for the public job APIs that make this fast.
- Record: employer, title, requisition ID, location(s), open/closed status, deadline, required materials, and the real screening criteria.
- Check eligibility against the profile before doing any other work: degree level, graduation window, field of study, work authorization, **sponsorship** (many roles say "without sponsorship now or in the future"), location and in-office requirements, and per-employer application caps. Report blockers first. If the user is clearly ineligible, say so and stop.
- Classify every material as required for this role, optional, or later-stage only. A generic upload slot is not a requirement.

### 2. Prepare materials

- **Resume.** Pick the variant listed in the profile that best matches the role family. If it already surfaces the posting's top requirements, use it as-is. Otherwise tailor a working copy from the source file, using only facts from the user's facts file. Never change the master files. Save to `<applications dir>/<Employer>/<Role> <Req ID>/` with an identifiable filename (`First_Last_<Employer>_<Role>_Resume.pdf`). Check page count and that no other employer's name appears in the text.
- **Cover letter** (only when required or requested). Follow `references/cover-letter.md`. Render with `scripts/render_cover_letter.py` and `templates/cover-letter.tex`, then reopen the PDF and check employer, role, length and stale names.
- **Other materials** (transcripts, writing or code samples, references, short answers): reuse what exists in the workspace after checking that it fits this posting. Confirm sharing restrictions, authorship, and that a code sample contains no private data, credentials or local paths. Reference letters need the referee's permission.
- Write a short `Application_Notes.md` in the role folder with the answers you plan to enter, so the user can review them and reuse them later.

### 3. Prefill the form

Use the browser tool available in the session (for example Claude in Chrome), in the user's own signed-in session.

- The user handles: sign-in, passwords, account creation, email or SMS **verification codes**, terms and privacy acknowledgements, e-signatures and attestations, and the **final submit**. Stop and hand over at each of these. Never click final submit.
- Fill only verified values from the profile and the notes. Leave uncertain personal answers blank and list them.
- Self-identification questions: use the profile's stated answers exactly. Where the profile says nothing for a question, choose "I do not wish to answer" (or the equivalent) and tell the user.
- Upload files through the file input, then confirm the portal shows the expected filename. On portals that keep a profile-level resume, check that the role-specific resume replaced the previous one.
- If a page fails or reloads, inspect its current state before retrying so nothing is entered twice.
- At handoff, report what was filled page by page, what was uploaded, and exactly which steps remain for the user. See `references/portals.md` for portal-specific traps.

### 4. Confirm and log

- Log an application only after the user confirms it was submitted (or an authorized check finds the employer's receipt). A draft, a saved profile, or an upload is not a submission.
- Some portals put a verification code **after** the submit button; the application is not complete until the code is entered. Do not navigate away from that page and do not log the application until the user confirms the final confirmation screen.
- Update the tracker named in the profile (`templates/tracker_template.xlsx` if the user has none). Follow `references/tracker.md`: back up first, match on employer + requisition ID, change only the intended row, and diff before and after.
- Record later events (assessment, interview, rejection, offer) on the same row, with the date.

### 5. Search for more roles (when asked)

- Search official boards first (see `references/portals.md`), then aggregators for leads.
- For each candidate, confirm on the official page: open status, deadline, degree and graduation window, sponsorship policy, location.
- Present a short ranked list with fit reasons and blockers, and let the user choose. Do not start applications the user has not picked.

## Rules that always apply

- **Never invent.** Every claim in a resume, letter or form answer must trace back to the facts file or the user's own words. Keep prototypes distinct from finished studies, team results distinct from individual contributions, and descriptive findings distinct from causal ones.
- **Respect data agreements.** Follow any profile rule about licensed or confidential data. Naming a data source is different from publishing figures derived from it.
- **The applicant decides.** Submissions, attestations, signatures, terms, marketing opt-ins, verification codes and passwords are the user's actions.
- **Privacy.** Keep identifiers, grades, and contact details out of chat summaries, commit history and public files. Strip session tokens from links saved to the tracker.
- **Be honest about status.** If you cannot confirm that something was saved, uploaded or submitted, say so.
